# Tasks: Footage Download & Playback Pipeline

## Implementation Plan

Tasks are ordered by dependency. Complete them in sequence.

### Phase 1: Infrastructure

- [x] **Task 1**: Terraform S3 buckets (video storage + website hosting)
  - Files: `s3.tf`
  - Acceptance criteria: Req NFR-1

- [x] **Task 2**: Terraform Lambda function + API Gateway for list-footage API
  - Files: `lambda.tf`
  - Depends on: Task 1

- [x] **Task 3**: Terraform CloudFront distribution (SPA + API origins)
  - Files: `cloudfront.tf`
  - Depends on: Task 1, Task 2

- [x] **Task 4**: Terraform IAM roles and policies
  - Files: `iam.tf`
  - Depends on: Task 1, Task 2

### Phase 2: Download CLI

- [x] **Task 5**: Create CLI entry point with click (--start, --end, --cameras, --output-dir)
  - Test first: `src/downloader/test_cli.py`
  - Then implement: `src/downloader/cli.py`

- [x] **Task 6**: Docker orchestration — invoke protect-archiver container
  - Test first: `src/downloader/test_download.py`
  - Then implement: `src/downloader/download.py`
  - Depends on: Task 5

- [x] **Task 7**: S3 uploader with multipart support
  - Test first: `src/downloader/test_upload.py`
  - Then implement: `src/downloader/upload.py`
  - Depends on: Task 5

### Phase 3: Lambda API

- [x] **Task 8**: List footage Lambda (list objects + presigned URLs)
  - Test first: `src/lambda/test_list_footage.py`
  - Then implement: `src/lambda/list_footage.py`
  - Depends on: Task 1

- [x] **Task 9**: List cameras Lambda (distinct camera prefixes)
  - Test first: `src/lambda/test_list_footage.py`
  - Then implement: `src/lambda/list_footage.py`
  - Depends on: Task 8

### Phase 4: React Web Portal

- [x] **Task 10**: Project scaffolding (Vite + React)
  - Files: `src/web/`

- [x] **Task 11**: Date picker + camera selector components
  - Files: `src/web/src/components/`
  - Depends on: Task 10

- [x] **Task 12**: Footage list + video player components
  - Files: `src/web/src/components/`
  - Depends on: Task 11

- [x] **Task 13**: API integration (fetch footage list, play video)
  - Files: `src/web/src/api/`
  - Depends on: Task 8, Task 12

### Phase 5: Deployment

- [x] **Task 14**: Makefile targets for build + deploy (web to S3, Lambda zip)
  - Files: `Makefile`
  - Depends on: Task 3, Task 13

- [x] **Task 15**: Documentation and cleanup

## Changelog

- 2026-04-27: All 15 tasks implemented. Terraform infra, Python CLI + tests, Lambda API + tests, React SPA with components, Makefile deploy targets.
