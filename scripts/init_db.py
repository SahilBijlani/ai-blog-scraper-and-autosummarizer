#!/usr/bin/env python3
import sqlite3
import os

DB_PATH = os.getenv("DB_PATH", "./data/summaries.db")
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

conn = sqlite3.connect(DB_PATH)
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS summaries (
    id TEXT PRIMARY KEY,
    title TEXT,
    summary TEXT,
    bullets TEXT,         -- JSON string for list of bullets
    source_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")
conn.commit()
conn.close()
print("Initialized DB at", DB_PATH)
