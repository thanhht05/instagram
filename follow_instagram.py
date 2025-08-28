import json
import re
import time
from curl_cffi import requests
import instagram_job
from color import RED, YELLOW, GREEN, RESET
from headers import get_header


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
