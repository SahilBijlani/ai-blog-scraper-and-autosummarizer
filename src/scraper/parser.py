# src/scraper/parser.py
import requests
from bs4 import BeautifulSoup

def parse_article(url: str) -> dict:
    r = requests.get(url, timeout=20)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")

    title_tag = soup.find("h1")
    title = title_tag.get_text(strip=True) if title_tag else "Untitled"

    article_body = soup.find("div", {"class": "crayons-article__main"})
    paragraphs = []
    if article_body:
        for node in article_body.find_all(['p', 'h2', 'li']):
            txt = node.get_text(strip=True)
            if txt:
                paragraphs.append(txt)
    content = "\n\n".join(paragraphs)
    # fallback: if content short, attempt reading article tag
    if not content:
        article_tag = soup.find("article")
        if article_tag:
            content = article_tag.get_text("\n\n", strip=True)

    author = None
    author_tag = soup.find("a", {"class": "crayons-story__secondary"})
    if author_tag:
        author = author_tag.get_text(strip=True)

    date = None
    time_tag = soup.find("time")
    if time_tag and time_tag.has_attr("datetime"):
        date = time_tag["datetime"]

    return {"url": url, "title": title, "author": author, "date": date, "content": content}
