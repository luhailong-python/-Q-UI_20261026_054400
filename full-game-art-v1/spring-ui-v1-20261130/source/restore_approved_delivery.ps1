param([string]$DestinationArtRoot)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression.FileSystem
$sourceArtRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))
$projectRoot = Split-Path -Parent $sourceArtRoot
$targetRoot = if ($DestinationArtRoot) { [IO.Path]::GetFullPath($DestinationArtRoot) } else { $sourceArtRoot }
$separator = [IO.Path]::DirectorySeparatorChar
if (!$targetRoot.StartsWith($projectRoot + $separator, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Restore destination must be inside this project.'
}

function Assert-NoReparseParent([string]$TargetPath) {
    $cursor = $TargetPath
    while ($cursor -and $cursor.Length -ge $projectRoot.Length) {
        if (Test-Path -LiteralPath $cursor) {
            $item = Get-Item -LiteralPath $cursor -Force
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw ('Reparse path rejected: ' + $cursor) }
        }
        if ($cursor -eq $projectRoot) { break }
        $cursor = Split-Path -Parent $cursor
    }
}

function Get-ExactSha256([string]$FilePath) {
    $algorithm = [Security.Cryptography.SHA256]::Create()
    $stream = [IO.File]::OpenRead($FilePath)
    try { return [BitConverter]::ToString($algorithm.ComputeHash($stream)).Replace('-', '').ToLowerInvariant() }
    finally { $stream.Dispose(); $algorithm.Dispose() }
}

function Restore-VerifiedLayer([string]$RecordName) {
    $record = Get-Content -LiteralPath (Join-Path $sourceArtRoot ('records/' + $RecordName)) -Raw | ConvertFrom-Json
    $archivePath = Join-Path $sourceArtRoot ('delivery/' + [IO.Path]::GetFileName($record.file))
    if ((Get-ExactSha256 $archivePath) -ne $record.sha256) { throw 'Archive SHA mismatch.' }
    $expected = @{}
    foreach ($row in $record.payload) { $expected[$row.file] = $row }
    $archive = [IO.Compression.ZipFile]::OpenRead($archivePath)
    try {
        if ($archive.Entries.Count -ne $expected.Count) { throw 'Archive entry count mismatch.' }
        foreach ($entry in $archive.Entries) {
            $name = $entry.FullName.Replace('\', '/')
            if ([IO.Path]::IsPathRooted($name) -or $name.Contains(':') -or @($name.Split('/') | Where-Object { $_ -eq '..' -or $_ -eq '.' }).Count -or !$expected.ContainsKey($name)) { throw 'Unsafe or unexpected archive entry.' }
            if ((($entry.ExternalAttributes -shr 16) -band 0xF000) -eq 0xA000) { throw 'Archive symlinks are not supported.' }
            $destination = [IO.Path]::GetFullPath((Join-Path $targetRoot $name))
            if (!$destination.StartsWith($targetRoot.TrimEnd($separator) + $separator, [StringComparison]::OrdinalIgnoreCase)) { throw 'Archive path escaped destination.' }
            Assert-NoReparseParent $destination
            $parent = Split-Path -Parent $destination
            [IO.Directory]::CreateDirectory($parent) | Out-Null
            $inputStream = $entry.Open()
            try {
                $outputStream = [IO.File]::Create($destination)
                try { $inputStream.CopyTo($outputStream) } finally { $outputStream.Dispose() }
            } finally { $inputStream.Dispose() }
            if ((Get-ExactSha256 $destination) -ne $expected[$name].sha256) { throw ('Restored file SHA mismatch: ' + $name) }
        }
    } finally { $archive.Dispose() }
    return $expected.Count
}

Assert-NoReparseParent $targetRoot
$pictureCount = Restore-VerifiedLayer 'spring-ui-and-portraits-package-20261130.json'
$metadataCount = Restore-VerifiedLayer 'spring-ui-approved-metadata-package-20261130.json'
Write-Output ('Restored ' + $pictureCount + ' picture-package entries and ' + $metadataCount + ' adopted-metadata entries into ' + $targetRoot)
