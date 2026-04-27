"""Tests for list_footage and list_cameras Lambda handlers (Tasks 8 & 9)."""

import importlib
import json
import os
from datetime import datetime, timezone
from unittest.mock import patch, MagicMock

import pytest


@pytest.fixture(autouse=True)
def _set_env(monkeypatch):
    """Set required environment variables before importing the module."""
    monkeypatch.setenv("FOOTAGE_S3_BUCKET", "test-bucket")
    monkeypatch.setenv("PRESIGN_EXPIRY_SECONDS", "3600")


def _import_module():
    """Import (or re-import) the list_footage module with mocked boto3.

    Uses importlib because 'lambda' is a Python reserved keyword and
    cannot appear in a normal import statement.
    """
    mod = importlib.import_module("src.lambda.list_footage")
    importlib.reload(mod)
    return mod


# ── Task 8: _list_footage tests ──────────────────────────────────────


@patch("boto3.client")
def test_list_footage_returns_files_with_presigned_urls(mock_client):
    """Verify _list_footage returns file metadata and presigned URLs."""
    mock_s3 = MagicMock()
    mock_client.return_value = mock_s3
    mod = _import_module()

    mock_s3.list_objects_v2.return_value = {
        "Contents": [
            {
                "Key": "footage/cam1/2026-04-27/clip.mp4",
                "Size": 1024,
                "LastModified": datetime(2026, 4, 27, 18, 0, 0, tzinfo=timezone.utc),
            }
        ]
    }
    mock_s3.generate_presigned_url.return_value = "https://s3.example.com/signed"

    result = mod._list_footage("cam1", "2026-04-27")
    body = json.loads(result["body"])

    assert result["statusCode"] == 200
    assert len(body["files"]) == 1
    assert body["files"][0]["name"] == "clip.mp4"
    assert body["files"][0]["url"] == "https://s3.example.com/signed"
    assert body["files"][0]["size"] == 1024

    mock_s3.generate_presigned_url.assert_called_once()


@patch("boto3.client")
def test_list_footage_400_when_camera_missing(mock_client):
    """Verify 400 response when camera param is empty."""
    mock_s3 = MagicMock()
    mock_client.return_value = mock_s3
    mod = _import_module()

    result = mod._list_footage("", "2026-04-27")
    body = json.loads(result["body"])

    assert result["statusCode"] == 400
    assert "error" in body


@patch("boto3.client")
def test_list_footage_400_when_date_missing(mock_client):
    """Verify 400 response when date param is empty."""
    mock_s3 = MagicMock()
    mock_client.return_value = mock_s3
    mod = _import_module()

    result = mod._list_footage("cam1", "")
    body = json.loads(result["body"])

    assert result["statusCode"] == 400
    assert "error" in body


@patch("boto3.client")
def test_list_footage_empty_results(mock_client):
    """Verify empty file list when no S3 objects match the prefix."""
    mock_s3 = MagicMock()
    mock_client.return_value = mock_s3
    mod = _import_module()

    mock_s3.list_objects_v2.return_value = {}

    result = mod._list_footage("cam1", "2026-04-27")
    body = json.loads(result["body"])

    assert result["statusCode"] == 200
    assert body["files"] == []


# ── Task 9: _list_cameras tests ──────────────────────────────────────


@patch("boto3.client")
def test_list_cameras_extracts_prefixes(mock_client):
    """Verify camera names are extracted from S3 CommonPrefixes."""
    mock_s3 = MagicMock()
    mock_client.return_value = mock_s3
    mod = _import_module()

    mock_s3.list_objects_v2.return_value = {
        "CommonPrefixes": [
            {"Prefix": "footage/front-door/"},
            {"Prefix": "footage/parking-lot/"},
            {"Prefix": "footage/gym-floor/"},
        ]
    }

    result = mod._list_cameras()
    body = json.loads(result["body"])

    assert result["statusCode"] == 200
    assert body["cameras"] == ["front-door", "parking-lot", "gym-floor"]


@patch("boto3.client")
def test_list_cameras_empty(mock_client):
    """Verify empty camera list when no CommonPrefixes exist."""
    mock_s3 = MagicMock()
    mock_client.return_value = mock_s3
    mod = _import_module()

    mock_s3.list_objects_v2.return_value = {}

    result = mod._list_cameras()
    body = json.loads(result["body"])

    assert result["statusCode"] == 200
    assert body["cameras"] == []
