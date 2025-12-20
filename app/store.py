import sqlite3
import uuid
from datetime import datetime
import json

DB = "data/summaries.db"

def get_conn():
    return sqlite3.connect(DB, check_same_thread=False)

def clear_all():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM summaries")
    conn.commit()
    conn.close()


def exists_by_source_url(source_url: str) -> bool:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "SELECT 1 FROM summaries WHERE source_url = ? LIMIT 1",
        (source_url,)
    )
    exists = cur.fetchone() is not None
    conn.close()
    return exists
    

def init_db():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS summaries (
        id TEXT PRIMARY KEY,
        title TEXT,
        summary TEXT,
        bullets TEXT,
        source_url TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()

def save_summary(title, summary, bullets, source_url):
    conn = get_conn()
    cur = conn.cursor()

    sid = str(uuid.uuid4())
    created_at = datetime.utcnow().strftime("%Y-%m-%d")

    cur.execute("""
    INSERT INTO summaries VALUES (?, ?, ?, ?, ?, ?)
    """, (
        sid,
        title,
        summary,
        json.dumps(bullets),
        source_url,
        created_at
    ))

    conn.commit()
    conn.close()

    return sid

def get_all():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, title, created_at FROM summaries ORDER BY created_at DESC")
    rows = cur.fetchall()
    conn.close()

    return [{"id": r[0], "title": r[1], "created_at": r[2]} for r in rows]

def get_by_id(sid):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM summaries WHERE id=?", (sid,))
    row = cur.fetchone()
    conn.close()

    if not row:
        return None

    return {
        "id": row[0],
        "title": row[1],
        "summary": row[2],
        "bullets": json.loads(row[3]),
        "source_url": row[4],
        "created_at": row[5],
    }
