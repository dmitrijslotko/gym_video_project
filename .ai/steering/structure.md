# Project Structure

## Directory Layout

```
├── src/
│   ├── downloader/              # Python CLI for downloading + uploading footage
│   │   ├── __init__.py
│   │   ├── cli.py               # CLI entry point (click)
│   │   ├── download.py          # Docker-based download orchestration
│   │   ├── upload.py            # S3 multipart upload logic
│   │   └── config.py            # Configuration (env vars, defaults)
│   └── web/                     # React SPA for browsing footage
│       ├── src/
│       ├── public/
│       ├── package.json
│       └── vite.config.js
├── configs/                     # Terraform per-environment configs
│   ├── stg/
│   └── prd/
├── *.tf                         # Terraform root module files
├── defaults.auto.tfvars         # Default Terraform variable values
├── Makefile                     # Task runner
├── .ai/                         # Agent-agnostic project knowledge
├── .kiro/                       # Kiro IDE wrapper
├── .claude/                     # Claude Code wrapper
└── docs/                        # Architecture docs and ADRs
```

## Naming Conventions

- Python files/modules: `snake_case.py`
- Python classes: `PascalCase`
- Python tests: `test_<name>.py` next to source file
- Terraform files: `<purpose>.tf`
- Terraform variables: `snake_case`
- React components: `PascalCase.jsx`
- S3 keys: `footage/{camera_name}/{YYYY-MM-DD}/{filename}.mp4`
- Specs: `.ai/specs/<feature-name>/` using kebab-case

## Module Boundaries

- `src/downloader/` — standalone Python package, no dependency on web
- `src/web/` — standalone React app, communicates with AWS only (S3/Lambda)
- Terraform manages all AWS resources, no manual console changes
