# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

GoodFoods — a Streamlit-based conversational AI restaurant reservation assistant. An LLM (LLaMA 3.3 via Groq/Together AI) drives a tool-calling loop to search restaurants, check availability, and make/modify reservations, backed by a local SQLite database.

## Setup & run

```bash
pip install -r requirements.txt
cp .env.example .env               # set LLM_API_KEY; LLM_API_URL/LLM_MODEL are optional
cd data && python restaurant_generator.py   # must run from inside data/ — writes ./restaurants.json (relative path)
streamlit run app.py               # http://localhost:8501
```

`data/restaurants.json` must be regenerated before running the app — `DatabaseManager._load_restaurants()` only catches `FileNotFoundError`, not invalid/empty JSON, so an empty or missing file crashes app startup.

## Structure

- `app.py` — Streamlit entrypoint (chat UI)
- `src/agent/` — `orchestrator.py` (tool-calling loop), `conversation_manager.py` (20-message sliding history window, hardcoded)
- `src/llm/` — `client.py` (raw `requests`-based HTTP client), `prompts.py` (system prompt + tool JSON schemas)
- `src/database/` — `db_manager.py` (raw `sqlite3` CRUD; `data/reservations.db` auto-created on first run, gitignored)
- `src/tools/` — `base_tool.py` (ABC) + 5 tool implementations (search / check_availability / make / modify / recommend reservation)
- `data/restaurant_generator.py` — Faker-based synthetic restaurant data generator

## Linting

`ruff` is configured via `pyproject.toml` (not yet in `requirements.txt` — install with `pip install -r requirements-dev.txt`). Run `ruff check .` before committing Python changes.

## Known issues (current state)

This is an early-stage codebase — do not assume these work without checking:

- **Tool-calling integration is likely broken**: `AgentOrchestrator.process_message()` calls `self.llm.chat(messages=messages, tools=...)` and reads `response.choices[0].message.tool_calls`, but `LLMClient.chat()` doesn't accept a `tools` kwarg and returns a plain `str`, not an OpenAI-SDK-style response object.
- **Tests are empty stubs**: `tests/test_agent.py`, `tests/test_integration.py`, `tests/test_tools.py` are all 0 bytes. `pytest` isn't even listed in `requirements.txt`. `pytest tests/` currently reports "no tests ran," not real verification.
- **`src/database/schema.sql` is dead code**: the live schema is created inline in `DatabaseManager._init_db()` (different columns/tables) — don't edit `schema.sql` expecting it to affect runtime behavior.
- **`src/utils/validators.py` is empty**: no real input validation currently exists for reservation fields (email, phone, party size, etc.).
- **Unused dependencies** in `requirements.txt`: `openai`, `groq`, `mcp`, `asyncio`, `sqlalchemy`, `pydantic` are listed but not imported anywhere. `requests` is used (in `src/llm/client.py`) but not listed — likely a missing/implicit dependency.
- **`docs/*.md`** (business_strategy, demo_video_link, prompt_engineering, use_case_document) are all empty placeholders.
