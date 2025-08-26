from curl_cffi import requests

from config import BEARER_TOKEN, ACCOUNT_ID
from color import RED, YELLOW, GREEN, RESET


def get_header():
    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "en-US,en;q=0.9",
        "authorization": BEARER_TOKEN,
        "content-type": "application/json;charset=UTF-8",
        "origin": "https://app.golike.net",
        "priority": "u=1, i",
        "sec-ch-ua": '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
        "sec-ch-ua-mobile": "?1",
        "sec-ch-ua-platform": '"Android"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "t": "VFZSak1VNVVXWGhQUkZrMFRXYzlQUT09",
        "user-agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36",
    }
    return headers


def send_error(job_data):
    headers = get_header()
    json_data = {
        "description": "Tôi không muốn làm Job này",
        "users_advertising_id": job_data["id"],
        "type": "ads",
        "provider": "instagram",
        "fb_id": ACCOUNT_ID,
        "error_type": 0,
    }
    response = requests.post(
        "https://gateway.golike.net/api/report/send",
        headers=headers,
        json=json_data,
        impersonate="safari_ios",
    )
    response.encoding = "utf-8"
    try:
        result = response.json()
        if result.get("success"):
            print(
                f"{YELLOW}[+] Send reason error thành công: {result.get('message')}, status: {result.get('status')}{RESET}"
            )
        else:
            print(f"[-] Báo lỗi thất bại: {result}")
    except Exception as e:
        print(f"[-] Lỗi khi đọc JSON từ API: {e}")


def skip_job(job_data):
    send_error(job_data)
    headers = get_header()
    json_data = {
        "ads_id": job_data["id"],
        "object_id": job_data["object_id"],
        "account_id": ACCOUNT_ID,
        "type": "follow",
    }

    response = requests.post(
        "https://gateway.golike.net/api/advertising/publishers/instagram/skip-jobs",
        headers=headers,
        json=json_data,
        impersonate="safari_ios",
    )
    response.encoding = "utf-8"
    try:
        result = response.json()
        if result.get("success"):
            print(f"{YELLOW}[+] Skip job thành công: {result.get('message')}{RESET}")
        else:
            print(f"[-] Báo lỗi thất bại: {result}")
    except Exception as e:
        print(f"[-] Lỗi khi đọc JSON từ API: {e}")


def complete_job(job_data):
    headers = get_header()
    json_data = {
        "instagram_users_advertising_id": job_data["id"],
        "instagram_account_id": ACCOUNT_ID,
        "async": True,
        "data": None,
    }

    response = requests.post(
        "https://gateway.golike.net/api/advertising/publishers/instagram/complete-jobs",
        headers=headers,
        json=json_data,
        impersonate="safari_ios",
    )
    response.encoding = "utf-8"

    try:
        result = response.json()
        if response.status_code == 200 and result.get("success"):
            print(f"{GREEN}[+] Job đã hoàn thành trên GoLike{RESET}")
            return True
        else:
            print(
                f"{RED}[-] Lỗi khi hoàn tất job: {result.get('message', result)}{RESET}"
            )
            return False
    except Exception as e:
        print(f"[-] Lỗi khi đọc JSON từ API hoàn tất: {e}")
        return False
