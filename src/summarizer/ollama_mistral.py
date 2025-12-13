import os
import subprocess
from typing import Dict, List

MODEL = os.getenv("OLLAMA_MODEL", "mistral")
WORDS = int(os.getenv("SUMMARY_WORD_LIMIT", 180))

PROMPT_TEMPLATE = """
Summarize the following article in about {words} words.
Provide:
1) A short summary paragraph
2) Three bullet key takeaways (each on their own line, prefix with "- ")
3) A short, catchy title (single line) labeled "TITLE:"

Article:
{text}
"""

def call_ollama(prompt: str, model: str = MODEL) -> str:
    try:
        proc = subprocess.run(
            ["ollama", "run", model],
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=120
        )
        out = proc.stdout.decode("utf-8").strip()
        if not out:
            raise RuntimeError("Ollama returned no output.\n" + proc.stderr.decode())
        return out
    except FileNotFoundError:
        raise RuntimeError("Ollama is not installed or not in PATH.")


def parse_ollama_output(text: str) -> Dict:
    import re

    # Remove ALL markdown bold/italic formatting
    cleaned = (
        text.replace("**", "")
            .replace("__", "")
            .replace("*", "")
    )

    lines = [l.strip() for l in cleaned.splitlines() if l.strip()]
    title = None
    bullets = []
    summary_lines = []

    for line in lines:
        if line.upper().startswith("TITLE:"):
            title = line.split(":", 1)[1].strip()
            continue
        if line.startswith("- "):
            bullets.append(line[2:].strip())
            continue
        summary_lines.append(line)

    summary_text = "\n".join(summary_lines).strip()

    # Remove leftover "Summary:" headings if present
    if summary_text.lower().startswith("summary:"):
        summary_text = summary_text[8:].strip()

    return {
        "title": title,
        "summary": summary_text,
        "bullets": bullets
    }


def summarize_text(article_text: str, words: int = WORDS) -> Dict:
    prompt = PROMPT_TEMPLATE.format(words=words, text=article_text[:20000])
    raw = call_ollama(prompt)
    parsed = parse_ollama_output(raw)

    # Fallback title creation
    if not parsed.get("title"):
        parsed["title"] = parsed["summary"][:80]

    parsed["raw"] = raw
    return parsed
