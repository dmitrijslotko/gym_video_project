# System Architecture

## Overview

```mermaid
graph LR
    CLI[Python CLI] -->|docker run| NVR[UniFi NVR 192.168.1.1]
    CLI -->|multipart upload| S3V[S3: Footage Bucket]
    Browser -->|HTTPS| CF[CloudFront]
    CF -->|SPA| S3W[S3: Website Bucket]
    CF -->|/api/*| Lambda[Lambda: list-footage]
    Lambda -->|list + presign| S3V
    Browser -->|presigned URL| S3V
```

## Key Components

- **Python CLI** (`src/downloader/`): Orchestrates Docker-based footage download from UniFi Protect NVR, then uploads to S3
- **Lambda API** (`src/lambda/`): Lists footage files and generates presigned URLs for playback
- **React SPA** (`src/web/`): Browser-based UI for selecting date/camera and playing video
- **CloudFront**: CDN serving the SPA and proxying API requests to Lambda
- **S3 Footage Bucket**: Stores all video files under `footage/{camera}/{date}/`
- **S3 Website Bucket**: Hosts the built React app

## Data Flow

1. User runs CLI with `--start` and `--end` → Docker pulls footage from NVR → files uploaded to S3
2. User opens web portal → React app loads from CloudFront/S3
3. App calls `/api/cameras` → Lambda lists S3 prefixes → returns camera names
4. User picks date + camera → App calls `/api/footage` → Lambda lists objects + presigns → returns file list with URLs
5. User clicks file → browser plays video via presigned S3 URL

## Architecture Decision Records

See `docs/adr/` for documented architecture decisions.
