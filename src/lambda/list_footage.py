"""Lambda handler for listing footage and generating presigned URLs.

S3 key structure (from protect-archiver):
  footage/{YYYY}/{MM}/{DD}/{camera_name}/{filename}.mp4
"""

import json
import os
from collections import defaultdict

import boto3
from botocore.config import Config as BotoConfig

S3_BUCKET = os.environ["FOOTAGE_S3_BUCKET"]
PRESIGN_EXPIRY = int(os.environ.get("PRESIGN_EXPIRY_SECONDS", "3600"))
AWS_REGION = os.environ.get("AWS_REGION", "eu-north-1")

s3 = boto3.client(
    "s3",
    region_name=AWS_REGION,
    config=BotoConfig(s3={"addressing_style": "virtual"}, signature_version="s3v4"),
)


def handler(event, context):
    """Handle API Gateway requests for footage listing."""
    path = event.get("rawPath", "")
    params = event.get("queryStringParameters") or {}

    if path == "/api/cameras":
        return _list_cameras()
    elif path == "/api/dates":
        return _list_dates(params.get("camera", ""))
    elif path == "/api/footage":
        return _list_footage(params.get("camera", ""), params.get("date", ""))
    else:
        return _response(404, {"error": "Not found"})


def _list_cameras():
    """List distinct camera names by scanning all footage prefixes."""
    cameras = set()
    paginator = s3.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket=S3_BUCKET, Prefix="footage/"):
        for obj in page.get("Contents", []):
            parts = obj["Key"].split("/")
            # footage/YYYY/MM/DD/camera_name/file.mp4
            if len(parts) >= 6:
                cameras.add(parts[4])
    return _response(200, {"cameras": sorted(cameras)})


def _list_dates(camera: str):
    """List available dates for a camera."""
    if not camera:
        return _response(400, {"error": "camera query param required"})

    dates = set()
    paginator = s3.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket=S3_BUCKET, Prefix="footage/"):
        for obj in page.get("Contents", []):
            parts = obj["Key"].split("/")
            if len(parts) >= 6 and parts[4] == camera:
                date_str = f"{parts[1]}-{parts[2]}-{parts[3]}"
                dates.add(date_str)
    return _response(200, {"dates": sorted(dates, reverse=True)})


def _list_footage(camera: str, date: str):
    """List footage files for a specific camera and date, with presigned URLs.

    Args:
        camera: Camera name, e.g. 'G6 Instant (1d74)'.
        date: Date string YYYY-MM-DD, e.g. '2026-04-27'.
    """
    if not camera or not date:
        return _response(400, {"error": "camera and date query params required"})

    # Convert YYYY-MM-DD to path components YYYY/MM/DD
    date_parts = date.split("-")
    if len(date_parts) != 3:
        return _response(400, {"error": "date must be YYYY-MM-DD format"})

    prefix = f"footage/{date_parts[0]}/{date_parts[1]}/{date_parts[2]}/{camera}/"
    resp = s3.list_objects_v2(Bucket=S3_BUCKET, Prefix=prefix)

    files = []
    for obj in resp.get("Contents", []):
        if obj["Size"] == 0:
            continue
        url = s3.generate_presigned_url(
            "get_object",
            Params={"Bucket": S3_BUCKET, "Key": obj["Key"]},
            ExpiresIn=PRESIGN_EXPIRY,
        )
        files.append({
            "name": obj["Key"].split("/")[-1],
            "key": obj["Key"],
            "size": obj["Size"],
            "lastModified": obj["LastModified"].isoformat(),
            "url": url,
        })

    return _response(200, {"files": files})


def _response(status_code: int, body: dict) -> dict:
    """Build an API Gateway v2 response with CORS headers."""
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
        },
        "body": json.dumps(body),
    }
