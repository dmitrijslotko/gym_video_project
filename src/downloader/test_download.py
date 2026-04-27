"""Tests for Docker download orchestration with chunked downloads."""

import subprocess
from pathlib import Path
from unittest.mock import patch, call

from src.downloader.download import download_footage, generate_chunks


# ── generate_chunks tests ────────────────────────────────────────────


def test_chunks_10min_over_30min_range():
    """Verify a 30-min range produces 3 chunks of 10 min each."""
    chunks = generate_chunks("2026-04-27 16:00:00", "2026-04-27 16:30:00", 10)
    assert chunks == [
        ("2026-04-27 16:00:00", "2026-04-27 16:10:00"),
        ("2026-04-27 16:10:00", "2026-04-27 16:20:00"),
        ("2026-04-27 16:20:00", "2026-04-27 16:30:00"),
    ]


def test_chunks_partial_last_chunk():
    """Verify the last chunk is shorter when range isn't evenly divisible."""
    chunks = generate_chunks("2026-04-27 16:00:00", "2026-04-27 16:25:00", 10)
    assert len(chunks) == 3
    assert chunks[-1] == ("2026-04-27 16:20:00", "2026-04-27 16:25:00")


def test_chunks_single_chunk_when_range_smaller():
    """Verify a range smaller than chunk_minutes produces one chunk."""
    chunks = generate_chunks("2026-04-27 16:00:00", "2026-04-27 16:05:00", 10)
    assert chunks == [("2026-04-27 16:00:00", "2026-04-27 16:05:00")]


def test_chunks_6_hour_range():
    """Verify a 6-hour range produces 36 chunks of 10 min."""
    chunks = generate_chunks("2026-04-27 16:00:00", "2026-04-27 22:00:00", 10)
    assert len(chunks) == 36
    assert chunks[0][0] == "2026-04-27 16:00:00"
    assert chunks[-1][1] == "2026-04-27 22:00:00"


def test_chunks_custom_chunk_size():
    """Verify custom chunk_minutes works."""
    chunks = generate_chunks("2026-04-27 16:00:00", "2026-04-27 17:00:00", 20)
    assert len(chunks) == 3


# ── download_footage tests ───────────────────────────────────────────


@patch("src.downloader.download.subprocess.run")
@patch("src.downloader.download.config")
def test_runs_docker_for_each_chunk(mock_config, mock_run, tmp_path):
    """Verify Docker is invoked once per chunk."""
    mock_config.LOCAL_DOWNLOAD_DIR = str(tmp_path)
    mock_config.DOCKER_IMAGE = "unifitoolbox/protect-archiver"
    mock_config.NVR_ADDRESS = "192.168.1.1"
    mock_config.NVR_USERNAME = "admin"
    mock_config.NVR_PASSWORD = "secret"
    mock_config.DOWNLOAD_TIMEOUT = 999999999

    download_footage(
        start="2026-04-27 16:00:00",
        end="2026-04-27 16:30:00",
        chunk_minutes=10,
    )

    assert mock_run.call_count == 3

    # Verify each call has the correct chunk times
    calls = mock_run.call_args_list
    assert "--start=2026-04-27 16:00:00" in calls[0][0][0]
    assert "--end=2026-04-27 16:10:00" in calls[0][0][0]
    assert "--start=2026-04-27 16:10:00" in calls[1][0][0]
    assert "--end=2026-04-27 16:20:00" in calls[1][0][0]
    assert "--start=2026-04-27 16:20:00" in calls[2][0][0]
    assert "--end=2026-04-27 16:30:00" in calls[2][0][0]


@patch("src.downloader.download.subprocess.run")
@patch("src.downloader.download.config")
def test_creates_local_directory(mock_config, mock_run, tmp_path):
    """Verify the local download directory is created if it doesn't exist."""
    target = tmp_path / "new_dir"
    mock_config.LOCAL_DOWNLOAD_DIR = str(target)
    mock_config.DOCKER_IMAGE = "img"
    mock_config.NVR_ADDRESS = "1.2.3.4"
    mock_config.NVR_USERNAME = "u"
    mock_config.NVR_PASSWORD = "p"
    mock_config.DOWNLOAD_TIMEOUT = 60

    result = download_footage(start="2026-01-01 00:00:00", end="2026-01-01 00:10:00")

    assert target.exists()
    assert result == target


@patch("src.downloader.download.subprocess.run")
@patch("src.downloader.download.config")
def test_error_stops_on_failed_chunk(mock_config, mock_run, tmp_path):
    """Verify CalledProcessError from Docker stops execution."""
    mock_config.LOCAL_DOWNLOAD_DIR = str(tmp_path)
    mock_config.DOCKER_IMAGE = "img"
    mock_config.NVR_ADDRESS = "1.2.3.4"
    mock_config.NVR_USERNAME = "u"
    mock_config.NVR_PASSWORD = "p"
    mock_config.DOWNLOAD_TIMEOUT = 60

    # Fail on the second chunk
    mock_run.side_effect = [None, subprocess.CalledProcessError(1, "docker")]

    try:
        download_footage(start="2026-01-01 00:00:00", end="2026-01-01 00:30:00", chunk_minutes=10)
        assert False, "Expected CalledProcessError"
    except subprocess.CalledProcessError:
        pass

    # Only 2 calls — stopped after the failure
    assert mock_run.call_count == 2
