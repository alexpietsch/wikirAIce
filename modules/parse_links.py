
from urllib.parse import unquote
from bs4 import BeautifulSoup

def parse_links(soup: BeautifulSoup) -> dict[str, str]:
    link_dict = {}
    for link in soup.find_all('a', href=True):
        if link['href'].startswith("/wiki") and ":" not in link['href']:
            original_link = link['href']
            parsed_link = unquote(link['href']).replace("_", " ").replace("#", "").replace("/wiki/", "")
            link_dict[parsed_link] = original_link
    return link_dict
