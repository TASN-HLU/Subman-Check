"""Non-recursive discovery of loose files in the configured processing folder."""
from __future__ import annotations

import hashlib
from datetime import datetime, timezone
from pathlib import Path

from .models import FileRecord


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def discover_loose_files(folder: Path, extensions: set[str]) -> list[FileRecord]:
    """List eligible extension matches directly in folder; never recurse."""
    root = folder.expanduser().resolve()
    if not root.is_dir():
        raise NotADirectoryError(f"Processing folder does not exist: {root}")
    wanted = {extension.casefold() for extension in extensions}
    records: list[FileRecord] = []
    for path in sorted(root.iterdir(), key=lambda item: item.name.casefold()):
        if not path.is_file() or path.suffix.casefold() not in wanted:
            continue
        stat = path.stat()
        records.append(FileRecord(
            path=path,
            name=path.name,
            extension=path.suffix,
            size_bytes=stat.st_size,
            modified_utc=datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat(),
            sha256=sha256_file(path),
        ))
    return records

