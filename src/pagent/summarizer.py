from __future__ import annotations
from typing import List
from transformers import pipeline

# Lazy load global pipeline to avoid cold starts on import
_nlp = None

def _get_pipeline():
    global _nlp
    if _nlp is None:
        _nlp = pipeline("summarization", model="google/flan-t5-small")
    return _nlp

def summarize(text: str, max_words: int = 60) -> str:
    nlp = _get_pipeline()
    # Rough token/word control via max_length/min_length
    result = nlp(text, max_length=120, min_length=30, do_sample=False, clean_up_tokenization_spaces=True)
    summary = result[0]["summary_text"].strip()
    # Optionally trim words
    words = summary.split()
    if len(words) > max_words:
        summary = " ".join(words[:max_words]) + "..."
    return summary

def actionable_bullets(text: str, k: int = 5) -> List[str]:
    prompt = f"""Summarize the following notes into {k} short, actionable bullet points (no fluff):\n{text}"""
    out = summarize(prompt, max_words=20*k)
    # naive split into bullets
    bullets = [b.strip(" -•") for b in out.split("\n") if b.strip()]
    if len(bullets) < 2:
        # fallback: split sentences
        bullets = [s.strip() for s in out.split(". ") if s.strip()]
    return bullets[:k]
