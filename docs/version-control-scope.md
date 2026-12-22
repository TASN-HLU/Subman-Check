# Repository and data boundaries

This public repository versions the reusable workflow source code and documentation that is suitable for public sharing.

## Keep local or in approved corporate storage

- Source study reports and their amendments or addenda.
- Internal checklist and comment-template files.
- Extracted report text, rendered pages and screenshots.
- Findings, run indexes, review evidence and generated CRO comments.
- Local paths, credentials and machine-specific configuration.

The local review workflow reads reports from an explicitly configured processing folder. GitHub stores the workflow code; it is not the storage location for report inputs or review outputs.

Before committing, check the staged file list and confirm that it contains only source code, public-safe documentation and synthetic test fixtures. The repository `.gitignore` excludes common report and output formats, but the staged-file check remains required.
