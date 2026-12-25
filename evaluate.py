"""Compare rankers: is the expected developer in the top 3?"""
import os

from app import ai
from app.db import SEED

KEYS = ["name", "city", "lat", "lng", "skills", "years", "product", "is_private"]
devs = [{"id": i, **dict(zip(KEYS, row))} for i, row in enumerate(SEED, 1)]
CASES = [  # (checklist, expected developer id); add your own harder cases
    (["python", "fastapi"], 1), (["container orchestration", "cloud"], 2),
    (["frontend", "typescript"], 3), (["image recognition"], 4),
    (["billing and money transfers"], 5), (["semantic search"], 6),
]
rankers = {"keyword": ai.keyword_rank, "embedding": ai.embedding_rank}
if os.getenv("ANTHROPIC_API_KEY"):
    rankers["llm"] = ai.llm_rank
for name, rank in rankers.items():
    hits = sum(want in [r["id"] for r in rank(c, devs)[:3]] for c, want in CASES)
    print(f"{name}: {hits}/{len(CASES)} in top 3")
