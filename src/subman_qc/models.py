"""Shared structured result types used by independent QC modules."""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import StrEnum
from pathlib import Path
from typing import Any


class ReviewStatus(StrEnum):
    PASS = "PASS"
    FAIL = "FAIL"
    WARNING = "WARNING"
    NOT_APPLICABLE = "NOT APPLICABLE"
    NOT_VERIFIED = "NOT VERIFIED"
    MANUAL_REVIEW_REQUIRED = "MANUAL REVIEW REQUIRED"


@dataclass(frozen=True)
class FileRecord:
    path: Path
    name: str
    extension: str
    size_bytes: int
    modified_utc: str
    sha256: str


@dataclass
class ModuleResult:
    module: str
    status: ReviewStatus
    items_processed: int = 0
    findings: list[dict[str, Any]] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        value = asdict(self)
        value["status"] = self.status.value
        return value

