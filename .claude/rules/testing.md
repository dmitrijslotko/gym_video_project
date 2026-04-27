# Testing Rules

This project follows Test-Driven Development (TDD). See `.ai/steering/code-conventions.md` for the full TDD workflow.

Key points:

- Red → Green → Refactor for every task
- Test files next to source: `service.py` → `test_service.py`
- Every acceptance criterion gets a test before implementation
- Use `pytest`, fixtures, and `conftest.py`
