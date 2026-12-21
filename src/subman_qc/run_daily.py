"""Safe initial orchestrator: inventory and classify, without modifying inputs."""
from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path

from .classification import classify_filename
from .discovery import discover_loose_files
from .models import ReviewStatus
from .naming import propose_filename


def build_dry_run(processing_folder: Path) -> dict:
    records = discover_loose_files(processing_folder, {".pdf", ".docx", ".doc"})
    files = []
    for record in records:
        kind = classify_filename(record.name)
        files.append({
            "filename": record.name,
            "sha256": record.sha256,
            "size_bytes": record.size_bytes,
            "document_type": kind.value,
            "proposed_filename": propose_filename(record.name, kind),
            "eligible_for_report_qc": kind.value in {"Report", "Report Amendment", "Report Addendum"},
            "source_modified": False,
        })
    return {
        "run_utc": datetime.now(timezone.utc).isoformat(),
        "processing_folder": str(processing_folder.resolve()),
        "mode": "inventory-and-classification-dry-run",
        "status": ReviewStatus.NOT_VERIFIED.value,
        "files": files,
        "notes": [
            "No source files were renamed, copied, or modified.",
            "Filename-only classification is provisional; uncertain documents need title-page review.",
            "This scaffold does not perform technical QC or produce a Comments Report.",
        ],
    }


def main() -> int:
    configured = os.environ.get("SUBMAN_QUESTION_ROOT")
    if not configured:
        raise SystemExit("Set SUBMAN_QUESTION_ROOT to the local Question processing folder.")
    print(json.dumps(build_dry_run(Path(configured)), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

