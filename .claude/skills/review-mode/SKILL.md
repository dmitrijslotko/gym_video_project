---
name: review-mode
description: Review implementation against its spec
allowed-tools:
  - Read
  - Glob
  - Grep
  - LS
  - Bash(python -m pytest)
  - Bash(ruff check)
model: sonnet
---

# Review Mode

Read `.ai/agents/reviewer.md` for your full persona and review checklist.

1. Read the spec from `.ai/specs/<feature>/`
2. Identify all files created or modified for this feature
3. Check each acceptance criterion, verify architecture, run tests
4. Produce a structured review report

Invoke with: `/review-mode <feature-name>`
