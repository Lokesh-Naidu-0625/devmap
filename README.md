# DevMap
Find developers on a world map and match them to a checklist.

## Run
    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload

Open http://127.0.0.1:8000 (API docs at /docs).

Optional: set ANTHROPIC_API_KEY for LLM ranking. Without it, keyword matching is used.
Set JWT_SECRET before deploying. Developer data is fictional.

## Updating from the first version
Delete devmap.db (the table has a new github_url column; sample developers have none yet).

## Test and evaluate
    python -m pytest
    python evaluate.py
