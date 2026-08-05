#!/usr/bin/env bash
# yt-audio installer — Linux / macOS / Android (Termux)
# One-line install:  curl -fsSL <URL> | bash
set -euo pipefail

SCRIPT_URL="${YT_AUDIO_URL:-https://raw.githubusercontent.com/late8b/Portable-youtube-audio-downloader-for-windows-mac-and-linux/main/yt-audio.py}"
INSTALL_DIR="${YT_AUDIO_INSTALL_DIR:-$HOME/bin}"
PYTHON="python3"

if command -v python >/dev/null 2>&1; then
    PYTHON="python"
fi

echo "==> Installing yt-audio to $INSTALL_DIR"
mkdir -p "$INSTALL_DIR"

if ! command -v yt-dlp >/dev/null 2>&1 && [ ! -x "$HOME/.local/bin/yt-dlp" ]; then
    echo "==> Installing yt-dlp"
    OS=$(uname -s)
    case "$OS" in
        Darwin)
            if command -v brew >/dev/null 2>&1; then
                brew install yt-dlp
            else
                mkdir -p "$HOME/.local/bin"
                curl -fsSL -o "$HOME/.local/bin/yt-dlp" "https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp_macos"
                chmod +x "$HOME/.local/bin/yt-dlp"
            fi
            ;;
        *)
            if [ -d /data/data/com.termux/files ]; then
                pkg install -y yt-dlp ffmpeg python
            else
                mkdir -p "$HOME/.local/bin"
                curl -fsSL -o "$HOME/.local/bin/yt-dlp" "https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp"
                chmod +x "$HOME/.local/bin/yt-dlp"
            fi
            ;;
    esac
else
    echo "==> yt-dlp already installed"
fi

if ! command -v ffmpeg >/dev/null 2>&1; then
    echo "==> Installing ffmpeg (required for mp3)"
    case "$(uname -s)" in
        Darwin) brew install ffmpeg ;;
        *) if [ -d /data/data/com.termux/files ]; then
               pkg install -y ffmpeg
           elif command -v apt-get >/dev/null 2>&1; then
               sudo apt-get install -y ffmpeg
           elif command -v dnf >/dev/null 2>&1; then
               sudo dnf install -y ffmpeg
           elif command -v pacman >/dev/null 2>&1; then
               sudo pacman -S --noconfirm ffmpeg
           else
               echo "!! Install ffmpeg yourself, then re-run."
           fi
           ;;
    esac
else
    echo "==> ffmpeg already installed"
fi

echo "==> Downloading yt-audio.py"
curl -fsSL -o "$INSTALL_DIR/yt-audio.py" "$SCRIPT_URL"
chmod +x "$INSTALL_DIR/yt-audio.py"

ln -sf "$INSTALL_DIR/yt-audio.py" "$INSTALL_DIR/yt-audio"

echo "==> Done."
echo ""
echo "Add this to your shell profile if not already present:"
echo "    export PATH=\"\$HOME/bin:\$PATH\""
echo ""
echo "Then run:"
echo "    yt-audio <youtube-url> [more-urls...]"
