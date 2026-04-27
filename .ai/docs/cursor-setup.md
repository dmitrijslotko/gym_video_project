# Cursor Setup

Cursor reads `.cursorrules` at the project root.

## Setup Steps

1. The `.cursorrules` file at the project root points Cursor at `.ai/` for all project knowledge
2. No other configuration needed

## How It References `.ai/`

The `.cursorrules` file instructs Cursor to read:

- `.ai/steering/` for project context and conventions
- `.ai/specs/` for feature specifications
- `.ai/agents/` for role-specific behavior when asked to design, implement, or review
