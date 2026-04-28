# Gym Footage Viewer

A self-hosted system for downloading security camera footage from a UniFi Protect NVR, storing it in AWS S3, and viewing it through a simple web portal.

Built entirely with AI-assisted spec-driven development using [Kiro IDE](https://kiro.dev).

## Live Demo

Portal: `https://d3ejfobptr2red.cloudfront.net`

## How It Works

```
┌─────────────┐     ┌──────────────────┐     ┌─────────┐     ┌──────────────┐
│  UniFi NVR  │────▶│  Python CLI      │────▶│  AWS S3 │◀────│  Lambda API  │
│  (LAN)      │     │  (Docker-based)  │     │         │     │              │
└─────────────┘     └──────────────────┘     └─────────┘     └──────┬───────┘
                                                                     │
                                              ┌──────────────┐       │
                                              │  React SPA   │◀──────┘
                                              │  (CloudFront)│
                                              └──────────────┘
```

1. **Download**: Python CLI runs `unifitoolbox/protect-archiver` Docker container to pull footage from the NVR in 1-hour chunks
2. **Upload**: Files are uploaded to S3 with multipart support for large files
3. **Browse**: React SPA served via CloudFront lets you pick a date and see available recordings
4. **Play**: Videos stream directly from S3 via presigned URLs

## Quick Start

### Prerequisites

- Docker (for downloading footage from NVR)
- Python 3.9+
- Node.js 18+ (for building the web portal)
- AWS CLI configured with credentials
- Terraform 1.0+

### 1. Deploy Infrastructure

```bash
terraform init
terraform apply
```

This creates: S3 buckets, Lambda function, API Gateway, CloudFront distribution.

### 2. Download Footage

```bash
export NVR_PASSWORD="your-nvr-password"
export FOOTAGE_S3_BUCKET="gym-video-footage-stg"

python3 -m src.downloader.cli --start="2026-04-27 16:00:00" --end="2026-04-27 22:00:00"
```

### 3. Deploy Web Portal

```bash
cd src/web && npm install && npm run build && cd ../..
aws s3 sync src/web/dist/ s3://gym-video-web-stg --delete
```

## Configuration

All configuration is via environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `NVR_ADDRESS` | `192.168.1.1` | UniFi Protect NVR IP address |
| `NVR_USERNAME` | `videoadmin` | NVR login username |
| `NVR_PASSWORD` | (required) | NVR login password |
| `FOOTAGE_S3_BUCKET` | (required) | S3 bucket name for footage storage |
| `LOCAL_DOWNLOAD_DIR` | `~/Downloads/unifi-footage` | Local directory for temporary downloads |
| `DOWNLOAD_TIMEOUT` | `999999999` | Docker download request timeout |

## CLI Options

```bash
python3 -m src.downloader.cli \
  --start="2026-04-27 16:00:00" \
  --end="2026-04-27 22:00:00" \
  --cameras=all \
  --chunk-minutes=60 \
  --skip-upload  # optional: download only, don't upload to S3
```

## Project Structure

```
├── src/
│   ├── downloader/          # Python CLI (download + S3 upload)
│   ├── lambda/              # AWS Lambda API (list footage, presigned URLs)
│   └── web/                 # React SPA (date picker, video player)
├── *.tf                     # Terraform infrastructure
├── configs/                 # Per-environment Terraform configs
├── .ai/                     # Spec-driven development knowledge base
│   ├── specs/               # Feature specifications
│   ├── steering/            # Project context and conventions
│   └── agents/              # AI agent personas
├── .kiro/                   # Kiro IDE configuration
├── .claude/                 # Claude Code configuration
└── .cursorrules             # Cursor configuration
```

## Spec-Driven Development

This project uses spec-driven development. All features are specified before implementation:

- `.ai/specs/footage-pipeline/requirements.md` — what to build
- `.ai/specs/footage-pipeline/design.md` — how to build it
- `.ai/specs/footage-pipeline/tasks.md` — implementation checklist

The `.ai/` directory is the agent-agnostic source of truth. Wrappers for Kiro, Claude Code, and Cursor reference it.

## Tech Stack

- Python 3.12 + Click (CLI)
- React 19 + Vite (Web portal)
- AWS: S3, Lambda, API Gateway, CloudFront
- Terraform (Infrastructure as Code)
- Docker: `unifitoolbox/protect-archiver`

## License

MIT
