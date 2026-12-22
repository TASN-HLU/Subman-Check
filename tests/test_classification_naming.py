from datetime import date

from subman_qc.classification import DocumentType, classify_filename
from subman_qc.naming import propose_filename


def test_classifies_existing_document_families():
    assert classify_filename("99999 2-6-3-4 Study Tabulated Summary.pdf") is DocumentType.STUDY_TABULATED_SUMMARY
    assert classify_filename("99999 Report Amendment 01.pdf") is DocumentType.REPORT_AMENDMENT
    assert classify_filename("99999 Report Addendum 02.pdf") is DocumentType.REPORT_ADDENDUM
    assert classify_filename("99999 Report.pdf") is DocumentType.REPORT
    assert classify_filename("99999 Comments.docx") is DocumentType.EXCLUDED


def test_naming_proposals_follow_file_naming_rules():
    assert propose_filename("incoming.pdf", DocumentType.REPORT, "99999") == "99999 Report.pdf"
    assert propose_filename("incoming.pdf", DocumentType.STUDY_TABULATED_SUMMARY, "99999", "2-6-3-4") == "99999 2-6-3-4 Study Tabulated Summary.pdf"
    assert propose_filename("incoming.pdf", DocumentType.REPORT_AMENDMENT, "99999", consecutive="1") == "99999 Report Amendment 01.pdf"
    assert propose_filename("Final Study Report.pdf", DocumentType.REPORT, today=date(2026, 12, 21)) == "Needs Ref - 2026-12-21 - Final Study Report.pdf"


def test_uncertain_types_are_not_guessed_as_reports():
    assert classify_filename("random document.pdf") is DocumentType.NEEDS_DOCUMENT_TYPE
