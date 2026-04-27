# AI Project Knowledge (Agent-Agnostic)

This directory is the **single source of truth** for all project context, conventions, specifications, and agent personas. It is tool-independent — no agent-specific syntax or config lives here.

Agent-specific directories (`.kiro/`, `.claude/`, `.cursor/`, etc.) are thin wrappers that reference this folder.

## Structure

```
.ai/
├── steering/          # Project knowledge: product, tech stack, structure, conventions
├── specs/             # Feature specifications (requirements → design → tasks)
│   ├── _templates/    # Blank spec templates
│   └── example-login/ # Filled-in example
├── agents/            # Agent persona definitions (architect, implementer, reviewer, etc.)
├── hooks/             # Automation definitions (lint, test, spec-sync)
└── docs/              # Guides for onboarding each AI tool
```

## How Agent Wrappers Use This

| Tool        | Wrapper location        | How it references `.ai/`                                             |
| ----------- | ----------------------- | -------------------------------------------------------------------- |
| Kiro        | `.kiro/`                | Steering files include `.ai/` content via `#[[file:...]]` references |
| Claude Code | `.claude/`, `CLAUDE.md` | `CLAUDE.md` and rules point to `.ai/` files                          |
| Cursor      | `.cursorrules`          | Rules file references `.ai/` paths                                   |
| Other       | varies                  | Point system prompt at `.ai/steering/` and `.ai/specs/`              |

## Adding a New Agent

1. Create the agent's config directory (e.g., `.aider/`, `.copilot/`)
2. Write minimal config files that reference `.ai/steering/` and `.ai/specs/`
3. Document the setup in `.ai/docs/<agent-name>.md`
