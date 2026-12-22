Set-StrictMode -Version Latest

function Resolve-PdfCommand {
    param(
        [Parameter(Mandatory)] [string] $Name,
        [string] $ExplicitPath
    )
    if ($ExplicitPath) {
        if (-not (Test-Path -LiteralPath $ExplicitPath -PathType Leaf)) {
            throw "$Name executable not found: $ExplicitPath"
        }
        return (Resolve-Path -LiteralPath $ExplicitPath).Path
    }
    $command = Get-Command $Name -ErrorAction SilentlyContinue
    if (-not $command) {
        throw "Required PDF utility '$Name' was not found. Install the approved Poppler tools or set its explicit path. No files were indexed."
    }
    return $command.Source
}

function Get-DocumentType {
    param([Parameter(Mandatory)] [string] $Filename, [string] $Text = "")
    $value = "$Filename`n$Text"
    if ($value -match '(?i)comments|checklist|template') { return 'Excluded' }
    if ($value -match '(?i)e?CTD\s*(supporting\s*)?study\s*table|tabulated\s*(summary|sumary|summery|summaries)') { return 'Study Tabulated Summary' }
    if ($value -match '(?i)addendum') { return 'Report Addendum' }
    if ($value -match '(?i)(report\s*)?amendment|amended\s*\d{1,2}') { return 'Report Amendment' }
    if ($value -match '(?i)\b(amended|letter|interim|expert)\s+report\b') { return 'Needs Title Review' }
    if ($value -match '(?i)\bstudy report\b|\breport\b') { return 'Report' }
    return 'Needs Document Type'
}

function Get-LundbeckReferenceCandidates {
    param([Parameter(Mandatory)] [string] $Text)
    $matches = [regex]::Matches($Text, '(?i)Lundbeck\s+(?:Reference|Ref)\.?\s*No\.?\s*[:.]?\s*([A-Z0-9-]+)')
    @($matches | ForEach-Object { $_.Groups[1].Value.Trim() } | Sort-Object -Unique)
}

function Get-StudyNumberCandidates {
    param([Parameter(Mandatory)] [string] $Text)
    $matches = [regex]::Matches($Text, '(?i)(?:CRO\s+)?Study\s+No\.?\s*[:.]?\s*([A-Z0-9-]+)')
    @($matches | ForEach-Object { $_.Groups[1].Value.Trim() } | Sort-Object -Unique)
}

function Get-IndexReportCatalog {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory)] [string] $ProcessingFolder,
        [string] $PdfInfoPath,
        [string] $PdfToTextPath,
        [string] $IndexFolderName = 'automation_work/indexes'
    )
    $root = (Resolve-Path -LiteralPath $ProcessingFolder -ErrorAction Stop).Path
    $pdfInfo = Resolve-PdfCommand -Name 'pdfinfo' -ExplicitPath $PdfInfoPath
    $pdfToText = Resolve-PdfCommand -Name 'pdftotext' -ExplicitPath $PdfToTextPath
    $files = @(Get-ChildItem -LiteralPath $root -File -Filter '*.pdf' | Sort-Object Name)
    $records = [System.Collections.Generic.List[object]]::new()

    foreach ($file in $files) {
        $infoLines = @(& $pdfInfo $file.FullName 2>&1)
        if ($LASTEXITCODE -ne 0) { throw "pdfinfo failed for '$($file.Name)': $($infoLines -join ' ')" }
        $info = ($infoLines -join "`n")
        $pageMatch = [regex]::Match($info, '(?m)^Pages:\s+(\d+)\s*$')
        $text = (& $pdfToText -layout $file.FullName - 2>$null) -join "`n"
        if ($LASTEXITCODE -ne 0) { throw "pdftotext failed for '$($file.Name)'. No complete catalog was written." }
        $refCandidates = @(Get-LundbeckReferenceCandidates -Text $text)
        $studyCandidates = @(Get-StudyNumberCandidates -Text $text)
        $records.Add([ordered]@{
            filename = $file.Name
            sha256 = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
            size_bytes = $file.Length
            modified_utc = $file.LastWriteTimeUtc.ToString('o')
            page_count = if ($pageMatch.Success) { [int]$pageMatch.Groups[1].Value } else { $null }
            pdf_version = ([regex]::Match($info, '(?m)^PDF version:\s*(.+)$').Groups[1].Value.Trim())
            encrypted = ([regex]::Match($info, '(?m)^Encrypted:\s*(.+)$').Groups[1].Value.Trim())
            document_type_candidate = Get-DocumentType -Filename $file.Name -Text $text
            lundbeck_reference_candidates = $refCandidates
            cro_study_number_candidates = $studyCandidates
            report_qc_eligible_candidate = ((Get-DocumentType -Filename $file.Name -Text $text) -in @('Report', 'Report Amendment', 'Report Addendum'))
            source_modified = $false
        })
    }

    $indexRoot = Join-Path $root $IndexFolderName
    New-Item -ItemType Directory -Force -Path $indexRoot | Out-Null
    $outputPath = Join-Path $indexRoot ("index_{0}.json" -f (Get-Date -Format 'yyyy-MM-dd_HHmmss'))
    $payload = [ordered]@{
        created_utc = [DateTime]::UtcNow.ToString('o')
        processing_folder = $root
        scan_scope = 'loose PDF files only; no subfolders'
        pdf_info_tool = $pdfInfo
        pdf_to_text_tool = $pdfToText
        source_files_modified = $false
        reports = @($records)
    }
    $payload | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $outputPath -Encoding utf8
    [pscustomobject]@{ IndexPath = $outputPath; Count = $records.Count; Reports = @($records) }
}

Export-ModuleMember -Function Get-DocumentType, Get-LundbeckReferenceCandidates, Get-StudyNumberCandidates, Get-IndexReportCatalog
