from langchain_community.chat_models import ChatOllama
import json

llm = ChatOllama(model="mistral", temperature=0)

def summarize(text: str):
    prompt = f"""
Summarize the following blog.

Return STRICT JSON:
{{
  "title": "...",
  "summary": "...",
  "bullets": ["...", "...", "..."]
}}

Blog:
{text[:6000]}
"""

    res = llm.invoke(prompt).content

    try:
        return json.loads(res)
    except:
        return {
            "title": "Untitled Blog",
            "summary": res,
            "bullets": []
        }
