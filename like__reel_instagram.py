import json
import re
import time
import requests
from follow_instagram import get_data
from color import GREEN, RESET
from headers import get_header


def get_media_id(url, cookie: str):
    headers = get_header(cookie)
    response = requests.get(url, headers=headers).text
    matches = re.findall(r"media\?id=(\d+)", response)
    if not matches:
        return None
    return matches[0]


def click_heart(cookie: str, job_data):
    headers = get_header(cookie)
    av, fb_dtsg = get_data(headers)
    if not av or not fb_dtsg:
        return False

    # link_job = job_data["link"]
    link_job = job_data["link"]
    if link_job.count("www.instagram.com") > 1:
        return False
    media_id = get_media_id(link_job, cookie)
    if not media_id:
        print("Không lấy được media_id")
        return False

    data = {
        "av": av,
        "fb_api_caller_class": "RelayModern",
        "fb_api_req_friendly_name": "usePolarisLikeMediaLikeMutation",
        "variables": f'{{"media_id":"{media_id}","container_module":"single_post"}}',
        "server_timestamps": "true",
        "doc_id": "23951234354462179",
    }

    print("Sau 5s sẽ like")
    for j in range(5):
        print(".", end="", flush=True)
        time.sleep(1)

    response = requests.post(
        "https://www.instagram.com/graphql/query", headers=headers, data=data
    )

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
