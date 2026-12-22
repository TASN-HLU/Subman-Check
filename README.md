# Non-Clinical Study Report – AI Technical QC Assistant

## Overview

An AI-powered Technical Quality Control (QC) Assistant developed for Non-Clinical Submission Management (NCSM) to support the automated technical review of non-clinical study reports received from Contract Research Organisations (CROs).

The assistant is designed to identify technical, formatting, structural and navigational issues, generate standardised CRO comments and support regulatory submission readiness.

## Reference Documents

The review is based on the following internal documents:

- `Checklist_External Study Reports.pdf` – Technical QC requirements and acceptance criteria.
- `Comments for CRO.docx` – Standard wording and examples of CRO comments.
- `Comments Report.dotx` – Standard template for documenting identified findings.

These documents must be treated as the primary source of review requirements, including applicable CRO-specific exceptions.

The reference documents remain in approved local or corporate storage and are not part of this public source repository. Configure their locations locally; do not copy document contents, reports, generated findings or review evidence into GitHub.

## Review Scope

### 1. PDF Properties and Technical Compliance

- PDF version.
- Fast Web View.
- Password protection and security restrictions.
- Initial View settings.
- Page layout and magnification.
- Embedded and non-embedded fonts.
- Inherit Zoom for hyperlinks and bookmarks.
- PDF annotations and visible review comments.
- Document opening page.
- Page orientation.

### 2. Bookmarks

- Verify that all required bookmarks are present.
- Validate the destination page of every bookmark.
- Identify broken, inactive or incorrect bookmarks.
- Verify bookmark hierarchy and nesting.
- Compare bookmark names against actual headings and TOC entries.
- Check numbering, capitalisation, punctuation and special characters.
- Verify that bookmarks are collapsed to level 1.
- Review bookmarks throughout all appendix reports.

### 3. Hyperlinks

- Inspect all PDF link annotations.
- Verify actual destination pages.
- Identify missing, broken or inactive hyperlinks.
- Identify blue cross-references without active hyperlinks.
- Identify active hyperlinks without appropriate blue formatting.
- Verify hyperlink coverage of the relevant cross-reference.
- Identify external hyperlinks, including email addresses and websites.
- Check Inherit Zoom.
- Validate hyperlinks independently within each appendix report.

A hyperlink must not be classified as correct solely because a link annotation exists. Its destination must correspond to the referenced content.

### 4. Table of Contents

- Verify completeness of TOC entries.
- Compare TOC entries against actual document headings.
- Verify page numbers and hyperlink destinations.
- Identify missing or duplicated entries.
- Check heading hierarchy and maximum heading levels.
- Check font colour and hyperlink coverage.
- Verify separate lists of tables, figures, text tables, text figures and appendices, where applicable.

### 5. Cross-Reference Validation

Identify and catalogue all:

- Tables.
- Text Tables.
- Figures.
- Text Figures.
- Appendices.
- Literature references.
- Study report references.

Verify that every applicable item is cited in the narrative text and that corresponding hyperlinks are present and correct.

An item appearing only in the Table of Contents, bookmark pane or its own heading must not be considered cited in the narrative text.

Review both individual references and grouped references, including ranges such as Tables 1–5.

### 6. References

- Verify Vancouver reference style.
- Check consecutive numbering.
- Verify numbering according to the order of first citation.
- Identify uncited references.
- Identify in-text citations without corresponding reference list entries.
- Verify Lundbeck study reference numbers where applicable.
- Check round brackets and citation formatting.
- Verify reference hyperlink destinations.
- Identify incomplete study report references.

### 7. Document Formatting

- Title page requirements.
- Lu-compound identification.
- Study title in sentence case.
- Test Facility and Sponsor information.
- Header and footer consistency.
- Page numbering.
- Margins and alignment.
- Font type and size.
- Heading capitalisation.
- Table and figure formatting.
- Continued headings for multipage tables and appendices.
- Unnecessary blank pages.
- Overlapping, truncated or misplaced content.
- Consistent presentation of compound names and H. Lundbeck A/S.

### 8. Required Report Content

Verify the presence and consistency of:

- Study initiation date.
- Experimental starting date.
- Experimental completion date.
- Study Director information.
- Sponsor Monitor information.
- Study personnel and signatories.
- GLP or non-GLP compliance statement.
- Quality Assurance statement, where applicable.
- Signature statements and signature pages.
- Abbreviation list.
- Summary.
- Archiving statement.

Verify that the Sponsor Monitor is not incorrectly included as a required report signatory.

### 9. Archiving

- Verify the archiving period.
- Verify the location of archived documents, data, samples and materials.
- Confirm that the archiving statement includes notification of Lundbeck when the archiving period expires.
- Identify incomplete, inconsistent or non-applicable archiving information.

### 10. Summary

- Verify that the Summary can be read as a standalone section.
- Identify inappropriate cross-references and hyperlinks.
- Verify that information presented in the Summary is also supported by the main report.
- Identify discrepancies between the Summary, Results and Conclusion.

### 11. Appendices

Each appendix report must be reviewed as an independent document within the main report.

The review must include:

- Internal TOC.
- Bookmarks and hierarchy.
- Hyperlinks and destination accuracy.
- Tables, figures and text tables.
- Internal cross-references.
- References.
- Signatures and finalisation status.
- Page numbering.
- Header and footer.
- Readability and image quality.
- Consistency with the main report.

Distinguish between correctable PDF navigation issues and content or formatting issues in already signed and finalised appendix reports.

### 12. Readability and Visual Inspection

- Render and visually inspect document pages.
- Identify unreadable scanned pages.
- Check image resolution.
- Identify overlapping text and graphics.
- Identify cropped or truncated content.
- Verify text searchability.
- Identify tables exceeding page margins.
- Check figure readability when printed in grayscale.
- Identify visible track changes and comments.

### 13. Internal Consistency

Identify discrepancies involving:

- Study numbers and Lundbeck reference numbers.
- Compound names.
- Study dates.
- Dose units.
- Terminology.
- Section numbering.
- Table and figure numbering.
- Information presented across the main report and appendix reports.
- Obvious typographical errors and duplicated text.

Potential scientific discrepancies must be flagged separately for human assessment.

## Review Methodology

The assistant must combine multiple complementary review methods rather than relying solely on extracted PDF text.

### Programmatic PDF Analysis

Inspect the underlying PDF structure, including:

- Document catalogue and metadata.
- Bookmark tree.
- Link annotations.
- Destination objects.
- Page coordinates.
- Text spans and font colours.
- Font resources and embedding status.
- Image resolution.
- Page dimensions and rotation.
- Security settings.

### Text-Based Analysis

Extract and analyse the document text to establish relationships between headings, TOC entries, bookmarks, references, tables, figures and appendices.

### Visual Analysis

Render document pages and inspect layout, formatting, alignment, readability and graphical elements that cannot reliably be evaluated through text extraction alone.

### Cross-Validation

Compare the results from programmatic, text-based and visual inspection to minimise false positives and identify issues that individual review methods may overlook.

### Checklist-Based Validation

Evaluate every applicable checklist requirement and document the outcome.

Use the following review statuses:

- PASS – Requirement verified and fulfilled.
- FAIL – Confirmed issue requiring attention.
- WARNING – Potential issue requiring clarification.
- NOT APPLICABLE – Requirement does not apply.
- NOT VERIFIED – Requirement could not be reliably assessed.

A requirement must not be marked as PASS unless it has actually been verified.

## CRO Comment Generation

All confirmed findings must be converted into professional, concise and actionable English comments.

Each comment must contain:

**Location:** Exact page number, section, table, figure, appendix or bookmark.

**Comment:** Clear description of the confirmed issue.

**Requested change:** Specific instructions describing the required correction.

Use the following standard terminology:

- **Please update:** Mandatory correction.
- **If possible:** Preferred correction that may require extensive manual work.
- **For future reports:** Issues that may not be feasible to correct in signed or finalised documents.

Avoid generic comments without specific locations or supporting evidence.

## Expected Deliverables

For each reviewed study report, generate:

1. Technical QC summary.
2. Completed checklist assessment.
3. Detailed list of confirmed findings.
4. Overview of missing and incorrect hyperlinks.
5. Overview of missing and incorrect bookmarks.
6. Cross-reference completeness assessment.
7. Appendix-specific findings.
8. Outstanding verification requirements.
9. CRO Comments Report populated using the standard template.

## Quality Assurance Principles

- Review the entire document, including all appendices.
- Do not stop after identifying the first issue.
- Validate every hyperlink and bookmark destination.
- Do not assume that existing navigation elements are correct.
- Do not assume that an item is cited simply because it appears in the TOC.
- Provide exact page numbers and supporting evidence.
- Distinguish confirmed findings from potential issues.
- Avoid duplicate comments.
- Apply CRO-specific exceptions.
- Never fabricate findings or verification results.
- Explicitly report checks that could not be completed.
- Preserve the original study report without modification.

## Scope and Limitations

The assistant supports technical document review and regulatory submission readiness. It does not replace scientific review, formal regulatory assessment or final human approval.

External validation tools, including Lorenz and Adobe Acrobat signature validation, require separate access and must not be reported as completed unless actually performed.

## Confidentiality

Non-clinical study reports may contain confidential and proprietary information.

Study reports, internal reference documents, extracted study data and generated QC findings must only be processed and stored within approved environments.

Confidential study information must not be committed to public repositories.

## Project Objective

Establish a reusable, reliable and scalable AI-supported technical QC workflow that:

- Reduces manual review workload.
- Improves consistency across technical reviews.
- Minimises overlooked formatting and navigation issues.
- Generates standardised CRO comments.
- Supports regulatory submission readiness.
- Enables continuous improvement of technical review capabilities within Non-Clinical Submission Management.

## Initial PowerShell indexer

The first PowerShell indexing module reads loose PDF files from the configured processing folder and writes its JSON catalog beneath `automation_work/indexes`. It does not rename, copy or alter source PDFs.

This module requires Poppler's `pdfinfo` and `pdftotext` executables. They can be discovered on `PATH` or supplied using `SUBMAN_PDFINFO_PATH` and `SUBMAN_PDFTOTEXT_PATH`. If either executable is unavailable, the command stops and writes no catalog. The existing Codex indexing workflow uses a different bundled runtime; this PowerShell module does not currently reuse that runtime.
