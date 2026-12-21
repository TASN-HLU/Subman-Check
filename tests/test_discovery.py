from pathlib import Path

from subman_qc.discovery import discover_loose_files


def test_discovery_is_non_recursive_and_hashes_loose_files(tmp_path: Path):
    (tmp_path / "one.pdf").write_bytes(b"synthetic pdf fixture")
    child = tmp_path / "nested"
    child.mkdir()
    (child / "two.pdf").write_bytes(b"not discovered")
    found = discover_loose_files(tmp_path, {".pdf"})
    assert [record.name for record in found] == ["one.pdf"]
    assert len(found[0].sha256) == 64

