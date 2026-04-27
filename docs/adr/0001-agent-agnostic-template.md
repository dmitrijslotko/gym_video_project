# 0001 — Agent-Agnostic Project Template

## Status

Accepted

## Date

2026-04-21

## Context

The original AI-friendly project template stored all project knowledge inside `.kiro/` (steering, specs, hooks, agents). This made `.kiro/` both the Kiro IDE config directory and the source of truth for project context. Other agents (Claude Code, Cursor) had to either duplicate this content or reach into `.kiro/` — a directory they don't natively understand.

## Decision

Introduce `.ai/` as the **agent-agnostic source of truth** for all project knowledge:

- `.ai/steering/` — product context, tech stack, structure, code conventions
- `.ai/specs/` — feature specifications (requirements, design, tasks)
- `.ai/agents/` — agent persona definitions (architect, implementer, reviewer, retrospective)
- `.ai/hooks/` — automation definitions in plain markdown (not tool-specific format)
- `.ai/docs/` — per-agent setup guides

Agent-specific directories become **thin wrappers**:

- `.kiro/steering/*.md` — Kiro frontmatter + `#[[file:.ai/steering/...]]` references
- `.kiro/agents/*.md` — Kiro agent config pointing at `.ai/agents/`
- `.kiro/hooks/*.kiro.hook` — Kiro-format JSON implementing `.ai/hooks/` definitions
- `.claude/` + `CLAUDE.md` — Claude Code config pointing at `.ai/`
- `.cursorrules` — Cursor rules pointing at `.ai/`

## Consequences

- Single place to edit project knowledge (`.ai/`) — all agents pick it up
- Adding a new agent means writing one thin wrapper, not duplicating content
- `.kiro/` steering files are slightly indirect (reference via `#[[file:...]]`)
- Specs live in `.ai/specs/` not `.kiro/specs/` — Kiro spec mode may need to be pointed there
- Hook definitions are documented generically in `.ai/hooks/` and implemented per-tool (only Kiro hooks exist currently)
