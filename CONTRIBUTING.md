# Contributing

## Onboarding

1. Clone the repo and install dependencies (`make install`)
2. Read the steering files in `.ai/steering/` — they describe the product, tech stack, project structure, and code conventions
3. Read `docs/architecture.md` for the system overview
4. Browse existing specs in `.ai/specs/` to understand what's been built and what's in progress

## Applied to an Existing Project?

If this template was just added to a project that already has code, run a retrospective first to document the current state:

- Ask your AI agent to analyze the codebase and generate a retroactive spec
- This produces a spec in `.ai/specs/<project-name>/` with requirements, design, and tasks — all marked complete
- It also creates `docs/architecture.md` and domain-specific docs

Without this step, the specs directory will be empty and future work won't have a baseline.

## How We Work

This project uses spec-driven development. Every feature goes through three phases:

### 1. Design first

Before writing code, create a spec. A spec has three files:

- `requirements.md` — what to build (acceptance criteria in EARS notation)
- `design.md` — how to build it (architecture, interfaces, data flow)
- `tasks.md` — build order (phased checklist with dependencies)

See `.ai/specs/example-login/` for a filled-in example.

### 2. Implement from the spec

Work through `tasks.md` in order. Mark tasks `[x]` as you complete them. Run tests after each task.

### 3. Review against the spec

Check that every acceptance criterion is met, the architecture matches the design, and tests cover the requirements.

## After Vibe Coding

If you coded without following a spec (it happens), reconcile specs with reality — detect drift and update specs to match the implementation.

## Code Standards

All conventions are in `.ai/steering/code-conventions.md`. Python, PEP 8, type hints, pytest. Read it before your first PR.

## Infrastructure Changes

Terraform files live in the project root (`*.tf`), with per-environment overrides in `configs/`.

- Run `make tf-fmt` before committing Terraform changes
- Run `make tf-validate` to check syntax
- Run `make tf-plan TF_VAR_FILE=configs/stg/config.tfvars` to preview changes
- Infra commits use the `infra` type: `infra(terraform): add RDS cluster`
- Infra changes that affect application behavior should have a corresponding spec
