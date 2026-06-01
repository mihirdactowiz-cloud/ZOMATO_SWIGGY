import json
import re
from lxml import html
from request_data import request_zomato, request_swiggy

def extract_id(url):
    match = re.search(r"(?:rest)?(\d+)(?:/|$)", url)
    return match.group(1) if match else None

# ----------------- ZOMATO PARSER SUB-ENGINE -----------------
def get_zomato_page_json(url):
    html_content = request_zomato(url)
    if not html_content:
        return None
    tree = html.fromstring(html_content)
    scripts = tree.xpath("//script/text()")
    for s in scripts:
        if 'window.__PRELOADED_STATE__' in s[:1000]:
            match = re.search(r'JSON\.parse\("(.*)"\)', s)
            if match:
                json_str = match.group(1).encode().decode('unicode_escape')
                return json.loads(json_str)
    return None

def parse_zomato(url):
    page_json = get_zomato_page_json(url)
    if not page_json or not page_json.get('pages'):
        return None

    current = page_json.get('pages', {}).get('current', {})
    res_id = current.get('resId')
    outlet = current.get('pageTitle')
    page_url = current.get('canonicalUrl')

    res_data_path = page_json.get('pages', {}).get('restaurant', {}).get(str(res_id), {}).get('sections', {})
    basic_info = res_data_path.get('SECTION_BASIC_INFO', {})

    # Ratings
    dining_ratings = basic_info.get('rating_new', {}).get('ratings', {}).get('DINING', {})
    delivery_ratings = basic_info.get('rating_new', {}).get('ratings', {}).get('DINING', {})
    
    # Header & Contact
    header_details = res_data_path.get('SECTION_RES_HEADER_DETAILS', {})
    cuisines = [i.get('name') for i in header_details.get('CUISINES', [])] or None
    contact_details = res_data_path.get('SECTION_RES_CONTACT', {})

    # --- Fetch Order Menu ---
    menu_list = []
    order_url = f"https://www.zomato.com/webroutes/getPage?page_url={url.split('https://www.zomato.com/')[1].split('?')[0]}/order&location=&isMobile=0"
    order_res = request_zomato(order_url)
    if order_res:
        order_json = json.loads(order_res)
        menus = order_json.get('page_data', {}).get('order', {}).get('menuList', {}).get('menus', [])
        for m_data in menus:
            menu_dict = {"menu_name": m_data.get("menu", {}).get("name"), "items": []}
            for cat in m_data.get("menu", {}).get("categories", []):
                for itm in cat.get("category", {}).get("items", []):
                    item_info = itm.get("item", {})
                    menu_dict["items"].append({
                        "name": item_info.get("name"),
                        "price": item_info.get("price"),
                        "description": item_info.get("desc"),
                        "rating": "N/A",
                        "imageurl": item_info.get("item_image_url")
                    })
            menu_list.append(menu_dict)

    # --- Fetch Gallery Photos ---
    images = []
    photo_url = f"https://www.zomato.com/webroutes/getPage?page_url={url.split('https://www.zomato.com/')[1].split('?')[0]}/photos&location=&isMobile=0"
    photo_res = request_zomato(photo_url)
    if photo_res:
        photo_json = json.loads(photo_res)
        img_entities = photo_json.get('page_data', {}).get('sections', {}).get('SECTION_GALLERY_PHOTOS', {}).get('entities', [])
        main_img_path = photo_json.get('entities', {}).get('IMAGES', {})
        for ent in img_entities:
            if ent.get('entity_type') == 'IMAGES':
                for img_id in ent.get('entity_ids', []):
                    if main_img_path.get(img_id):
                        images.append(main_img_path.get(img_id).get('url'))

    # --- Fetch Physical Menu Pages ---
    menu_book_pages = []
    book_url = f"https://www.zomato.com/webroutes/getPage?page_url={url.split('https://www.zomato.com/')[1].split('?')[0]}/menu&location=&isMobile=0"
    book_res = request_zomato(book_url)
    if book_res:
        book_json = json.loads(book_res)
        menu_items_path = book_json.get('page_data', {}).get('sections', {}).get('SECTION_IMAGE_MENU', {}).get('menuItems', [])
        for m in menu_items_path:
            for p in m.get('pages', []):
                menu_book_pages.append(p.get('url'))

    # Building identical mapping schema
    return {
        'res_id': res_id,
        'restaurant_name': outlet,
        'page_url': page_url,
        'dining_rating': dining_ratings.get('rating'),
        'dinein_rating_count': dining_ratings.get('reviewCount'),
        'delivery_rating': delivery_ratings.get('rating'),
        'delivery_rating_count': delivery_ratings.get('reviewCount'),
        'status': basic_info.get('res_status_text'),
        'store_timing': basic_info.get('timing', {}).get('customised_timings', {}).get('opening_hours'),
        'address': contact_details.get('address'),
        'lng': contact_details.get('longitude'),
        'lat': contact_details.get('latitude'),
        'cuisines': cuisines,
        'menu_list': menu_list if menu_list else None,
        'images': images if images else None,
        'menu_book_pages': menu_book_pages if menu_book_pages else None
    }


# ----------------- SWIGGY PARSER SUB-ENGINE -----------------
def parse_swiggy(url):
    rest_id = extract_id(url)
    if not rest_id:
        return None

    # Order Online API call
    api_url = "https://www.swiggy.com/dapi/menu/pl"
    params = {
        "page-type": "REGULAR_MENU", 
        "complete-menu": "true",
        "lat": "23.0158018", 
        "lng": "72.55111629999999", 
        "restaurantId": rest_id, 
        "submitAction": "ENTER",
    }
    
    api_res = request_swiggy(api_url, params=params)

    lat, lng = None, None
    menu_list = []
    
    if api_res:
        data = api_res.json()
        cards = data.get("data", {}).get("cards", [])
        regular_cards = []
        
        for c in cards:
            card_payload = c.get("card", {}).get("card", {})
            
            info_block = card_payload.get("info")
            if info_block:
                # data.cards[2].card.card.info.name
                restaurant_name = info_block.get("name")

                # data.cards[2].card.card.info.cuisines
                cuisines = info_block.get("cuisines")
                
                delivery_rating = info_block.get("avgRatingString")
                delivery_rating_count = info_block.get("totalRatingsString")
                store_timing = info_block.get("sla", {}).get("slaString")
                
                # Safely split latLong
                lat_long = info_block.get("latLong", "")
                if lat_long and "," in lat_long:
                    try:
                        lat, lng = lat_long.split(",")
                        lat = lat.strip()
                        lng = lng.strip()
                    except Exception:
                        pass
                    
            if "groupedCard" in c:
                regular_cards = c.get("groupedCard", {}).get("cardGroupMap", {}).get("REGULAR", {}).get("cards", [])

        # Menu processing
        image_base_url = "https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,w_300,h_300,c_fit/"
        for r_card in regular_cards:
            inner_card = r_card.get("card", {}).get("card", {})
            if "itemCards" in inner_card:
                sect_name = inner_card.get("title", "Recommended")
                section_dict = {"menu_name": sect_name, "items": []}
                for item in inner_card.get("itemCards", []):
                    info = item.get("card", {}).get("info", {})
                    img_id = info.get("imageId", "")
                    
                    pricing_models = info.get("variantsV2", {}).get("pricingModels", [])
                    price = "N/A"
                    if pricing_models:
                        price = pricing_models[0].get("finalPrice", {}).get("units") or pricing_models[0].get("price", {}).get("units")

                    section_dict["items"].append({
                        "name": info.get("name"),
                        "price": price,
                        "description": info.get("description", "No Description"),
                        "rating": info.get("ratings", {}).get("aggregatedRating", {}).get("rating", "N/A"),
                        "imageurl": f"{image_base_url}{img_id}" if img_id else None
                    })
                menu_list.append(section_dict)

    # --- Dineout fallback flow ---
    dineout_url = f"https://www.swiggy.com/restaurants/{rest_id}/dineout"
    dineout_res = request_swiggy(dineout_url)
    
    dining_rating = None
    dining_review = None
    address = None
    status = "Closed"
    
    if dineout_res:
        tree = html.fromstring(dineout_res.content)
        next_data_text = tree.xpath('//script[@id="__NEXT_DATA__"]/text()')
        if next_data_text:
            next_json = json.loads(next_data_text[0].strip())
            d_cards = next_json.get("props", {}).get("pageProps", {}).get("widgetResponse", {}).get("success", {}).get("cards", [])
            for c in d_cards:
                inner_card = c.get("card", {}).get("card", {})
                card_type = inner_card.get("@type", "")
                if "RestaurantShortInfo" in card_type:
                    address = inner_card.get('locationInfo', {}).get('address')
                    for info in inner_card.get("infoList", []):
                        if "RATING" in info.get("type", ""):
                            dining_rating = info.get("title")
                            dining_review = info.get("subtitle")

    # Image list generation
    images = []
    menu_book_pages = []
    dineout_asset_url = "https://dineout-media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto/"
    
    p_res = request_swiggy(f"{dineout_url}/photos")
    if p_res:
        tree = html.fromstring(p_res.content)
        next_data_text = tree.xpath('//script[@id="__NEXT_DATA__"]/text()')
        if next_data_text:
            p_json = json.loads(next_data_text[0].strip())
            p_cards = p_json.get("props", {}).get("pageProps", {}).get("widgetResponse", {}).get("success", {}).get("cards", [])
            for c in p_cards:
                inner_card = c.get("card", {}).get("card", {})
                if "Gallery" in inner_card.get("@type", ""):
                    for mc in inner_card.get("mediaCards", []):
                        for f in mc.get("files", []):
                            images.append(f"{dineout_asset_url}{f.get('url')}")

    m_res = request_swiggy(f"{dineout_url}/menu")
    if m_res:
        tree = html.fromstring(m_res.content)
        next_data_text = tree.xpath('//script[@id="__NEXT_DATA__"]/text()')
        if next_data_text:
            m_json = json.loads(next_data_text[0].strip())
            m_cards = m_json.get("props", {}).get("pageProps", {}).get("widgetResponse", {}).get("success", {}).get("cards", [])
            for c in m_cards:
                inner_card = c.get("card", {}).get("card", {})
                if "MenuImages" in inner_card.get("@type", ""):
                    for mc in inner_card.get("mediaCards", []):
                        for f in mc.get("files", []):
                            menu_book_pages.append(f"{dineout_asset_url}{f.get('url')}")

    return {
        'res_id': rest_id,
        'restaurant_name': restaurant_name, 
        'page_url': url,
        'dining_rating': dining_rating,
        'dinein_rating_count': dining_review,
        'delivery_rating': delivery_rating,
        'delivery_rating_count': delivery_rating_count,
        'status': status,
        'store_timing': store_timing,
        'address': address,
        'lng': lng,
        'lat': lat,
        'cuisines': cuisines,
        'menu_list': menu_list if menu_list else None,
        'images': images if images else None,
        'menu_book_pages': menu_book_pages if menu_book_pages else None
    }


# MAIN ROUTER SWITCH
def parser(url):
    if "zomato.com" in url.lower():
        return parse_zomato(url)
    elif "swiggy.com" in url.lower():
        return parse_swiggy(url)
    else:
        print("Invalid URL Platform provided.")
        return None