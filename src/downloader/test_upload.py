"""Tests for S3 uploader (Task 7)."""

from pathlib import Path
from unittest.mock import patch, MagicMock, call

import pytest

from src.downloader.upload import upload_to_s3, MULTIPART_THRESHOLD


def test_multipart_threshold_is_100mb():
    """Verify the multipart threshold constant is 100 MB."""
    assert MULTIPART_THRESHOLD == 100 * 1024 * 1024


@patch("src.downloader.upload.config")
def test_raises_when_s3_bucket_not_set(mock_config):
    """Verify ValueError is raised when FOOTAGE_S3_BUCKET is not configured."""
    mock_config.S3_BUCKET = None

    with pytest.raises(ValueError, match="FOOTAGE_S3_BUCKET"):
        upload_to_s3("/tmp/footage")


@patch("src.downloader.upload.boto3")
@patch("src.downloader.upload.config")
def test_uploads_only_video_files(mock_config, mock_boto3, tmp_path):
    """Verify only .mp4, .mkv, and .avi files are uploaded."""
    mock_config.S3_BUCKET = "test-bucket"
    mock_s3 = MagicMock()
    mock_boto3.client.return_value = mock_s3

    # Create video and non-video files
    cam_dir = tmp_path / "cam1" / "2026-04-27"
    cam_dir.mkdir(parents=True)
    (cam_dir / "clip.mp4").write_text("video")
    (cam_dir / "clip.mkv").write_text("video")
    (cam_dir / "clip.avi").write_text("video")
    (cam_dir / "notes.txt").write_text("not a video")
    (cam_dir / "thumb.jpg").write_text("not a video")

    count = upload_to_s3(tmp_path)

    assert count == 3
    uploaded_keys = [c.args[2] for c in mock_s3.upload_file.call_args_list]
    assert all(
        k.endswith((".mp4", ".mkv", ".avi")) for k in uploaded_keys
    )


@patch("src.downloader.upload.boto3")
@patch("src.downloader.upload.config")
def test_s3_key_structure(mock_config, mock_boto3, tmp_path):
    """Verify uploaded files use the key structure footage/{relative_path}."""
    mock_config.S3_BUCKET = "test-bucket"
    mock_s3 = MagicMock()
    mock_boto3.client.return_value = mock_s3

    cam_dir = tmp_path / "front-door" / "2026-04-27"
    cam_dir.mkdir(parents=True)
    (cam_dir / "clip.mp4").write_text("video")

    upload_to_s3(tmp_path)

    key = mock_s3.upload_file.call_args[0][2]
    assert key == "footage/front-door/2026-04-27/clip.mp4"


@patch("src.downloader.upload.boto3")
@patch("src.downloader.upload.config")
def test_multipart_config_passed_to_upload(mock_config, mock_boto3, tmp_path):
    """Verify the TransferConfig with correct threshold is passed to upload_file."""
    mock_config.S3_BUCKET = "test-bucket"
    mock_s3 = MagicMock()
    mock_boto3.client.return_value = mock_s3

    cam_dir = tmp_path / "cam1"
    cam_dir.mkdir()
    (cam_dir / "clip.mp4").write_text("video")

    upload_to_s3(tmp_path)

    kwargs = mock_s3.upload_file.call_args[1]
    transfer_cfg = kwargs["Config"]
    assert transfer_cfg.multipart_threshold == MULTIPART_THRESHOLD
