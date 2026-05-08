
from urllib.parse import unquote, quote

def to_start_url(value: str) -> str:
    value = value.strip()
    if value.startswith("http"):
        return value
    return "https://en.wikipedia.org/wiki/" + quote(value.replace(" ", "_"))

def to_target_title(value: str) -> str:
    value = value.strip()
    if value.startswith("http"):
        if "/wiki/" in value:
            value = value.split("/wiki/", 1)[1]
    return unquote(value).replace("_", " ").strip()