import time
import requests
from config import URLS, CHECK_INTERVAL

def check_url(url):
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print(f"[OK] {url}")
        else:
            print(f"[WARNING] {url} returned {response.status_code}")
    except requests.RequestException:
        print(f"[DOWN] {url}")

print("URL Monitoring Tool Started")

while True:
    for url in URLS:
        check_url(url)
    print("-" * 40)
    time.sleep(CHECK_INTERVAL)
