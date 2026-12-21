"""Create Windows-safe naming proposals without changing source files."""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path

from .classification import DocumentType


def safe_stem(value: str) -> str:
    value = re.sub(r'[\\/:*?"<>|]', " ", value)
    return re.sub(r"\s+", " ", value).strip(" .")


def propose_filename(filename: str, document_type: DocumentType, reference: str | None = None,
                     ectd_section: str | None = None, consecutive: str | None = None,
                     today: date | None = None) -> str:
    suffix = Path(filename).suffix
    ref = safe_stem(reference or "")
    original = safe_stem(Path(filename).stem)
    if not ref:
        run_date = (today or date.today()).isoformat()
        return f"Needs Ref - {run_date} - {original}{suffix}"
    if document_type is DocumentType.REPORT:
        stem = f"{ref} Report"
    elif document_type is DocumentType.STUDY_TABULATED_SUMMARY:
        stem = f"{ref} {safe_stem(ectd_section)} Study Tabulated Summary" if ectd_section else f"{ref} Needs eCTD Section - Study Tabulated Summary"
    elif document_type in (DocumentType.REPORT_AMENDMENT, DocumentType.REPORT_ADDENDUM):
        family = document_type.value
        number = safe_stem(consecutive or "")
        stem = f"{ref} {family} {number.zfill(2)}" if number.isdigit() else f"{ref} {family} Needs Consecutive Number"
    elif document_type is DocumentType.NEEDS_TITLE_REVIEW:
        stem = f"Needs Title Review - {ref} - {original}"
    else:
        stem = f"Needs Document Type - {ref} - {original}"
    return f"{stem}{suffix}"

