import hashlib
import requests
import os.path
import hashlib
from bs4 import BeautifulSoup

def request_page(url: str) -> BeautifulSoup:
    CACHE_ITEM = hashlib.sha1(url.encode("utf-8")).hexdigest()
    CACHE_PATH = f"cache/{CACHE_ITEM}"

    CONTENT = None

    if os.path.exists(CACHE_PATH):
        print("\tCache HIT")
        with open(CACHE_PATH, "r") as f:
            CONTENT = f.read()
    else:
        print("\tCache MISS")
        headers = {
            'User-Agent': 'wikiraiceBOT/0.1.0 (https://alexpts.dev/; mail@alexpts.dev) requests/2.32.3'
        }
        r = requests.get(url, headers=headers)
        if r.status_code != 200:
            raise Exception(f"Failed to request page: {r.status_code}")
        CONTENT = r.text
        with open(CACHE_PATH, "w") as f:
            f.write(CONTENT)

    soup = BeautifulSoup(CONTENT, 'html.parser')
    return soup
