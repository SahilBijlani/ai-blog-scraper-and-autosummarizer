# src/scraper/crawler.py
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
DEVTO_BASE = "https://dev.to"

def crawl_tag(tag: str, max_pages: int = 2):
    urls = []
    for page in range(1, max_pages + 1):
        url = f"{DEVTO_BASE}/t/{tag}?page={page}"
        print("Fetching:", url)
        r = requests.get(url, timeout=15)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        # anchor used in dev.to listing
        for a in soup.select("a.crayons-story__hidden-navigation-link"):
            href = a.get("href")
            if href:
                full = urljoin(DEVTO_BASE, href)
                urls.append(full)
    # dedupe preserving order
    seen = set()
    out = []
    for u in urls:
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out
