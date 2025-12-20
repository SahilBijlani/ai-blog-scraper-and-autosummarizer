from app.scraper import scrape_blog_links, scrape_blog_content
from app.summarizer import summarize
from app.store import save_summary, exists_by_source_url


def run_pipeline(site_url: str):
    print(f"[PIPELINE] Scraping site: {site_url}")

    links = scrape_blog_links(site_url)
    print(f"[PIPELINE] Found {len(links)} blogs")

    for url in links:
        if exists_by_source_url(url):
            print(f"[SKIP] {url}")
            continue

        print(f"[SCRAPE] {url}")
        content = scrape_blog_content(url)

        if not content.strip():
            print(f"[EMPTY] {url}")
            continue

        result = summarize(content)

        save_summary(
            title=result["title"],
            summary=result["summary"],
            bullets=result["bullets"],
            source_url=url,
        )

        print(f"[SAVED] {url}")

    print("[PIPELINE] DONE")
