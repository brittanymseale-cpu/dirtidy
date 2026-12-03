import json
import time
from pathlib import Path

import click

from .hashing import find_duplicates
from .scanner import walk_directory


@click.group()
def cli():
    """dirtidy - scan directories for large, old, and duplicate files."""
    pass


@cli.command()
@click.argument("path")
@click.option("--duplicates", is_flag=True, help="Show duplicate files by content.")
@click.option("--older-than", type=int, default=None, help="Show files older than N days.")
@click.option("--json", "as_json", is_flag=True, help="Output as JSON.")
def scan(path, duplicates, older_than, as_json):
    """Scan PATH and report on files found."""
    files = walk_directory(path)

    result = {
        "path": path,
        "total_files": len(files),
        "total_size_bytes": sum(f.size for f in files),
    }

    if duplicates:
        dupe_groups = find_duplicates(files)
        result["duplicate_groups"] = {
            h: [str(p) for p in paths] for h, paths in dupe_groups.items()
        }

    if older_than is not None:
        cutoff = time.time() - (older_than * 86400)
        old_files = [f for f in files if f.mtime < cutoff]
        result["older_than_days"] = older_than
        result["old_files"] = [str(f.path) for f in old_files]

    if as_json:
        click.echo(json.dumps(result, indent=2))
    else:
        click.echo(f"Scanned: {result['path']}")
        click.echo(f"Total files: {result['total_files']}")
        click.echo(f"Total size: {result['total_size_bytes']:,} bytes")
        if duplicates:
            n_groups = len(result["duplicate_groups"])
            click.echo(f"Duplicate groups found: {n_groups}")
        if older_than is not None:
            click.echo(f"Files older than {older_than} days: {len(result['old_files'])}")


if __name__ == "__main__":
    cli()
