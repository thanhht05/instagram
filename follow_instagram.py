import json
import re
import time
from curl_cffi import requests
import instagram_job
from color import RED, YELLOW, GREEN, RESET


def get_header(cookie: str):

    csrftoken = re.findall(r"csrftoken=([^\s;]+)", cookie)[0]
    headers = {
        "accept": "*/*",
        "accept-language": "vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5",
        "content-type": "application/x-www-form-urlencoded",
        "origin": "https://www.instagram.com",
        "priority": "u=1, i",
        # 'referer': 'https://www.instagram.com/aana_menorzinha/',
        "referer": "https://www.instagram.com",
        "sec-ch-prefers-color-scheme": "dark",
        "sec-ch-ua": '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
        "sec-ch-ua-full-version-list": '"Not;A=Brand";v="99.0.0.0", "Google Chrome";v="139.0.7258.128", "Chromium";v="139.0.7258.128"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-model": '""',
        "sec-ch-ua-platform": '"Windows"',
        "sec-ch-ua-platform-version": '"19.0.0"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
        "x-asbd-id": "359341",
        "x-bloks-version-id": "4fd52d0e0985dd463fefe21d18f1609258ecf3c799cc7f12f6c4363b56697384",
        "x-csrftoken": csrftoken,
        "x-fb-friendly-name": "usePolarisFollowMutation",
        "x-fb-lsd": "WsENrMJXiOsEI8-p3d7MXD",
        "x-ig-app-id": "936619743392459",
        "x-root-field-name": "xdt_create_friendship",
        "cookie": cookie,
    }

    return headers


def get_data(headers):
    respone = requests.get("https://www.instagram.com", headers=headers).text
    try:
        av = respone.split('actorID":"')[1].split('"')[0]
        dtsg = respone.split('dtsg":{"token":"')[1].split('"')[0]
        print("av: " + av)
        print("dtsg: " + dtsg)
    except Exception as e:
        print("Lỗi khi lấy av, dtsg:", e)
        av, dtsg = None, None
    return av, dtsg


def click_follow(cookie: str, job_data):
    job_link = job_data["link"]
    if job_link.count("www.instagram.com") > 1:
        return False
    target_user_id = get_target_user_id(job_link, cookie)
    if not target_user_id:
        print(f"{RED}[!] Không lấy được target_user_id, bỏ qua job{RESET}")
        return False
    headers = get_header(cookie)
    av, fb_dtsg = get_data(headers)

    if not av or not fb_dtsg:
        return False

    data = {
        "av": av,
        "fb_api_caller_class": "RelayModern",
        "fb_dtsg": fb_dtsg,
        "fb_api_req_friendly_name": "usePolarisFollowMutation",
        "variables": f'{{"target_user_id":"{target_user_id}","container_module":"profile", "nav_chain":"PolarisFeedRoot:feedPage:1:via_cold_start, PolarisProfilePostsTabRoot:profilePage:3:unexpected"}}',
        "doc_id": "9740159112729312",
    }
    print("Sau 5s sẽ follow")
    for j in range(5):
        print(".", end="", flush=True)
        time.sleep(1)
    response = requests.post(
        "https://www.instagram.com/graphql/query", headers=headers, data=data
    ).text
    data_respone = json.loads(response)

    status = data_respone.get("status")
    data = data_respone.get("data", {})
    friendship_data = data.get("xdt_create_friendship")
    is_final = data_respone.get("extensions", {}).get("is_final")

    if status == "ok" and friendship_data and friendship_data.get("friendship_status"):
        friendship = friendship_data["friendship_status"]
        if friendship.get("following") and is_final:
            return True
        else:
            return False
    else:
        print("Follow request failed:", data_respone)
        return False


def get_target_user_id(url, cookie: str):
    headers = get_header(cookie)
    response = requests.get(url, headers=headers).text
    if not "target_id" in response:
        return None
    target_id = re.findall(r'"target_id":"(\d+)"', response)[0]
    if not target_id:
        print(f"{RED}Không lấy được targetId{RESET}")
        return None
    else:
        return target_id
