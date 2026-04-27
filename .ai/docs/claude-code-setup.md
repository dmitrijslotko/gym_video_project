# Claude Code CLI Setup

Claude Code reads `CLAUDE.md` at the project root and `.claude/` for agents, skills, and rules.

## Setup Steps

1. The `CLAUDE.md` file at the project root points Claude Code at `.ai/` for all project knowledge
2. The `.claude/` directory contains:
   - `agents/` — Claude Code agent definitions that reference `.ai/agents/` personas
   - `skills/` — Slash commands (`/implement`, `/review-mode`, `/sync-specs`, etc.)
   - `rules/` — Claude Code rules that defer to `.ai/steering/code-conventions.md`
   - `settings.json` — Permissions and environment variables
3. Copy `.claude/settings.local.json.example` to `.claude/settings.local.json` and customize for your local setup

## How It References `.ai/`

- `CLAUDE.md` tells Claude Code to read `.ai/steering/` for project context
- Agent definitions reference `.ai/agents/` for persona instructions
- Rules files defer to `.ai/steering/code-conventions.md`
- Skills reference `.ai/specs/` for spec locations
