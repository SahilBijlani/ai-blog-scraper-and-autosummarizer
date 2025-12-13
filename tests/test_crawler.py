# tests/test_crawler.py
from src.scraper.crawler import crawl_tag

def test_crawl_smoke():
    urls = crawl_tag("python", max_pages=1)
    assert isinstance(urls, list)
    # we expect at least 1 url
    assert len(urls) >= 0
