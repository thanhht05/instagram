import json
import re
import time
import requests
from follow_instagram import get_data
from color import GREEN,RESET

def get_header(cookie: str):
    csrftoken = re.findall(r'csrftoken=([^\s;]+)', cookie)[0]

    headers = {
        'accept': '*/*',
        'accept-language': 'vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5',
        'content-type': 'application/x-www-form-urlencoded',
        'origin': 'https://www.instagram.com',
        'priority': 'u=1, i',
        'referer': 'https://www.instagram.com',
        'sec-ch-prefers-color-scheme': 'dark',
        'sec-ch-ua': '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
        'sec-ch-ua-full-version-list': '"Not;A=Brand";v="99.0.0.0", "Google Chrome";v="139.0.7258.128", "Chromium";v="139.0.7258.128"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-model': '""',
        'sec-ch-ua-platform': '"Windows"',
        'sec-ch-ua-platform-version': '"19.0.0"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
        'x-asbd-id': '359341',
        'x-bloks-version-id': '91b4f3c0d432ef4a2d4f3ad30ae9fc795041a95a6c6b9a2a8f230816c480d891',
        'x-csrftoken': csrftoken,
        'x-fb-friendly-name': 'usePolarisLikeMediaLikeMutation',
        'x-fb-lsd': '6MqE7GxDuOOV2VBq83lFEu',
        'x-ig-app-id': '936619743392459',
        'x-root-field-name': 'xdt_mark_media_like',
        'cookie': cookie,
    }
    return headers

def get_media_id(url, cookie: str):
    headers = get_header(cookie)
    response = requests.get(url, headers=headers).text
    matches = re.findall(r'media\?id=(\d+)', response)
    if not matches:
        return None
    return matches[0]

def click_heart(cookie: str, job_data):
    headers = get_header(cookie)
    av, fb_dtsg = get_data(headers)
    if not av or not fb_dtsg:
        return False

    # link_job = job_data["link"]
    link_job=job_data["link"]
    if(link_job.count('www.instagram.com') >1):
        return False
    media_id = get_media_id(link_job, cookie)
    if not media_id:
        print("Không lấy được media_id")
        return False

    data = {
        'av': av,
        'fb_api_caller_class': 'RelayModern',
        'fb_api_req_friendly_name': 'usePolarisLikeMediaLikeMutation',
        'variables': f'{{"media_id":"{media_id}","container_module":"single_post"}}',
        'server_timestamps': 'true',
        'doc_id': '23951234354462179',
    }

    print("Sau 5s sẽ like")
    for j in range(5):
        print(".", end="", flush=True)
        time.sleep(1)

    response = requests.post('https://www.instagram.com/graphql/query', headers=headers, data=data)

    try:
        data_response = json.loads(response.text)
    except json.JSONDecodeError:
        print("Response không phải JSON")
        return False

    status = data_response.get("status")
    is_final = data_response.get("extensions", {}).get("is_final", False)
    media_like = data_response.get("data", {}).get("xdt_mark_media_like")

    if status == "ok" and media_like and is_final:
        print(f"{GREEN}Like thành công!{RESET}")
        return True
    else:
        print("Like thất bại:", data_response)
        return False

