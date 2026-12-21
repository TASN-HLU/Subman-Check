"""Filename-first document family classification aligned with File_Naming.md."""
from __future__ import annotations

import re
from enum import StrEnum


class DocumentType(StrEnum):
    STUDY_TABULATED_SUMMARY = "Study Tabulated Summary"
    REPORT_AMENDMENT = "Report Amendment"
    REPORT_ADDENDUM = "Report Addendum"
    REPORT = "Report"
    NEEDS_TITLE_REVIEW = "Needs Title Review"
    NEEDS_DOCUMENT_TYPE = "Needs Document Type"
    EXCLUDED = "Excluded"


SUMMARY = re.compile(r"(?:e?CTD\s*(?:supporting\s*)?stud(?:y\s*)?table|tabulated\s*(?:summar(?:y|ies|y?))?)", re.I)
AMENDMENT = re.compile(r"(?:report\s*)?amendment|amended\s*\d{1,2}|amendment\s*(?:no\.?\s*)?\d{1,2}", re.I)
ADDENDUM = re.compile(r"addendum", re.I)
VARIANT = re.compile(r"\b(?:amended|letter|interim|expert)\s+report\b", re.I)
EXCLUDED = re.compile(r"comments|checklist|template", re.I)


def classify_filename(filename: str) -> DocumentType:
    if EXCLUDED.search(filename):
        return DocumentType.EXCLUDED
    if SUMMARY.search(filename):
        return DocumentType.STUDY_TABULATED_SUMMARY
    if ADDENDUM.search(filename):
        return DocumentType.REPORT_ADDENDUM
    if AMENDMENT.search(filename):
        return DocumentType.REPORT_AMENDMENT
    if VARIANT.search(filename):
        return DocumentType.NEEDS_TITLE_REVIEW
    if re.search(r"\breport\b|\bstudy\b", filename, re.I):
        return DocumentType.REPORT
    return DocumentType.NEEDS_DOCUMENT_TYPE

