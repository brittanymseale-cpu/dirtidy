from dirtidy.scanner import FileInfo
from dirtidy.hashing import hash_file, find_duplicates



def test_hash_file_same_content_same_hash(tmp_path):
    file1 = tmp_path / "a.txt"
    file2 = tmp_path / "b.txt"
    file1.write_text("identical content")
    file2.write_text("identical content")

    assert hash_file(file1) == hash_file(file2)


def test_hash_file_different_content_different_hash(tmp_path):
    file1 = tmp_path / "a.txt"
    file2 = tmp_path / "b.txt"
    file1.write_text("content one")
    file2.write_text("content two")

    assert hash_file(file1) != hash_file(file2)


def test_find_duplicates_groups_identical_files(tmp_path):
    file1 = tmp_path / "dup1.txt"
    file2 = tmp_path / "dup2.txt"
    file3 = tmp_path / "unique.txt"
    file1.write_text("same")
    file2.write_text("same")
    file3.write_text("different")

    files = [
        FileInfo(path=file1, size=4, mtime=0),
        FileInfo(path=file2, size=4, mtime=0),
        FileInfo(path=file3, size=9, mtime=0),
    ]

    dupes = find_duplicates(files)

    assert len(dupes) == 1
    dupe_paths = list(dupes.values())[0]
    assert set(dupe_paths) == {file1, file2}


def test_find_duplicates_no_duplicates_returns_empty(tmp_path):
    file1 = tmp_path / "a.txt"
    file2 = tmp_path / "b.txt"
    file1.write_text("one")
    file2.write_text("two")

    files = [
        FileInfo(path=file1, size=3, mtime=0),
        FileInfo(path=file2, size=3, mtime=0),
    ]

    dupes = find_duplicates(files)

    assert dupes == {}
