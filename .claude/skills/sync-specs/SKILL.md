---
name: sync-specs
description: Reconcile specs with implementation after vibe coding — detect drift and update
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - LS
  - Bash(git diff)
  - Bash(git log)
---

# Sync Specs

Detect spec drift and update `.ai/specs/` to match reality.

1. Run `git diff --name-only` to find modified files
2. Map changes to specs in `.ai/specs/`
3. Analyze drift per spec (requirements, design, tasks)
4. Present drift report, then update with confirmation

Invoke with: `/sync-specs` or `/sync-specs <feature-name>`
