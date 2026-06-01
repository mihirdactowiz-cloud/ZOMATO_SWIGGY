import requests
import json


cookies = {
    '_device_id': '5697e0a2-77e6-87fe-d5ed-6cdc49effdeb',
    '_gcl_au': '1.1.365142503.1779791457',
    '_gid': 'GA1.2.1302725599.1779791458',
    '__SW': 'sUzMCfs6c9-6cZHElkPZsVKoigxPNQQk',
    'fontsLoaded': '1',
    'dadl': 'true',
    'userLocation': '{%22lat%22:23.0158018%2C%22lng%22:72.55111629999999%2C%22address%22:%22380006%2C%20Ambawadi%20Rd%2C%20Dr%20Ambedkar%20Colony%2C%20Ambawadi%2C%20Ahmedabad%2C%20Gujarat%20380006%2C%20India%22%2C%22area%22:%22%22%2C%22showUserDefaultAddressHint%22:false}',
    '_ga_1XHE8JHE6J': 'GS2.1.s1779859354$o6$g1$t1779860333$j60$l0$h0',
    '_guest_tid': 'eyJLSUQiOiIyIiwiYWxnIjoiSFMyNTYiLCJ0eXAiOiJKV1QifQ.eyJleHAiOjE3Nzk4Njk1MDksImlhdCI6MTc3OTg2NTkwOSwic2Vzc2lvbl9kYXRhIjoiUU9yNFVqdVFUelNsWktPaURYQWVaTVZZOGFkV0lVSHRHRkNMTWdoQTd5MmE3enZtZ3JUTWVQcC9kNHF0MUNBUFplc0pDNE0vSUJnMjZUOVVVaTV6TUJ4M1FoOEVzNWxhNi8zRllOMnlQYnRWVUp5aloxM3JnU2JMeGF4OFVTWFZNUHZ3VUQ0UW9PTEVyTkNDdTZyYUxOZ2h2UjE2R2dETTd3RU5LWGp0dEMzUTJhSWJnTlhiU09HMUtDSis4dnNsdHpnclNlVk9OcHcveHNhbE1Dd0x2dz09Iiwic2lkIjoicmwwYzIxYjI0N2QtM2ViYy00NjIxLTgzYjAtZDQ0M2RhMWZmIiwic3ViIjoiOWExM2VlNWEtNTUxMC00Nzc5LTllMzItNjRmODA4MTFjZGI3IiwidXNlcl9pZCI6IjAifQ.k5cF9lMM4Gsbo8W7VE8NBUoYs8qx3R0wnURDJB6-ro8',
    '_sid': 'rl0c21b247d-3ebc-4621-83b0-d443da1ff',
    '_ga_YE38MFJRBZ': 'GS2.1.s1779867822$o7$g0$t1779867822$j60$l0$h0',
    '_ga_34JYJ0BCRN': 'GS2.1.s1779867822$o7$g0$t1779867822$j60$l0$h0',
    '_ga': 'GA1.2.943265036.1779789807',
    '_gat_0': '1',
    'aws-waf-token': 'd801d198-93b9-4610-8246-97efc9e01478:BQoAs8o0ykkhAAAA:kk9THvMkK5fPbx4TSEl8ccX1LXBY9mpfqte7FSls5xLVsRaUYhiX01MuCMM1jMFcjzfv/Nn9SyvsmN8Fo5nIROWHSg0oreDEpxRBwtx2ZBwGVFP9vY0hOz/cRJ3EEfbvQph12RLf/7s2L64plRp2idC2lgyIh0xCBmLM4MJzp1HVfcrvRAdpWmcn0JcIOe3KprlEv0/fuwvwItc5++HOECXVVnOBcIjpZtKeq5fwBNs6hDLW33qpFfemR59iKBu8rqCf/6g=',
}

headers = {
    '__fetch_req__': 'true',
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'content-type': 'application/json',
    'platform': 'dweb',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://www.swiggy.com/city/delhi/pizza-hut-janpath-rest16865',
    'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
    'user-id': '0',
    # 'cookie': '_device_id=5697e0a2-77e6-87fe-d5ed-6cdc49effdeb; _gcl_au=1.1.365142503.1779791457; _gid=GA1.2.1302725599.1779791458; __SW=sUzMCfs6c9-6cZHElkPZsVKoigxPNQQk; fontsLoaded=1; dadl=true; userLocation={%22lat%22:23.0158018%2C%22lng%22:72.55111629999999%2C%22address%22:%22380006%2C%20Ambawadi%20Rd%2C%20Dr%20Ambedkar%20Colony%2C%20Ambawadi%2C%20Ahmedabad%2C%20Gujarat%20380006%2C%20India%22%2C%22area%22:%22%22%2C%22showUserDefaultAddressHint%22:false}; _ga_1XHE8JHE6J=GS2.1.s1779859354$o6$g1$t1779860333$j60$l0$h0; _guest_tid=eyJLSUQiOiIyIiwiYWxnIjoiSFMyNTYiLCJ0eXAiOiJKV1QifQ.eyJleHAiOjE3Nzk4Njk1MDksImlhdCI6MTc3OTg2NTkwOSwic2Vzc2lvbl9kYXRhIjoiUU9yNFVqdVFUelNsWktPaURYQWVaTVZZOGFkV0lVSHRHRkNMTWdoQTd5MmE3enZtZ3JUTWVQcC9kNHF0MUNBUFplc0pDNE0vSUJnMjZUOVVVaTV6TUJ4M1FoOEVzNWxhNi8zRllOMnlQYnRWVUp5aloxM3JnU2JMeGF4OFVTWFZNUHZ3VUQ0UW9PTEVyTkNDdTZyYUxOZ2h2UjE2R2dETTd3RU5LWGp0dEMzUTJhSWJnTlhiU09HMUtDSis4dnNsdHpnclNlVk9OcHcveHNhbE1Dd0x2dz09Iiwic2lkIjoicmwwYzIxYjI0N2QtM2ViYy00NjIxLTgzYjAtZDQ0M2RhMWZmIiwic3ViIjoiOWExM2VlNWEtNTUxMC00Nzc5LTllMzItNjRmODA4MTFjZGI3IiwidXNlcl9pZCI6IjAifQ.k5cF9lMM4Gsbo8W7VE8NBUoYs8qx3R0wnURDJB6-ro8; _sid=rl0c21b247d-3ebc-4621-83b0-d443da1ff; _ga_YE38MFJRBZ=GS2.1.s1779867822$o7$g0$t1779867822$j60$l0$h0; _ga_34JYJ0BCRN=GS2.1.s1779867822$o7$g0$t1779867822$j60$l0$h0; _ga=GA1.2.943265036.1779789807; _gat_0=1; aws-waf-token=d801d198-93b9-4610-8246-97efc9e01478:BQoAs8o0ykkhAAAA:kk9THvMkK5fPbx4TSEl8ccX1LXBY9mpfqte7FSls5xLVsRaUYhiX01MuCMM1jMFcjzfv/Nn9SyvsmN8Fo5nIROWHSg0oreDEpxRBwtx2ZBwGVFP9vY0hOz/cRJ3EEfbvQph12RLf/7s2L64plRp2idC2lgyIh0xCBmLM4MJzp1HVfcrvRAdpWmcn0JcIOe3KprlEv0/fuwvwItc5++HOECXVVnOBcIjpZtKeq5fwBNs6hDLW33qpFfemR59iKBu8rqCf/6g=',
}

params = {
    'page-type': 'REGULAR_MENU',
    'complete-menu': 'true',
    'lat': '23.0158018',
    'lng': '72.55111629999999',
    'restaurantId': '16865',
    'catalog_qa': 'undefined',
    'submitAction': 'ENTER',
}

response = requests.get('https://www.swiggy.com/dapi/menu/pl', params=params, cookies=cookies, headers=headers)

print("Status:", response.status_code)
print(response.text[:1000])

data = response.json()

# with open("output.json", "w", encoding="utf-8") as f:
#     json.dump(data, f, ensure_ascii=False, indent=2)
#     print("Saved parsed JSON")

cards = data.get("data", {}).get("cards", [])

for c in cards:
    card_payload = c.get("card", {}).get("card", {})
    
    if "info" in card_payload:
        info_block = card_payload.get("info", {})

        # data.cards[2].card.card.info.name
        restaurant_name = info_block.get("name")

        cuisines = info_block.get("cuisines")

        lat_long = info_block.get("latLong", "")
        if lat_long and "," in lat_long:
            try:
                lat, lng = lat_long.split(",")
                lat = lat.strip()
                lng = lng.strip()
            except Exception:
                pass
        
        break

extracted_payload = {
    "restaurant_name": restaurant_name,
    "cuisines": cuisines,
    "lat": lat,
    "lng": lng
}

print("**************************************************************************", extracted_payload)