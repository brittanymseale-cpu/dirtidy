import os
from dataclasses import dataclass
from pathlib import Path


@dataclass
class FileInfo:
    path: Path
    size: int
    mtime: float


def walk_directory(path: str) -> list[FileInfo]:
    """Walk a directory and return info about every file found."""
    results = []
    root = Path(path)

    for dirpath, dirnames, filenames in os.walk(root):
        for filename in filenames:
            file_path = Path(dirpath) / filename
            try:
                stat = file_path.stat()
            except (OSError, FileNotFoundError):
                continue

            results.append(
                FileInfo(
                    path=file_path,
                    size=stat.st_size,
                    mtime=stat.st_mtime,
                )
            )

    return results

