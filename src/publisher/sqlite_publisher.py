# src/publisher/sqlite_publisher.py
import os
import sqlite3
import uuid
import json
from typing import Dict

DB_PATH = os.getenv("DB_PATH", "./data/summaries.db")
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)


def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


# 🔥 CLEANER — removes ALL markdown junk
def _clean_text(text: str) -> str:
    if not text:
        return ""
    return (
        text.replace("**", "")
            .replace("__", "")
            .replace("*", "")
            .strip()
    )


def publish_summary(summary_obj: Dict) -> str:
    """
    summary_obj: {
        'title': str,
        'summary': str,
        'bullets': list[str],
        'url': str
    }
    """
    conn = get_conn()
    cur = conn.cursor()

    doc_id = str(uuid.uuid4())

    title = _clean_text(summary_obj.get("title"))
    summary = _clean_text(summary_obj.get("summary"))
    bullets = [_clean_text(b) for b in summary_obj.get("bullets", [])]

    bullets_json = json.dumps(bullets)

    cur.execute(
        """
        INSERT INTO summaries (id, title, summary, bullets, source_url)
        VALUES (?, ?, ?, ?, ?)
        """,
        (doc_id, title, summary, bullets_json, summary_obj.get("url"))
    )

    conn.commit()
    conn.close()

    base = os.getenv("BASE_URL", "http://localhost:8000")
    return f"{base}/summaries/{doc_id}"


def get_summary(doc_id: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM summaries WHERE id = ?", (doc_id,))
    row = cur.fetchone()
    conn.close()

    if not row:
        return None

    bullets = json.loads(row["bullets"]) if row["bullets"] else []

    return {
        "id": row["id"],
        "title": _clean_text(row["title"]),
        "summary": _clean_text(row["summary"]),
        "bullets": [_clean_text(b) for b in bullets],
        "source_url": row["source_url"],
        "created_at": row["created_at"]
    }


def list_summaries(limit: int = 50):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, title, created_at FROM summaries ORDER BY created_at DESC LIMIT ?",
        (limit,)
    )
    rows = cur.fetchall()
    conn.close()

    return [
        {
            "id": r["id"],
            "title": _clean_text(r["title"]),
            "created_at": r["created_at"]
        }
        for r in rows
    ]
