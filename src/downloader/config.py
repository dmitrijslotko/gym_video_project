"""Configuration for the footage downloader."""

import os

NVR_ADDRESS = os.getenv("NVR_ADDRESS", "192.168.1.1")
NVR_USERNAME = os.getenv("NVR_USERNAME", "videoadmin")
NVR_PASSWORD = os.getenv("NVR_PASSWORD")
S3_BUCKET = os.getenv("FOOTAGE_S3_BUCKET")
LOCAL_DOWNLOAD_DIR = os.getenv("LOCAL_DOWNLOAD_DIR", os.path.expanduser("~/Downloads/unifi-footage"))
DOCKER_IMAGE = "unifitoolbox/protect-archiver"
DOWNLOAD_TIMEOUT = int(os.getenv("DOWNLOAD_TIMEOUT", "999999999"))
