# Design: Footage Download & Playback Pipeline

## Architecture Overview

Two independent components: a Python CLI that orchestrates Docker-based downloads and S3 uploads, and a React SPA that lists and plays S3-stored footage via a Lambda API.

```mermaid
graph LR
    CLI[Python CLI] -->|docker run| NVR[UniFi NVR]
    CLI -->|multipart upload| S3V[S3 Video Bucket]
    React[React SPA] -->|hosted on| S3W[S3 Website Bucket]
    React -->|API call| Lambda[Lambda: list-footage]
    Lambda -->|list + presign| S3V
    CF[CloudFront] --> S3W
    CF --> Lambda
```

## Component Design

### Component 1: Downloader CLI

**Responsibility**: Accept time range args, run protect-archiver Docker container, upload results to S3
**Location**: `src/downloader/`

### Component 2: S3 Uploader

**Responsibility**: Walk local download directory, upload files to S3 with proper key structure
**Location**: `src/downloader/upload.py`

### Component 3: List Footage Lambda

**Responsibility**: List S3 objects by prefix (camera + date), return presigned URLs
**Location**: `src/lambda/list_footage.py`

### Component 4: React Web Portal

**Responsibility**: Date/camera picker, file listing, video playback
**Location**: `src/web/`

## Data Flow

```mermaid
sequenceDiagram
    participant User
    participant CLI
    participant Docker
    participant NVR
    participant S3

    User->>CLI: --start, --end
    CLI->>Docker: docker run protect-archiver
    Docker->>NVR: download footage
    Docker-->>CLI: files in /downloads
    CLI->>S3: multipart upload per file
    S3-->>CLI: upload complete
```

```mermaid
sequenceDiagram
    participant Browser
    participant CloudFront
    participant Lambda
    participant S3

    Browser->>CloudFront: GET /api/footage?date=...&camera=...
    CloudFront->>Lambda: proxy request
    Lambda->>S3: list_objects_v2(prefix)
    S3-->>Lambda: object keys
    Lambda->>S3: generate_presigned_url per key
    Lambda-->>Browser: [{name, url, size, lastModified}]
    Browser->>CloudFront: GET presigned video URL
    CloudFront->>S3: fetch video
    S3-->>Browser: video stream
```

## S3 Key Structure

```
footage/{camera_name}/{YYYY-MM-DD}/{original_filename}.mp4
```

## API Endpoints

| Method | Path           | Description                                      |
| ------ | -------------- | ------------------------------------------------ |
| GET    | /api/footage   | List footage files by date + camera, return URLs  |
| GET    | /api/cameras   | List known camera names from S3 prefixes          |

## Terraform Resources

| Resource                  | Purpose                              |
| ------------------------- | ------------------------------------ |
| aws_s3_bucket (video)     | Store footage files                  |
| aws_s3_bucket (website)   | Host React SPA                       |
| aws_cloudfront_distribution | CDN for SPA + API                  |
| aws_lambda_function       | List footage API                     |
| aws_apigatewayv2_api      | HTTP API for Lambda                  |
| aws_iam_role              | Lambda execution role with S3 access |

## Implementation Considerations

- Docker must be available on the machine running the CLI
- Local download directory is cleaned up after successful S3 upload
- Lambda uses boto3 to list and presign — no database needed
- Presigned URLs expire after 1 hour by default
