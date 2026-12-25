"""Matching: embeddings shortlist developers, the LLM ranks them, keywords are the last fallback."""
import json
import logging
import math
import os
from functools import lru_cache

from pydantic import BaseModel, Field, TypeAdapter

class Ranked(BaseModel):
    id: int
    score: int = Field(ge=0, le=100)
    reason: str

def profile(d: dict) -> str:
    return f"Skills: {', '.join(d['skills'])}. Product: {d['product']}. City: {d['city']}. Experience: {d['years']} years."

def keyword_rank(checklist: list[str], devs: list[dict]) -> list[dict]:
    results = []
    for d in devs:
        text = profile(d).lower()
        hits = [i for i in checklist if i.lower() in text]
        if hits:
            results.append({"id": d["id"], "score": round(100 * len(hits) / len(checklist)),
                            "reason": "Matches: " + ", ".join(hits)})
    return sorted(results, key=lambda r: -r["score"])[:5]

@lru_cache
def model():
    from fastembed import TextEmbedding  # downloads a small model on first use
    return TextEmbedding("BAAI/bge-small-en-v1.5")

def cosine(a, b) -> float:
    return float(sum(x * y for x, y in zip(a, b)) / (math.hypot(*a) * math.hypot(*b)))

def embedding_rank(checklist: list[str], devs: list[dict], top: int = 5) -> list[dict]:
    query, *vectors = list(model().embed([", ".join(checklist)] + [profile(d) for d in devs]))
    results = [{"id": d["id"], "score": max(0, round(100 * cosine(query, v))),
                "reason": "Similar profile (similarity score)"} for d, v in zip(devs, vectors)]
    return sorted(results, key=lambda r: -r["score"])[:top]

def llm_rank(checklist: list[str], devs: list[dict]) -> list[dict]:
    from anthropic import Anthropic
    prompt = (
        "Rank the developers against the checklist. Use only the data given. "
        "Return only a JSON array of at most 5 objects with keys id, score (0-100), reason.\n"
        f"Checklist: {json.dumps(checklist)}\nDevelopers: {json.dumps(devs)}"
    )
    msg = Anthropic(timeout=20).messages.create(
        model=os.getenv("LLM_MODEL", "claude-haiku-5-5"), max_tokens=1000,
        messages=[{"role": "user", "content": prompt}])
    text = "".join(b.text for b in msg.content if b.type == "text")
    ranked = TypeAdapter(list[Ranked]).validate_json(text[text.index("["): text.rindex("]") + 1])
    known = {d["id"] for d in devs}
    return [r.model_dump() for r in ranked if r.id in known][:5]

def match(checklist: list[str], devs: list[dict]) -> dict:
    use_embeddings = os.getenv("USE_EMBEDDINGS", "1") == "1"
    if os.getenv("ANTHROPIC_API_KEY"):
        try:
            shortlist = devs
            if use_embeddings:
                ids = {r["id"] for r in embedding_rank(checklist, devs, top=20)}
                shortlist = [d for d in devs if d["id"] in ids]
            return {"engine": "llm", "results": llm_rank(checklist, shortlist)}
        except Exception:
            logging.exception("LLM ranking failed")
    if use_embeddings:
        try:
            return {"engine": "embedding", "results": embedding_rank(checklist, devs)}
        except Exception:
            logging.exception("Embedding ranking failed")
    return {"engine": "keyword", "results": keyword_rank(checklist, devs)}
