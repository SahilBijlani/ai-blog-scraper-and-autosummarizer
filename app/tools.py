import json
from langchain.tools import tool
from app.scraper import scrape_blog_links, scrape_blog_content
from app.summarizer import summarize
from app.store import save_summary, exists_by_source_url


@tool
def discover_blog_links(site_url: str) -> list:
    """Discover blog article URLs from a blog homepage."""
    return scrape_blog_links(site_url)


@tool
def scrape_blog(url: str) -> str:
    """Scrape full blog article text."""
    return scrape_blog_content(url)


@tool
def summarize_and_store(payload: str) -> str:
    """
    Store summary.
    Input JSON:
    { "content": "...", "source_url": "..." }
    """
    data = json.loads(payload)

    if exists_by_source_url(data["source_url"]):
        return "SKIPPED"

    result = summarize(data["content"])

    sid = save_summary(
        title=result["title"],
        summary=result["summary"],
        bullets=result["bullets"],
        source_url=data["source_url"],
    )

    return f"/summaries/{sid}"
