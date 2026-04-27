"""Tests for the CLI entry point (Task 5)."""

from pathlib import Path
from unittest.mock import patch

from click.testing import CliRunner

from src.downloader.cli import main


def test_start_and_end_are_required():
    """Verify that --start and --end are mandatory options."""
    runner = CliRunner()

    result = runner.invoke(main, [])
    assert result.exit_code != 0
    assert "Missing option" in result.output or "required" in result.output.lower()

    result = runner.invoke(main, ["--start", "2026-04-27 16:00:00"])
    assert result.exit_code != 0

    result = runner.invoke(main, ["--end", "2026-04-27 22:00:00"])
    assert result.exit_code != 0


@patch("src.downloader.cli.download_footage")
def test_skip_upload_flag(mock_download):
    """Verify --skip-upload prevents upload_to_s3 from being called."""
    mock_download.return_value = Path("/tmp/footage")
    runner = CliRunner()

    with patch("src.downloader.cli.upload_to_s3") as mock_upload:
        result = runner.invoke(main, [
            "--start", "2026-04-27 16:00:00",
            "--end", "2026-04-27 22:00:00",
            "--skip-upload",
        ])

    assert result.exit_code == 0
    mock_download.assert_called_once()
    mock_upload.assert_not_called()


@patch("src.downloader.cli.upload_to_s3", return_value=3)
@patch("src.downloader.cli.download_footage")
def test_happy_path_downloads_and_uploads(mock_download, mock_upload):
    """Verify the default flow calls download_footage then upload_to_s3."""
    mock_download.return_value = Path("/tmp/footage")
    runner = CliRunner()

    result = runner.invoke(main, [
        "--start", "2026-04-27 16:00:00",
        "--end", "2026-04-27 22:00:00",
    ])

    assert result.exit_code == 0
    mock_download.assert_called_once_with(
        start="2026-04-27 16:00:00",
        end="2026-04-27 22:00:00",
        cameras="all",
        chunk_minutes=10,
    )
    mock_upload.assert_called_once_with(local_dir=Path("/tmp/footage"))
    assert "Done" in result.output
