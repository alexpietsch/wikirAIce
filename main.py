from modules.request_page import request_page
from modules.parse_links import parse_links
from modules.embedding_compare import compare_embeddings
import time
from urllib.parse import unquote
from pathlib import Path
import os

from modules.utils import to_start_url, to_target_title

start_input = input("Start (title or URL): ").strip()
target_input = input("Target (title or URL): ").strip()

START_URL = to_start_url(start_input)
TARGET_TITLE = to_target_title(target_input)

current_page = ""

def init():
    print("Initializing...")
    Path("cache").mkdir(parents=True, exist_ok=True)
    if os.path.exists("cache/visited_pages.txt"):
        os.remove("cache/visited_pages.txt")
    with open('cache/visited_pages.txt', 'w'):
	    pass

if __name__ == "__main__":
    init()
    print(f"Starting search. Start: {unquote(START_URL)}, Target: {TARGET_TITLE}")
    start_time = time.time()
    while current_page != TARGET_TITLE:
        print(f"\t\n---\nRequesting page: {START_URL}")
        soup = request_page(START_URL)
        links = parse_links(soup)
        result = compare_embeddings(links, TARGET_TITLE, current_page)
        print(f"\tMax similarity: {result['link_text']} ({result['similarity']})")
        current_page = result["link_text"]
        START_URL = "https://en.wikipedia.org" + links[result["link_text"]]
    end_time = time.time()
    print(f"\n---\nTarget page '{current_page}' found. Time taken: {end_time - start_time:.2f} seconds")
