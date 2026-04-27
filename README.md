# Spec-Driven Development Template

A project template for **spec-driven development** — agent-agnostic, designed to work with any AI coding assistant (Kiro, Claude Code, Cursor, Copilot, Aider, etc.).

## Architecture

```
.ai/                  ← Source of truth (agent-agnostic)
├── steering/         ← Product, tech, structure, conventions
├── specs/            ← Feature specifications
├── agents/           ← Agent personas (architect, implementer, reviewer)
├── hooks/            ← Automation definitions
└── docs/             ← Per-agent setup guides

.kiro/                ← Thin wrapper for Kiro IDE
.claude/              ← Thin wrapper for Claude Code CLI
.cursorrules          ← Thin wrapper for Cursor
CLAUDE.md             ← Thin wrapper for Claude Code CLI
```

All actual project knowledge lives in `.ai/`. Agent-specific directories (`.kiro/`, `.claude/`, `.cursorrules`) are thin wrappers that reference `.ai/` content.

## Quick Start

1. Copy this template into your project root
2. Fill in the TODO sections in `.ai/steering/` (product.md, tech.md, structure.md)
3. Your preferred agent is ready — Kiro, Claude Code, and Cursor wrappers are included
4. Start building features with specs

## Workflow

### 1. Design

Create a spec before writing code. A spec has three files in `.ai/specs/<feature>/`:

- `requirements.md` — what to build (EARS-notation acceptance criteria)
- `design.md` — how to build it (architecture, interfaces, data flow)
- `tasks.md` — build order (phased checklist with dependencies)

### 2. Implement

Work through `tasks.md` in order. Follow the TDD cycle: test first, implement, refactor.

### 3. Review

Check that every acceptance criterion is met, architecture matches design, tests cover requirements.

### 4. Sync Specs

If you coded without following a spec, reconcile specs with reality.

## Adding Support for a New Agent

1. Read `.ai/docs/` for examples of how existing wrappers work
2. Create the agent's config file/directory (e.g., `.aider/`, `.copilot/`)
3. Point it at `.ai/steering/` and `.ai/specs/`
4. Document the setup in `.ai/docs/<agent-name>-setup.md`

## Folder Structure

```
├── .ai/                         # Agent-agnostic project knowledge (source of truth)
│   ├── steering/                # Product, tech, structure, conventions
│   ├── specs/                   # Feature specs (requirements → design → tasks)
│   │   └── _templates/          # Blank spec templates
│   ├── agents/                  # Agent personas
│   ├── hooks/                   # Automation definitions
│   └── docs/                    # Per-agent setup guides
├── .kiro/                       # Kiro wrapper → references .ai/
├── .claude/                     # Claude Code wrapper → references .ai/
├── .cursorrules                 # Cursor wrapper → references .ai/
├── CLAUDE.md                    # Claude Code entry point → references .ai/
├── CONTRIBUTING.md              # Onboarding and workflow guide
├── CHANGELOG.md                 # Release notes
├── Makefile                     # Task runner
├── *.tf                         # Terraform root module files
├── configs/                     # Terraform per-environment configs
├── docs/                        # Architecture docs and ADRs
└── src/                         # Application code
```

## Contributing

See `CONTRIBUTING.md` for onboarding, workflow, and code standards.
