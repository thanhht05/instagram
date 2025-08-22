import json
from curl_cffi import requests
from config import BEARER_TOKEN

def get_accounts():
    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'en-US,en;q=0.9',
        'authorization': BEARER_TOKEN,
        'content-type': 'application/json;charset=utf-8',
        'origin': 'https://app.golike.net',
        'priority': 'u=1, i',
        'sec-ch-ua': '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
        'sec-ch-ua-mobile': '?1',
        'sec-ch-ua-platform': '"Android"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        't': 'VFZSak1VNVVXVEpPZWxrd1RYYzlQUT09',
        'user-agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36',
    }

    response = requests.get(
        'https://gateway.golike.net/api/instagram-account',
        headers=headers,
        impersonate="safari_ios"
    )
    data = json.loads(response.text)
    listAcc = data.get("data", [])

    rs = []
    for item in listAcc:
        rs.append(item["id"])

    return rs

