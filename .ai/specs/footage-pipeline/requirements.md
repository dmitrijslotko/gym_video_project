# Requirements: Footage Download & Playback Pipeline

## Overview

A CLI tool that downloads footage from a UniFi Protect NVR via Docker, uploads it to S3, and a React web portal that lists and plays back the stored footage.

## User Stories

### Story 1: Download footage by time range

**As a** gym owner
**I want** to run a single command specifying a date/time range
**So that** footage from all cameras is downloaded and uploaded to S3

#### Acceptance Criteria

- WHEN the user runs `python -m downloader --start "2026-04-27 16:00:00" --end "2026-04-27 22:00:00"` THE SYSTEM SHALL invoke the protect-archiver Docker container to download footage for all cameras
- WHEN the download completes THE SYSTEM SHALL upload all downloaded files to S3 under `footage/{camera_name}/{YYYY-MM-DD}/`
- WHEN a file exceeds 100MB THE SYSTEM SHALL use S3 multipart upload
- WHEN the upload completes THE SYSTEM SHALL log the number of files uploaded and total size

### Story 2: Browse footage in web portal

**As a** gym owner
**I want** to open a web page, pick a date and camera, and see available recordings
**So that** I can quickly find the footage I need

#### Acceptance Criteria

- WHEN the user opens the web portal THE SYSTEM SHALL display a date picker and camera selector
- WHEN the user selects a date and camera THE SYSTEM SHALL list all video files for that combination from S3
- WHEN no footage exists for the selection THE SYSTEM SHALL display "No recordings found"

### Story 3: Play footage in browser

**As a** gym owner
**I want** to click a video file and watch it in the browser
**So that** I don't need to download files locally

#### Acceptance Criteria

- WHEN the user clicks a video file THE SYSTEM SHALL generate a presigned S3 URL and play the video in an HTML5 video player
- WHEN the presigned URL expires THE SYSTEM SHALL generate a new one on retry

## Non-Functional Requirements

- THE SYSTEM SHALL store footage in S3 Standard storage class
- THE SYSTEM SHALL serve the React app via CloudFront
- THE SYSTEM SHALL deploy all AWS resources via Terraform

## Out of Scope

- User authentication and authorization
- Live camera streaming
- Automatic scheduled downloads (cron) — manual CLI for now
- Video transcoding or thumbnail generation
