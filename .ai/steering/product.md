# Product Context

## Purpose

A system to download security camera footage from a UniFi Protect NVR using unifitoolbox/protect-archiver, store it in AWS S3, and provide a simple React web portal for browsing and playing back the recordings.

## Target Users

- Gym owner/operator who needs to review security footage
- Single-user system, no multi-tenancy needed

## Business Goals

- Reliable scheduled and on-demand video downloads from UniFi Protect
- Centralized cloud storage of footage in S3
- Simple web UI to browse footage by date/camera and play videos in-browser

## Key Workflows

1. **Download footage**: Run a CLI command or script specifying a time range → Docker container pulls footage from NVR → files land locally then get uploaded to S3
2. **Browse footage**: Open the web portal → select date and camera → see list of video files → click to play
3. **Playback**: Stream video directly from S3 via presigned URLs or CloudFront

## Non-Goals

- Live streaming from cameras
- User authentication (can be added later)
- Video editing or annotation
- Multi-site support

## Dependencies (uses)

- unifitoolbox/protect-archiver Docker image for NVR downloads
- AWS S3 for video storage and static site hosting
- AWS CloudFront for serving the React app and video files
