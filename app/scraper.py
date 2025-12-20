import requests
from bs4 import BeautifulSoup


def scrape_blog_links(site_url: str) -> list:
    """
    Discover blog links using RSS (works for JS-heavy sites).
    """
    if "cloudflare.com" in site_url:
        rss_url = "https://blog.cloudflare.com/rss/"
    else:
        raise ValueError("No RSS configured for this site")

    resp = requests.get(rss_url, timeout=15)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "xml")

    links = []
    for item in soup.find_all("item"):
        link = item.find("link").text.strip()
        links.append(link)

    return links


def scrape_blog_content(url: str) -> str:
    """
    Scrape article text from Cloudflare blog post.
    """
    html = requests.get(url, timeout=15).text
    soup = BeautifulSoup(html, "html.parser")

    article = soup.find("article")
    if not article:
        return ""

    return article.get_text(separator="\n", strip=True)
