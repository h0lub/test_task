# Compliant Chat Framework — Early Prototype

**What this is:**  
A clean, modular Python prototype for a framework to build **compliant AI chat agents** that balance **predictability** and **flexibility**.  
Tech: **FastAPI**, modular agent interface, simple compliance rules, optional OpenAI integration (pluggable), Dockerized for production.

**Deliverables included:**

- Production-style Python package with modules and docstrings
- FastAPI web service (`/chat`, `/health`)
- Agent interface + a `CompliantAgent` (rule-based + optional LLM fallback)
- Logging, request ID middleware, audit trail support
- Dockerfile and `docker-compose.yml`
- Tests (`pytest`)
- Linting / formatting configs (`.flake8`, `pyproject.toml`, `pre-commit`)
- `Makefile` with useful commands
- Detailed instructions below

**How to use (local, development):**

1. Create virtualenv and install:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the app:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

3. Chat endpoint:
POST `http://localhost:8000/chat` with JSON:

```json
{
  "user_id": "candidate-123",
  "messages": [
    {"role": "user", "content": "Hi, help me draft an offer letter."}
  ],
  "mode": "predictable"  // or "flexible"
}
```

**Docker (production-like):**
Build:
```bash
docker build -t compliant-chat-framework:latest .
```
Run:
```bash
docker run -p 8000:8000 --env-file .env -e "APP_ENV=production" compliant-chat-framework:latest
```

**Notes:**
- To enable real LLM calls set `OPENAI_API_KEY` in `.env`. By default the demo uses a deterministic mocked LLM for reproducibility.
- The project is intentionally small but structured for extension: add connectors, policy engines, or more agents in `agents/`.

**Time spent on prototype:** _~3.5 hours_ (design, implementation, tests, docs, packaging, README).

See `./docs/VIDEO_SCRIPT.md` for a voiceover script you can record as a short walkthrough.
