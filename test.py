import json
import re
import requests


def extract_id(url):
    match = re.search(r"(?:rest)?(\d+)(?:/|$)", url)
    return match.group(1) if match else None

def fetch_swiggy_info_direct(url):
    rest_id = extract_id(url)
    if not rest_id:
        print(" Invalid URL or Restaurant ID missing.")
        return None

    # Target Swiggy API Endpoint
    api_url = "https://www.swiggy.com/dapi/menu/pl"
    
    # Request Parameters
    params = {
        "page-type": "REGULAR_MENU",
        "complete-menu": "true",
        
        "lat": "23.0158018",
        "lng": "72.55111629999999",
        "restaurantId": rest_id,
        "submitAction": "ENTER",
    }

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36",
    }

    print(f"[+] Sending Request to Swiggy API for ID: {rest_id}...")
    
    try:
        response = requests.get(api_url, params=params, headers=headers, timeout=10)
        if response.status_code != 200:
            print(f"[-] API request failed with status code: {response.status_code}")
            return None

        data = response.json()
        print(data)
        cards = data.get("data", {}).get("cards", [])

        # Dynamic mapping processing loop across cards array hierarchy
        for c in cards:
            card_payload = c.get("card", {}).get("card", {})
            
            # Identify core restaurant metadata block safely
            if "info" in card_payload:
                info_block = card_payload.get("info", {})

                # data.cards[2].card.card.info.name
                # 1. Getting Name -> data.cards[2].card.card.info.name
                restaurant_name = info_block.get("name")

                # 2. Getting Cuisines -> data.cards[2].card.card.info.cuisines
                cuisines = info_block.get("cuisines")

                # 3. Getting LatLong -> data.cards[2].card.card.info.latLong
                lat_long = info_block.get("latLong", "")
                if lat_long and "," in lat_long:
                    try:
                        lat, lng = lat_long.split(",")
                        lat = lat.strip()
                        lng = lng.strip()
                    except Exception:
                        pass
                
                # Dynamic matching complete direct loop exit match
                break

        # Output payload construction block
        extracted_payload = {
            "restaurant_name": restaurant_name,
            "cuisines": cuisines,
            "lat": lat,
            "lng": lng
        }

        return extracted_payload

    except Exception as e:
        print(f"[-] Parsing error encountered: {e}")
        return None


if __name__ == "__main__":
    # Test execution URL entry
    test_url = "https://www.swiggy.com/city/delhi/pizza-hut-janpath-rest16865"
    
    result = fetch_swiggy_info_direct(test_url)
    
    print("\n--- EXTRACTED TARGET API DATA ---")
    print(json.dumps(result, indent=2, ensure_ascii=False))