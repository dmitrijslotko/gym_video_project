"""S3 upload logic with multipart support for large files."""

import logging
from pathlib import Path

import boto3
from boto3.s3.transfer import TransferConfig

from . import config

logger = logging.getLogger(__name__)

MULTIPART_THRESHOLD = 100 * 1024 * 1024  # 100 MB


def upload_to_s3(local_dir: "Path | str") -> int:
    """Upload all video files from local_dir to S3.

    Files are uploaded under the key structure:
    footage/{camera_name}/{YYYY-MM-DD}/{filename}.mp4

    Args:
        local_dir: Path to the directory containing downloaded footage.

    Returns:
        Number of files uploaded.

    Raises:
        ValueError: If FOOTAGE_S3_BUCKET is not configured.
    """
    if not config.S3_BUCKET:
        raise ValueError("FOOTAGE_S3_BUCKET environment variable is required")

    local_dir = Path(local_dir)
    s3 = boto3.client("s3")
    transfer_config = TransferConfig(multipart_threshold=MULTIPART_THRESHOLD)

    files = list(local_dir.rglob("*"))
    video_files = [f for f in files if f.is_file() and f.suffix in (".mp4", ".mkv", ".avi")]

    uploaded = 0
    for filepath in video_files:
        relative = filepath.relative_to(local_dir)
        s3_key = f"footage/{relative}"
        logger.info("Uploading %s → s3://%s/%s", filepath, config.S3_BUCKET, s3_key)
        s3.upload_file(str(filepath), config.S3_BUCKET, s3_key, Config=transfer_config)
        uploaded += 1

    logger.info("Uploaded %d files to s3://%s/footage/", uploaded, config.S3_BUCKET)
    return uploaded
