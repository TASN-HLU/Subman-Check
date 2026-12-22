[CmdletBinding()]
param(
    [string] $ProcessingFolder = $env:SUBMAN_QUESTION_ROOT,
    [string] $PdfInfoPath = $env:SUBMAN_PDFINFO_PATH,
    [string] $PdfToTextPath = $env:SUBMAN_PDFTOTEXT_PATH
)

$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrWhiteSpace($ProcessingFolder)) {
    throw 'Pass -ProcessingFolder or set SUBMAN_QUESTION_ROOT to the local Question folder.'
}
Import-Module (Join-Path $PSScriptRoot '..\src\Subman.QC\Indexing.psm1') -Force
$result = Get-IndexReportCatalog -ProcessingFolder $ProcessingFolder -PdfInfoPath $PdfInfoPath -PdfToTextPath $PdfToTextPath
$result | Select-Object IndexPath, Count | Format-List
$result.Reports | Select-Object filename, document_type_candidate, lundbeck_reference_candidates, cro_study_number_candidates, page_count | Format-Table -AutoSize
