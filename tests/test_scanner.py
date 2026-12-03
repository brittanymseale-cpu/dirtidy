from dirtidy.scanner import walk_directory


def test_walk_directory_finds_files(tmp_path):
    # Create some files in the temp directory
    (tmp_path / "file1.txt").write_text("hello")
    (tmp_path / "file2.txt").write_text("world")

    subdir = tmp_path / "subdir"
    subdir.mkdir()
    (subdir / "file3.txt").write_text("nested")

    files = walk_directory(str(tmp_path))

    assert len(files) == 3
    names = {f.path.name for f in files}
    assert names == {"file1.txt", "file2.txt", "file3.txt"}


def test_walk_directory_empty_folder(tmp_path):
    files = walk_directory(str(tmp_path))
    assert files == []


def test_walk_directory_captures_size(tmp_path):
    (tmp_path / "sized.txt").write_text("12345")

    files = walk_directory(str(tmp_path))

    assert len(files) == 1
    assert files[0].size == 5
