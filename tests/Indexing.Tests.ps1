$modulePath = Join-Path $PSScriptRoot '..\src\Subman.QC\Indexing.psm1'
Import-Module $modulePath -Force

Describe 'Indexing text classification' {
    It 'classifies report families and excludes generated comments' {
        Get-DocumentType 'SYNTHETIC Report.pdf' | Should Be 'Report'
        Get-DocumentType 'SYNTHETIC Report Amendment 01.pdf' | Should Be 'Report Amendment'
        Get-DocumentType 'SYNTHETIC Report Addendum 01.pdf' | Should Be 'Report Addendum'
        Get-DocumentType 'SYNTHETIC Study Tabulated Summary.pdf' | Should Be 'Study Tabulated Summary'
        Get-DocumentType 'SYNTHETIC Comments.docx' | Should Be 'Excluded'
    }

    It 'extracts reference and CRO study candidates from text' {
        $sample = "Lundbeck Ref. No. 99999`nStudy No. SYNTHETIC-001"
        @(Get-LundbeckReferenceCandidates $sample) | Should Be @('99999')
        @(Get-StudyNumberCandidates $sample) | Should Be @('SYNTHETIC-001')
    }
}
