## Support my work: https://buymeacoffee.com/genghiskhan

Portable youtube audio downloader for windows, mac and linux (command-line)
ANDROID APK version coming soon

## Highlights

- 🎧 **YouTube to MP3** — downloads audio and auto-converts to high-quality MP3
- 🔇 **No ads, no trackers, no bloat** — just a single lightweight script
- 🌙 **Works with your browser closed** — uses your saved YouTube login automatically
- 🧵 **Batch download** — multiple videos with a single command
- 🌍 **Cross-platform** — Windows, macOS, Linux, Android (Termux)
- 🔓 **Free & open source** — GPL-3.0, forever free

## Prerequisites

- **Python 3** (Windows: Microsoft Store; Linux: `sudo apt install python3` / `sudo dnf install python3` / `sudo pacman -S python`; macOS: `brew install python`)
- **ffmpeg** — required for mp3 conversion. The installers below install it for you.
- **deno** (JS runtime) — without it YouTube blocks the download as a bot. Install with:
  - Windows: `winget install DenoLand.Deno`
  - macOS: `brew install deno`
  - Linux: `curl -fsSL https://deno.land/install.sh | sh`
- **Logged into YouTube in your browser** (Firefox/Chrome/Edge/Safari) — the script pulls your cookies automatically to avoid bot-check captchas.

## How to install?

**Linux/Mac** — one-liner:
```bash
curl -fsSL https://raw.githubusercontent.com/late8b/Portable-youtube-audio-downloader-for-windows-mac-and-linux/main/install.sh | bash
```

**Windows** — one-liner (PowerShell):
```powershell
irm https://raw.githubusercontent.com/late8b/Portable-youtube-audio-downloader-for-windows-mac-and-linux/main/install.ps1 | iex
```

## How to run the software?

Once installed, the software downloads the video and converts it to mp3 — the discarded video is auto-deleted after conversion. Download multiple videos with one command by separating URLs with a space:

```bash
yt-audio <URL1> <URL2> ...
```
