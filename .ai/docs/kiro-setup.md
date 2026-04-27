# Kiro IDE Setup

Kiro reads `.kiro/` natively. The `.kiro/` directory in this project is a thin wrapper that references `.ai/` for all actual content.

## What `.kiro/` Contains

- **`steering/`** — Steering files with `#[[file:...]]` references to `.ai/steering/` content
- **`agents/`** — Kiro agent definitions that reference `.ai/agents/` personas
- **`hooks/`** — Kiro-format `.kiro.hook` JSON files implementing the hooks defined in `.ai/hooks/`
- **`specs/`** — Symlink or redirect to `.ai/specs/` (Kiro reads specs from here)
- **`settings/mcp.json`** — MCP server configuration

## How Steering Works

Each `.kiro/steering/*.md` file has Kiro-specific YAML frontmatter (`inclusion: always`, `inclusion: fileMatch`, etc.) and uses `#[[file:...]]` to include the actual content from `.ai/steering/`.

This means you edit content in `.ai/steering/` and both Kiro and other agents pick it up.

## No Extra Setup Needed

Kiro works out of the box once the `.kiro/` wrapper is in place.
