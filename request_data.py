import requests

def request_zomato(url):
    cookies = {
        'fre': '0', 'rd': '1380000', 'zl': 'en', 'fbtrack': 'bc78cb79705a8b8bdad492f0c6fae7fc',
        '_ga': 'GA1.1.980639559.1779773701',
    }
    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'accept-language': 'en-US,en;q=0.9',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36'
    }
    try:
        response = requests.get(url, cookies=cookies, headers=headers, timeout=10)
        if response.status_code == 200:
            return response.text
    except Exception as e:
        print(f"[-] Zomato Network Error: {e}")
    return None

def request_swiggy(url, params=None):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36",
    }
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        if response.status_code == 200:
            return response
    except Exception as e:
        print(f"[-] Swiggy Network Error: {e}")
    return None