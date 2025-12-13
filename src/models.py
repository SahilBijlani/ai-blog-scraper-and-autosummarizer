# src/models.py
from typing import TypedDict, List

class Article(TypedDict):
    url: str
    title: str
    author: str | None
    date: str | None
    content: str

class Summary(TypedDict):
    id: str
    title: str
    summary: str
    bullets: List[str]
    source_url: str
