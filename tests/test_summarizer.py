# tests/test_summarizer.py
from src.summarizer.ollama_mistral import parse_ollama_output

def test_parse_simple():
    sample = "TITLE: Test Title\nThis is a short summary.\n- first\n- second\n- third"
    out = parse_ollama_output(sample)
    assert out["title"] == "Test Title"
    assert "first" in out["bullets"]
