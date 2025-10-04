# Task 2 - AI Tutor Orchestrator (Complete Solution)

This is a complete, runnable FastAPI-based orchestrator for Task 2 with:
- Pydantic models for `UserInfo` and tool-specific schemas.
- A rule-based extractor that maps chat input to tool inputs.
- A dispatcher that routes validated inputs to mock tool clients.
- Structured error handling, OpenAPI examples, demo script, and tests.

## Run locally
1. Create virtual env & install:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Start server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```
3. Open docs at `http://localhost:8000/docs` to try example requests.

## Project layout
- app/
  - main.py          # FastAPI app + endpoints
  - models.py        # Pydantic models for request/response
  - extractor.py     # Rule-based parameter extraction
  - dispatcher.py    # Orchestrates tool calls & validation
  - tools.py         # Mock tool clients (NoteMaker, Flashcard, ConceptExplainer)
- tests/
  - test_extractor.py
  - test_main.py
- demo.sh            # Demo curl flows

## What this implements (mapped to Task-2 spec)
- Exact Pydantic schemas for user_info and tools.
- Intelligent/heuristic parameter extraction with `missing_params`.
- Validation and structured error responses with helpful `error_code` and `details`.
- In-memory personalization store (session) demonstrating adaptation.
- Example OpenAPI request bodies and examples available in FastAPI docs.

---
If you want additional integrations (LangChain/LangGraph), DB-backed sessions, or real tool backends, tell me and I will extend this branch.
