# Detailed README (extra)

This project is intentionally small, but follows production-like practices:

- **Modularity:** `agents/` contains interfaces and implementations. Add new agents easily.
- **Pluggable LLMs:** `agents/llm_client.py` is a wrapper you can extend.
- **Safety / Compliance:** Example safety checks in `CompliantAgent._safety_check`.
- **Audit trail:** All responses return `audit` metadata showing checks and whether LLM used.
- **Testing:** Pytest tests included. Use mocked LLM for deterministic CI.

## Extending
- Add policy engine for role-based or jurisdictional policies.
- Add persistent conversation store (Redis/Postgres).
- Add connectors (Slack, MS Teams) behind an adapter layer.
- Integrate a policy decision point (PDP) for dynamic guardrails.
