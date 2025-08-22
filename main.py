import time
from follow_instagram import  click_follow
from instagram_job import get_latest_instagram_job
from instagram_api import complete_job,skip_job
from like__reel_instagram import click_heart
from config import ACCOUNT_ID

def main():
    cookie=input("Nhập cookie: ")
    n = int(input("Nhập số lần muốn chạy: "))

    price=0
    time_success=0
    for i in range(1, n + 1):
        print(f"\n=== Lần {i}/{n} ===")
        job_data = get_latest_instagram_job()
        if not job_data:
            print("[-] Không có job để thực hiện, chờ 5 giây...")
            time.sleep(5)
            continue

        if "/p/" in job_data["link"] or "reel" in job_data["link"]:
            success=click_heart(cookie, job_data)

        else:
            success = click_follow(cookie, job_data)

        if success:
            if complete_job(job_data):
                price+=job_data["price_after_cost"]
                print("[+] Hoàn tất job thành công!")
                print(f"[+] Total price: {price}")
                time_success+=1
            else:
                print("[!] complete_job thất bại, gửi report...")
                skip_job(job_data)
        else:
            print("[!] Job bị lỗi!")
            skip_job(job_data)

        print(f"[+] Hoàn tất lần {time_success} / {n}")
        print("[*] Đợi 5 giây trước khi job tiếp theo...", end="", flush=True)
        for j in range(10):
            print(".", end="", flush=True)
            time.sleep(1)
        print(" ✅")
        print(f"Đã hoàn thanh job tài khoản {ACCOUNT_ID} ")

if __name__ == "__main__":
    main()
