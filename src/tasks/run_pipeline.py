# src/tasks/run_pipeline.py
import os
from src.scraper.crawler import crawl_tag
from src.scraper.parser import parse_article
from src.summarizer.ollama_mistral import summarize_text
from src.publisher.sqlite_publisher import publish_summary
from src.notifier.email_notify import send_email
import time

TAG = os.getenv("SCRAPE_TAGS", "python").split(",")[0]
MAX_PAGES = int(os.getenv("SCRAPE_MAX_PAGES", 2))
USER_EMAILS = os.getenv("NOTIFY_EMAILS", "")  # comma-separated emails

def run():
    urls = crawl_tag(TAG, max_pages=MAX_PAGES)
    print(f"Crawled {len(urls)} article links")
    for url in urls:
        try:
            art = parse_article(url)
            if not art["content"] or len(art["content"]) < 200:
                print("Skipping short/no-content:", url)
                continue
            s = summarize_text(art["content"])
            summary_text = s.get("summary") or s.get("raw")
            bullets = s.get("bullets", [])
            title = s.get("title") or art.get("title")
            publish_url = publish_summary({
                "title": title,
                "summary": summary_text,
                "bullets": bullets,
                "url": url
            })
            print("Published:", publish_url)
            # notify via email if configured
            if USER_EMAILS:
                for email in [e.strip() for e in USER_EMAILS.split(",") if e.strip()]:
                    subject = f"Summary: {title}"
                    body = f"{title}\n\nSource: {url}\n\nSummary:\n{summary_text}\n\nLink: {publish_url}"
                    try:
                        send_email(email, subject, body)
                        print("Sent email to", email)
                    except Exception as e:
                        print("Failed sending email to", email, e)
            # polite delay
            time.sleep(2)
        except Exception as e:
            print("Error processing", url, e)

if __name__ == "__main__":
    run()
