"""CLI entry point for downloading and uploading footage."""

import click

from .download import download_footage
from .upload import upload_to_s3


@click.command()
@click.option("--start", required=True, help="Start time, e.g. '2026-04-27 16:00:00'")
@click.option("--end", required=True, help="End time, e.g. '2026-04-27 22:00:00'")
@click.option("--cameras", default="all", help="Camera filter (default: all)")
@click.option("--chunk-minutes", default=60, help="Download in chunks of N minutes (default: 60)")
@click.option("--skip-upload", is_flag=True, help="Download only, skip S3 upload")
def main(start: str, end: str, cameras: str, chunk_minutes: int, skip_upload: bool) -> None:
    """Download footage from UniFi Protect and upload to S3."""
    click.echo(f"Downloading footage from {start} to {end} in {chunk_minutes}-min chunks...")
    local_dir = download_footage(start=start, end=end, cameras=cameras, chunk_minutes=chunk_minutes)

    if not skip_upload:
        click.echo("Uploading to S3...")
        upload_to_s3(local_dir=local_dir)
        click.echo("Done.")
    else:
        click.echo(f"Files saved to {local_dir}")


if __name__ == "__main__":
    main()
