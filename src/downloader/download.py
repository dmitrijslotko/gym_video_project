"""Docker-based download orchestration using protect-archiver."""

import logging
import subprocess
from datetime import datetime, timedelta
from pathlib import Path

from . import config

logger = logging.getLogger(__name__)

DEFAULT_CHUNK_MINUTES = 10
DATETIME_FMT = "%Y-%m-%d %H:%M:%S"


def _build_docker_cmd(local_dir: Path, start: str, end: str, cameras: str) -> list:
    """Build the Docker command for a single chunk.

    Args:
        local_dir: Host path to mount as /downloads.
        start: Chunk start datetime string.
        end: Chunk end datetime string.
        cameras: Camera filter.

    Returns:
        List of command arguments for subprocess.run.
    """
    return [
        "docker", "run",
        "--volume", f"{local_dir}:/downloads",
        config.DOCKER_IMAGE, "download",
        f"--address={config.NVR_ADDRESS}",
        f"--username={config.NVR_USERNAME}",
        f"--password={config.NVR_PASSWORD}",
        f"--cameras={cameras}",
        f"--download-request-timeout={config.DOWNLOAD_TIMEOUT}",
        f"--start={start}",
        f"--end={end}",
        "/downloads",
    ]


def generate_chunks(start: str, end: str, chunk_minutes: int = DEFAULT_CHUNK_MINUTES) -> list:
    """Split a time range into chunks of chunk_minutes.

    Args:
        start: Start datetime string, e.g. '2026-04-27 16:00:00'.
        end: End datetime string, e.g. '2026-04-27 22:00:00'.
        chunk_minutes: Size of each chunk in minutes.

    Returns:
        List of (chunk_start, chunk_end) string tuples.
    """
    start_dt = datetime.strptime(start, DATETIME_FMT)
    end_dt = datetime.strptime(end, DATETIME_FMT)
    delta = timedelta(minutes=chunk_minutes)

    chunks = []
    current = start_dt
    while current < end_dt:
        chunk_end = min(current + delta, end_dt)
        chunks.append((current.strftime(DATETIME_FMT), chunk_end.strftime(DATETIME_FMT)))
        current = chunk_end

    return chunks


def download_footage(
    start: str,
    end: str,
    cameras: str = "all",
    chunk_minutes: int = DEFAULT_CHUNK_MINUTES,
) -> Path:
    """Download footage in incremental chunks.

    Splits the time range into chunks of chunk_minutes and runs
    a separate Docker container for each chunk. This avoids timeouts
    on large time ranges.

    Args:
        start: Start datetime string, e.g. '2026-04-27 16:00:00'.
        end: End datetime string, e.g. '2026-04-27 22:00:00'.
        cameras: Camera filter — 'all' or comma-separated camera IDs.
        chunk_minutes: Size of each download chunk in minutes.

    Returns:
        Path to the local directory containing downloaded files.

    Raises:
        subprocess.CalledProcessError: If any Docker command fails.
    """
    local_dir = Path(config.LOCAL_DOWNLOAD_DIR)
    local_dir.mkdir(parents=True, exist_ok=True)

    chunks = generate_chunks(start, end, chunk_minutes)
    total = len(chunks)
    logger.info("Downloading %s to %s in %d chunks of %d min", start, end, total, chunk_minutes)

    for i, (chunk_start, chunk_end) in enumerate(chunks, 1):
        logger.info("Chunk %d/%d: %s → %s", i, total, chunk_start, chunk_end)
        cmd = _build_docker_cmd(local_dir, chunk_start, chunk_end, cameras)
        subprocess.run(cmd, check=True)

    logger.info("All %d chunks complete. Files in %s", total, local_dir)
    return local_dir
