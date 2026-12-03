import hashlib
from collections import defaultdict
from pathlib import Path

from .scanner import FileInfo


def hash_file(path: Path, chunk_size: int = 8192) -> str:
    """Compute the SHA-256 hash of a file's contents, reading in chunks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(chunk_size):
            hasher.update(chunk)
    return hasher.hexdigest()


def find_duplicates(files: list[FileInfo]) -> dict[str, list[Path]]:
    """Group files by content hash, returning only groups with 2+ files."""
    by_hash: dict[str, list[Path]] = defaultdict(list)

    for file_info in files:
        try:
            file_hash = hash_file(file_info.path)
        except (OSError, PermissionError):
            continue
        by_hash[file_hash].append(file_info.path)

    return {h: paths for h, paths in by_hash.items() if len(paths) > 1}