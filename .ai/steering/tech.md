# Technology Stack

## Language & Runtime

- Python 3.12 for backend scripts (download orchestration, S3 upload)
- Node.js / React for the web portal (static SPA)

## Framework

- Click or argparse for the Python CLI
- React (Vite) for the frontend SPA

## Database

- None — S3 object listing serves as the file index
- Video metadata derived from S3 key naming convention: `footage/{camera_name}/{YYYY-MM-DD}/{filename}.mp4`

## Infrastructure

- AWS S3: video storage bucket + static website hosting bucket
- AWS CloudFront: CDN for the React app and presigned video URLs
- AWS IAM: roles for deployment and S3 access
- Terraform >= 1.0 for all infrastructure provisioning
- Per-environment configs in `configs/<env>/` (stg, prd)
- Docker: unifitoolbox/protect-archiver for NVR downloads

## Key Libraries

- boto3 — S3 upload and presigned URL generation
- click — CLI argument parsing
- React + Vite — frontend build
- @aws-sdk/client-s3 — frontend S3 listing (via API Gateway or Lambda)

## Constraints

- UniFi Protect NVR is on local network (192.168.1.1) — downloads must run from a machine with LAN access
- Video files can be large — upload to S3 must use multipart upload for files > 100MB
- The React app is a static SPA deployed to S3/CloudFront — no server-side rendering
