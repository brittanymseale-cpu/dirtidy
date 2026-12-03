# dirtidy

This is a simple command line tool for admins to scan the files for old, large and duplicate files, (by content not just name)- built by a system admin that had an itch. Which is finding out what is eating up the disk space and where the duplicates are hiding.

## Demo

$ dirtidy scan C:\Projects\dirtidy
Scanned: C:\Projects\dirtidy
Total files: 2385
Total size: 32,402,430 bytes

$ dirtidy scan C:\Projects\dirtidy --duplicates
Scanned: C:\Projects\dirtidy
Total files: 2385
Total size: 32,402,430 bytes
Duplicate groups found: 78

$ dirtidy scan C:\Projects\dirtidy --json
{
  "path": "C:\\Projects\\dirtidy",
  "total_files": 2385,
  "total_size_bytes": 32402430
}

> Note: When the project folder with a real working virtual environment, dirtidy finds a large number of duplicates.

## Features
- Scans a directory recursively and reports total file count and total size
- --duplicates — finds files with identical content (via SHA-256 hashing), regardless of filename
- --older-than N — flags files that haven't been modified in N or more days
- --json — machine-readable output for piping into other tools or scripts
- Skips unreadable files (permission errors, broken links) instead of crashing

## Tech Stack
- Python 3 — core language
- Click — CLI framework (subcommands, flags, help text)
- hashlib (SHA-256) — content-based duplicate detection, read in 8KB chunks so large files don't get loaded into memory all at once
- pytest — automated test suite (7 tests covering the scanner and hashing logic)
- Hatchling — build backend for packaging

## How to Run
git clone https://github.com/brittanymseale-cpu/dirtidy.git
cd dirtidy
python -m venv venv
venv\Scripts\activate
pip install -e .
dirtidy scan <path>
dirtidy scan <path> --duplicates
dirtidy scan <path> --older-than 90
dirtidy scan <path> --json

## Running Tests
pytest -v
7 tests covering directory walking (including nested folders and empty directories) and duplicate detection (matching and non-matching content).

## Possible Improvements
- Add a --delete flag with a confirmation prompt to actually clean up duplicates (left out of v1 deliberately — reporting first, destructive actions later)
- Add an --exclude option to skip folders like venv or node_modules by default
- Publish to PyPI so it's installable via pip install dirtidy from anywhere

## License
MIT — see LICENSE
