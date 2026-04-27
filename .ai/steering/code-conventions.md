# Code Conventions

## Language

- Python for backend scripts (downloader CLI, Lambda functions)
- React (JavaScript/JSX) for the web portal SPA
- Terraform (HCL) for infrastructure as code
- Follow PEP 8 and PEP 257 conventions for Python
- Follow `terraform fmt` conventions for Terraform

## Naming

- Files/modules: `snake_case.py`
- Classes: `PascalCase`
- Functions/variables: `snake_case`
- Constants: `UPPER_SNAKE_CASE`
- Private members: prefix with `_` (single underscore)
- Tests: `test_<name>.py` next to source file

## Formatting

- Use the project's configured formatter (Ruff, Black, etc.)
- Max line length: 88 characters (Black default)
- Use type hints for all function signatures and return types
- Group imports: stdlib → third-party → local, separated by blank lines (isort order)

## General

- Use f-strings over `.format()` or `%` formatting
- Use early returns to reduce nesting
- Keep functions under 30 lines where practical
- Use `pathlib.Path` over `os.path`
- Use `dataclasses` or `pydantic` models for structured data, not raw dicts

## Documentation — Every Function Must Be Documented

Every function, method, and class must have a Google-style docstring. No exceptions.

```python
def authenticate(email: str, password: str) -> TokenPair:
    """Verify user credentials and return a JWT token pair.

    Looks up the user by email, verifies the password hash,
    and generates access + refresh tokens on success.

    Args:
        email: The user's registered email address.
        password: The plaintext password to verify.

    Returns:
        A TokenPair containing access_token and refresh_token.

    Raises:
        InvalidCredentialsError: If the email is not found or
            the password does not match.
    """
```

Rules:

- First line: imperative summary of what the function does (one line, ends with period)
- Extended description if behavior is non-obvious (optional but encouraged)
- `Args:` section for every parameter — describe purpose, not just type
- `Returns:` section describing what is returned and its meaning
- `Raises:` section for every exception the function can raise
- Class docstrings describe purpose and key attributes
- Module docstrings describe the module's role in the system
- `# TODO:` comments are acceptable for planned work but must reference a spec or task

## Deployment Config Consistency

When a task changes a default value in application code (e.g., `config.py` env var defaults, threshold values):

- Search Terraform configs and `configs/**/*.tfvars` for hardcoded references to the same variable name
- If a hardcoded override exists, create a companion task to update the deployment config to match the new default
- If the override is intentionally different per environment, document it with a comment explaining why

## Structured Logging

All applications must use structured JSON logging.

### Required Setup

- Use Python `logging` stdlib with a JSON formatter
- Every log line must be a single JSON object written to stdout
- Required fields: `timestamp` (ISO 8601 UTC), `level`, `message`, `service`
- Correlation fields per execution context: `run_id`, `request_id`, or equivalent

### Rules

- Do not use `print()` for operational logging — always use the `logging` module
- Never log sensitive data (credentials, tokens, secrets)
- Use appropriate log levels consistently
- Include contextual fields as structured data, not string interpolation

## Error Handling

- Use custom exception classes extending a base `AppError`
- Always include error codes for API responses
- Log errors with structured context (request ID, user ID, operation)
- Use specific exception types — avoid bare `except:` or `except Exception:`

## API Design

- RESTful endpoints: `GET /resources`, `POST /resources`, `GET /resources/:id`
- Consistent response envelope: `{ "data": ..., "error": ..., "meta": ... }`
- Validate all inputs at the boundary (router/view level) using Pydantic

## Database

- Use migrations for all schema changes — never manual DDL
- Name migrations with timestamps: `20260408_add_users_table.py`
- Foreign keys and indexes are required, not optional

## Test-Driven Development (TDD)

This project follows strict TDD. For every task:

1. **Red** — Write a failing test first that defines the expected behavior
2. **Green** — Write the minimum code to make the test pass
3. **Refactor** — Clean up while keeping tests green

Rules:

- Never write implementation code without a failing test that demands it
- Test files are created before their corresponding source files
- Each acceptance criterion from `requirements.md` gets a test before it gets an implementation
- Run `pytest` between each step to verify the cycle

## Git Conventions

### Commit Messages

Format: `<type>(<scope>): <description>`

Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `infra`

Examples:

- `feat(auth): add JWT token refresh endpoint`
- `fix(api): handle null response from payment gateway`
- `infra(terraform): add RDS cluster for metrics database`

### Branches

- `main` — production-ready
- `feature/<spec-name>` — feature work tied to a spec
- `fix/<issue-id>` — bug fixes
- `infra/<topic>` — infrastructure/Terraform changes

### Workflow

- One commit per completed task from `tasks.md` where practical
- Squash WIP commits before merging
- Never force-push to shared branches

## Bug Fix Retrospective

After a bug is successfully fixed and verified, trace back to why it appeared:

1. **Which spec phase missed it?** — Requirements, design, tasks, or tests?
2. **Why wasn't it caught?** — Scope too narrow, wrong assumption, uncovered boundary?
3. **What would have prevented it?** — A specific test, steering rule, validation step?
4. **Action item** — If repeatable, add it as a steering rule or spec template improvement

Document the retrospective in the bugfix commit or PR description.

TODO: Customize these conventions for your team.
