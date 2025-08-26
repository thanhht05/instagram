import requests

cookies = {
    'ar_debug': '1',
    '_auth': '1',
    '_pinterest_sess': 'TWc9PSY0L1EwbmszbEgxcDRqaHMzVjZUQ2cvRCtXaFhXcEc2OUd6ZlNnYzZpSHYvWjU1SzNpN2FRNk1BbEJkRzZYTVVHTTdwcHNKQkNiVXVPM2gyZmVsWXpxZHgybitGc3FjY1RoMWs1RE5SRW9CWmFtUjBQMHYycHdnaFdPNmJ5K0ZyQTF2TlF6dVVFek9JOHpncDJlQVNhM1VPcmkxL0NDQWdvUTg0LzZNYmJtZEpQeTJrWnpZcmhQUHhHTzhiQm9NN3NacVhvbVkrazVyNUVTRVIzRVc3YzFYcVk4d2FJYTNuTzh5Sm9oVURkYlVNMmNVTVdpV09KaS8wVGFONGdKOEJUQlpmZW8zdnZJL05uSE04L2NDampTV1l5QW5jZFNBRXlLbTdXY1RrYlFCaEJZVFM1YWdpR2d5WG9VczJCSktNQnJvWXgyWTBiMHZrTXRGV01aU0tnVHYxcEVFSDZ0WGdsMlVqMnRlTjZYR1VXaW53UnNBZHVXOW5pNVRub3F5b1VaTmx0NFNYV29LaFk0QkQwcllpWlA0RUlMSWJ1blhsMDRzaUtHbkxibmdybzdZckpwcVM3SEV0SzN2OHQ4RkJaU1R2c0JvRUZiSUJlR3REN0ZQV0ZSTjFKSXBQS3pwWW5ZMmdndjlTK2E1L3o3QVhodVZTb01vUUZIWUVLMDFKQ1p4VWtwMkc4S3ovdngwMXhmRTZKbWpJamFjaUN5T09wN2owWVhXWnFianErSldMSGxEaUpVWTF3Y25iRU5UTWVZWDAzZ29EWFdoVXQrTUU4b1pTcVFLckpvMlpPSVVTREhaZ0o0d01rTVRlalJkN3UreWxCUlZtSy9tUER5ZWtLSGMwL05rT0lDZWtXQUVCdGNDM0Q1TGRmVGQvY2Q0WnV2TXcwK284dE5UcUx3cnRhdXp4bURna2lEcGQrRzA0UVNFWUNyY2FvNDJtUUVzQzRoUFZWQXlOVnRYTkJjY0F5ZHhlRTRaTzc2MUl1dXFpeVNUODNwWmZqYTJRYXlaTTJ6RVBQMVZETU5IUytwTGZwZGcyL3dQTk5LSkZkNXdxdkFYZ2FtY05HQUpEdnZLem1CY1o5K2RCaXRxUEJQMlFucVMxMngwMnAyUHdDWS9NdVcyYkdXVFNQbEhKTTNkNEUxd003QUgwV3RhVFF5eFFmVHZZOFl2LzRzbUxieExBd2lrNno1RlU0enM0K0JxQllBNS8wdkpwR1Zqa1dsRkkzY0tBdXFWL3M4ZDMwaEFwUm1uZVB0KzMzZDQxOWVackltbi9mR3U3dG5YcHo1NVVoZE9LK1lOT3QwOSs2cTJPdTFZVDJOVmJsNzlhdWkxNTBpU2RyY0EvVUlhVHMydHFVaWphVnhnNUlwditxK1kzbmNCbDhSaXVuRDNTWUgxd1pYZ0dVUXZLdWFKN1F6dXlLWmVzdVpFbldnZnQ5NWhUL0dCUWNNL2pUQ012aDBNdTM3K0ZkRFROV2ZvaStMWlMySkMwajJtRGtmenVPcGF4Y21Lb1owY2QxY0RWZnhtakFOSDBRSnRmQk5XZEd1ZXBqUHUrajdGaEVFQnRZQkUwbW92czVmYzFCS0NvNGFkVGhQNlZXZkZtYVFVNGhIK0VWTHhxazZOQkhKYmhuR3FpNHVEYVpMaDVDT205Ry9LbVJMbTlHQUFqZGRsNGcrZ3VNN3dPSU5OUTBBdmh3RmNaYjAzVjNHMThkbFVwbzRRKzhZamU3ZGRVVjBYbXdHdUQvc0tuZnRvcUJqeVhWOEVoYjhta0FVZUoxQmFkaUtENmQmVjc1c1BvS205WEtWeUlXUGxFQUFudEQzb0I0PQ==',
    '__Secure-s_a': 'R2FQSXpodWh4dURvVExLMUxKUnRhWEZoaGlQWUdtNXk3RUVPakpwbjRZdmVFTkVDY2xXN1NzRGVXK1daVEk4Qlc2MnhLQ0hsWjVHOHVrbjNVMDA2aHJoOU1HVHBib3lFMGtWWkNWMGQ4UVRIQnZOOHhraFptQmU2bTNoVGdwY01iWWgxTEdEK1BFWWdhWnhwSEZ2Q0s2bkNBUW9aYUhkbWp1Nm1tcmhJY2lGWU1pRDBRRnRKdFgyT3pNbUZmdWdybFRuQ2hlK0lqZTJYYWhWeVF4WVkwNklDWk1SdDI4amhocmhjSXU0bWFFQzJnYkRoTk5qanRGQ0o1MktlVWlYNW5UK2FFRW5QYjRpRUJaUVJxM1BQVHJza0RXMUxWa3VLQnkzM29weE5WNUdMYjZGQ081K1kyM0RLVHBCZDN1bnc2SXRHejlEamIwN2lEQmNzV2ljNFRZOExsVDhlbDNsNkw0bytnUzV6UnhnNFJ6ZE1meDFmWEtEN0Fsa2treTI5QmhUV0F4TzI3L241MGJNSmNKVWZYY1ZvdDk4OGFWdVZybDNySncydVhiNnhxdzExbVB2S2FMRHhyUS9mUEQ0NStQSDMwSjZHNFF0VTVhTkhONENXajFmdFBsaCtOWHUzWlhiZm4vblp1RTZRaVkvSlloK1NwREUyTHMrcDJYK3FWZnBadFZjencxQjRDUFN3bzFHcEtNNitlb1RaYnZCWW45NDdtY2c2eTRYdE9JQnk0Q0VHNW1pV0xsaGNJSDd1VytYTUFmb0pkSHBoNk1wVkZvbFA0UTlmbkJlWVBKYVNucHVaVGdIbEl3YTMwcjgwMHRvaUJtMDZNWk9hR2twRVo4OTdvZ0w1TlNNRVNaSm5UdTlxRy9tZTFmTzdScXM1RTBCUkZ2TEYvZGlwSFQ2bTZiWnVPMDNUZWYwWC9USFFhb28xd2dGcEZNS0h1a1VsYllIS1VIUlQ3dEt5eW1ZczlMKys0Yjlpc3puVXRldlZUUCtIUjNzT0dpOWlkdjlSaFVmeGhhNEhIdDV4WGQ0cTlUOWNtU0pZQ1EwMDJLSEtodVVwb1N3dlYyWm52N0hrOXhWZTdEdkp6b1BzVFUxUlNsZ3FkRi91OVRTZCsraUNPamEwaEY5blhieUhycjdRdERSOURuSXN3aUk4Q1JFVVBOK0lHb1h5Rkd6ajViUHcyQ1NHcm9QQndMaldSc0RhTllpdlBBK1V4ZmFEMjlmd0VPcXBRTzdNRXpjWHFyaU9ueGZNVUdvc0xvNVZWSk5hREl1Ly9xR0UzbFBBd0N1Y2RBeXlHM2dQLzRlUDNGcENTM0JnaW1wUm96OD0mcFhhOGcrcWYyNDFWZlA2aEJFM1Q3SHpMdTF3PQ==',
    '_b': '"AYu7vCnoG/dI/ojx3yYJQEko1ki2p2kNcfbi/QIIpHasXrfQDdc9FnS7CZhDDQg92UE="',
    'csrftoken': '1e2fddf1588d72f457f8ace9a1380320',
    '_routing_id': '"4a89049f-b02e-4ec6-8bea-a67aad3174ac"',
    'sessionFunnelEventLogged': '1',
}

headers = {
    'accept': 'application/json, text/javascript, */*, q=0.01',
    'accept-language': 'en-US,en;q=0.9',
    'content-type': 'application/x-www-form-urlencoded',
    'origin': 'https://ca.pinterest.com',
    'priority': 'u=1, i',
    'referer': 'https://ca.pinterest.com/',
    'screen-dpr': '1.25',
    'sec-ch-ua': '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
    'sec-ch-ua-full-version-list': '"Not;A=Brand";v="99.0.0.0", "Google Chrome";v="139.0.7258.139", "Chromium";v="139.0.7258.139"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-model': '""',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"19.0.0"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
    'x-app-version': '07350cf',
    'x-b3-flags': '0',
    'x-b3-parentspanid': '1926a50d0e112007',
    'x-b3-spanid': '019a793a1668bf91',
    'x-b3-traceid': '1926a50d0e112007',
    'x-csrftoken': '1e2fddf1588d72f457f8ace9a1380320',
    'x-pinterest-appstate': 'active',
    'x-pinterest-pws-handler': 'www/[username].js',
    'x-pinterest-source-url': '/stacy_devon/',
    'x-requested-with': 'XMLHttpRequest',
}

data = {
    'source_url': '/stacy_devon/',
    'data': '{"options":{"user_id":"889038920099334404"},"context":{}}',
}

response = requests.post(
    'https://ca.pinterest.com/resource/UserFollowResource/create/',
    cookies=cookies,
    headers=headers,
    data=data,
)