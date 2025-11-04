# Short video walkthrough script (voiceover)

Hi — this is a short walkthrough of the Compliant Chat Framework prototype.

1. Intro (5-8s)
- "This is an early prototype of a compliant AI chat agent framework. It demonstrates the balance between predictability and flexibility."

2. Architecture (15s)
- Show repo tree.
- "The project uses FastAPI for the service, a small agents package that defines an Agent interface and a CompliantAgent, plus an optional OpenAI client."

3. Demo (30s)
- Start the app locally: `uvicorn app.main:app --reload`
- Show sending a POST to `/chat` with predictable mode and flexible mode, highlight audit trail in response.

4. Compliance highlights (20s)
- "Predictable mode uses deterministic templates and safety checks. Flexible mode uses an LLM client if configured, else a mocked deterministic LLM to aid reproducible tests."

5. Deployment (10s)
- "Dockerfile provided; run with `docker build` and `docker run`."

6. Closing (5s)
- "Thanks — repo is ready for review. Time spent: about 3.5 hours."
