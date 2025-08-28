import random
import re
from list_user_agents import user_agents


def get_header(cookie: str):

    csrftoken = re.findall(r"csrftoken=([^\s;]+)", cookie)[0]
    ua = random.choice(user_agents)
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
        "user-agent": ua,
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
