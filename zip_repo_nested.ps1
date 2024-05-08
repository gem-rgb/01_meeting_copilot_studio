$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem

$repoRoot    = "c:\Users\HomePC\Desktop\01_meeting_copilot_studio"
$topLevel    = "meeting_copilot_studio"
$outZip      = "c:\Users\HomePC\Desktop\01_meeting_copilot_studio_Submission.zip"
$excludeDirs = @("node_modules","dist","my-task","target","__pycache__",".mypy_cache")

if (Test-Path $outZip) { Remove-Item $outZip -Force }
Write-Host "Building ZIP..."

$zipStream = [System.IO.File]::Create($outZip)
$archive = New-Object System.IO.Compression.ZipArchive($zipStream,[System.IO.Compression.ZipArchiveMode]::Create)

$allItems = Get-ChildItem -Path $repoRoot -Recurse -Force -File | Where-Object {
    $rel = $_.FullName.Substring($repoRoot.Length + 1)
    $parts = $rel -split '\\'
    $skip = $false
    foreach ($ex in $excludeDirs) { if ($parts -contains $ex) { $skip=$true; break } }
    -not $skip
}

$count = 0
foreach ($file in $allItems) {
    $rel = $file.FullName.Substring($repoRoot.Length + 1)
    $entryName = "$topLevel/$($rel -replace '\\','/')"
    try {
        $entry = $archive.CreateEntry($entryName,[System.IO.Compression.CompressionLevel]::Fastest)
        $es = $entry.Open(); $fs = [System.IO.File]::OpenRead($file.FullName)
        $fs.CopyTo($es); $fs.Close(); $es.Close(); $count++
    } catch { Write-Host "WARN: skipped $rel" }
}

$archive.Dispose(); $zipStream.Close()
$zipSize = [math]::Round((Get-Item $outZip).Length / 1MB, 1)
Write-Host "Created $outZip ($zipSize MB, $count files)"

$vz = [System.IO.Compression.ZipFile]::OpenRead($outZip)
$hasHead = @($vz.Entries | Where-Object { $_.FullName -like "*/.git/HEAD" })
$gitCount = @($vz.Entries | Where-Object { $_.FullName -like "*/.git/*" }).Count
$vz.Dispose()
Write-Host ".git entries: $gitCount, HEAD present: $($hasHead.Count -gt 0)"
if ($hasHead.Count -eq 0) { Write-Host "ERROR: .git/HEAD missing!"; exit 1 }
Write-Host "Done!"
