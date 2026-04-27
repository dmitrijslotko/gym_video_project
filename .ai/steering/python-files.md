# Python File Context

When working with Python files, remember:

- Run `make lint` before committing to catch issues early
- Use type hints on all function signatures — `mypy` strict mode is the goal
- Prefer `raise` over returning error codes; let exceptions propagate to the boundary
- Use `logging` module with structured fields, not `print()`
- All new modules need a corresponding `test_<name>.py` file next to them
- Every function, method, and class must have a Google-style docstring (Args, Returns, Raises)
- Python is used for backend scripts and Lambda functions; React is used for the web portal
