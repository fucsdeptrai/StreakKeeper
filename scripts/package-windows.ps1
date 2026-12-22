param([switch]$Signed)

$ErrorActionPreference = 'Stop'
$signingArgs = @()
if ($Signed) {
    if (-not $env:VPK_SIGN_TEMPLATE -or -not $env:VPK_SIGN_TEMPLATE.Contains('{{file}}')) {
        throw 'Set VPK_SIGN_TEMPLATE to a signing command containing {{file}}'
    }
    $signingArgs = @('--signTemplate', $env:VPK_SIGN_TEMPLATE)
}

$version = uv run --locked --python 3.11 python -c "from importlib.metadata import version; print(version('streakkeeper'))"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

./.vpk/vpk.exe pack --packId StreakKeeper --packVersion $version --packDir dist/StreakKeeper --mainExe StreakKeeper.exe `
    --icon StreakKeeper.ico --runtime win-x64 --channel win-x64 --outputDir dist/releases @signingArgs
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

if ($Signed) {
    $installer = 'dist/releases/StreakKeeper-win-x64-Setup.exe'
    if ((Get-AuthenticodeSignature -FilePath $installer).Status -ne 'Valid') {
        throw "Invalid Authenticode signature on $installer"
    }
    $extracted = Join-Path ([System.IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
    try {
        Expand-Archive -LiteralPath 'dist/releases/StreakKeeper-win-x64-Portable.zip' -DestinationPath $extracted
        $app = Get-ChildItem $extracted -Recurse -Filter StreakKeeper.exe |
            Where-Object { Test-Path (Join-Path $_.DirectoryName '_internal') } |
            Select-Object -First 1
        if (-not $app -or (Get-AuthenticodeSignature -FilePath $app.FullName).Status -ne 'Valid') {
            throw 'Invalid Authenticode signature on the packaged app'
        }
    } finally {
        if (Test-Path $extracted) { Remove-Item -LiteralPath $extracted -Recurse }
    }
}
