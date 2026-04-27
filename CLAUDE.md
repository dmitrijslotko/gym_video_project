# Project Context

This project follows **spec-driven development**. All project knowledge lives in `.ai/` — the agent-agnostic source of truth.

## Read These First

- `.ai/steering/product.md` — product goals and business context
- `.ai/steering/tech.md` — technology stack and constraints
- `.ai/steering/structure.md` — project layout and conventions
- `.ai/steering/code-conventions.md` — coding standards, TDD, git conventions
- `docs/architecture.md` — system architecture

## Specs

Feature specs live in `.ai/specs/`. Before implementing any feature:

1. Read `.ai/specs/<feature>/requirements.md` — acceptance criteria (EARS notation)
2. Read `.ai/specs/<feature>/design.md` — architecture, interfaces, diagrams
3. Read `.ai/specs/<feature>/tasks.md` — ordered implementation checklist

**Never start coding without a spec.** If no spec exists, create one first.

## Agent Personas

Role-specific instructions live in `.ai/agents/`:

- `.ai/agents/architect.md` — spec & design work (read-only)
- `.ai/agents/implementer.md` — code execution from specs (TDD)
- `.ai/agents/reviewer.md` — code review & QA (read-only)
- `.ai/agents/retrospective.md` — retroactive spec generation for existing codebases
