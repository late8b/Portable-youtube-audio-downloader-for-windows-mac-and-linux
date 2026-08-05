# yt-audio installer — Windows (PowerShell)
# One-line install (run in PowerShell):
$ErrorActionPreference = "Stop"

$ScriptUrl = $env:YT_AUDIO_URL
if (-not $ScriptUrl) {
    $ScriptUrl = "https://raw.githubusercontent.com/late8b/Portable-youtube-audio-downloader-for-windows-mac-and-linux/main/yt-audio.py"
}
$InstallDir = Join-Path $env:USERPROFILE "yt-audio"

Write-Host "==> Installing yt-audio to $InstallDir"
New-Item -ItemType Directory -Force -Path $InstallDir | Out-Null

# yt-dlp
$ytdlp = Get-Command yt-dlp -ErrorAction SilentlyContinue
if (-not $ytdlp) {
    Write-Host "==> Installing yt-dlp"
    $yd = Join-Path $InstallDir "yt-dlp.exe"
    Invoke-WebRequest -Uri "https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp.exe" -OutFile $yd
} else {
    Write-Host "==> yt-dlp already installed"
    $yd = $ytdlp.Source
}

# ffmpeg
$ffmpeg = Get-Command ffmpeg -ErrorAction SilentlyContinue
if (-not $ffmpeg) {
    Write-Host "==> Installing ffmpeg (required for mp3)"
    try {
        winget install -e --id Gyan.FFmpeg --accept-package-agreements --accept-source-agreements | Out-Null
        # refresh PATH for this session
        $env:Path = [System.Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path", "User")
    } catch {
        Write-Warning "winget failed. Install ffmpeg from https://ffmpeg.org and re-run."
    }
} else {
    Write-Host "==> ffmpeg already installed"
}

Write-Host "==> Downloading yt-audio.py"
Invoke-WebRequest -Uri $ScriptUrl -OutFile (Join-Path $InstallDir "yt-audio.py")

$bat = Join-Path $InstallDir "yt-audio.bat"
$batContent = "@echo off`r`npython `"$InstallDir\yt-audio.py`" %*`r`n"
Set-Content -Path $bat -Value $batContent -Encoding ASCII

$userPath = [System.Environment]::GetEnvironmentVariable("Path", "User")
if ($userPath -notlike "*$InstallDir*") {
    [System.Environment]::SetEnvironmentVariable("Path", "$userPath;$InstallDir", "User")
    Write-Host "==> Added $InstallDir to PATH (restart terminal)"
}

Write-Host "==> Done."
Write-Host ""
Write-Host "Then run (after reopening your terminal):"
Write-Host "    yt-audio <youtube-url> [more-urls...]"
