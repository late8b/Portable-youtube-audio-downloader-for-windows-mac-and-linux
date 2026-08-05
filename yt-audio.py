#!/usr/bin/env python3
"""yt-audio — portable YouTube audio downloader (Windows/macOS/Linux/Termux)."""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

APP_NAME = "yt-audio"
VERSION = "1.0.0"


def platform() -> str:
    if sys.platform.startswith("win"):
        return "windows"
    if sys.platform == "darwin":
        return "macos"
    if sys.platform.startswith("linux"):
        if "ANDROID_ROOT" in os.environ and Path("/data/data/com.termux").exists():
            return "termux"
        return "linux"
    return sys.platform


def find_ytdlp() -> Path | None:
    """Locate yt-dlp: PATH, well-known dirs, script dir, cwd."""
    if exe := shutil.which("yt-dlp"):
        return Path(exe)
    home = Path.home()
    candidates = []
    if platform() == "windows":
        candidates += [
            home / "yt-dlp.exe",
            Path(os.environ.get("LOCALAPPDATA", "")) / "yt-dlp" / "yt-dlp.exe",
        ]
    else:
        candidates += [
            home / ".local" / "bin" / "yt-dlp",
            home / "bin" / "yt-dlp",
            Path("/usr/local/bin/yt-dlp"),
            Path("/usr/bin/yt-dlp"),
        ]
    if platform() == "termux":
        candidates.append(Path("/data/data/com.termux/files/usr/bin/yt-dlp"))
    script_dir = Path(__file__).resolve().parent
    candidates.append(script_dir / ("yt-dlp.exe" if platform() == "windows" else "yt-dlp"))
    candidates.append(Path.cwd() / ("yt-dlp.exe" if platform() == "windows" else "yt-dlp"))
    for c in candidates:
        if c.is_file() and os.access(c, os.X_OK):
            return c
    return None


def default_downloads_dir() -> Path:
    home = Path.home()
    if platform() == "termux":
        storage = Path.home() / "storage" / "downloads"
        if storage.exists():
            return storage
    return home / "Downloads"


def detect_browsers() -> list[str]:
    """Browsers to try for cookies, most-likely first."""
    if platform() == "windows":
        return ["edge", "chrome", "firefox"]
    if platform() == "macos":
        return ["safari", "chrome", "firefox"]
    if platform() == "termux":
        return []
    return ["firefox", "chromium", "chrome", "brave"]


def browser_is_installed(browser: str) -> bool:
    names = {
        "edge": ["msedge", "microsoft-edge"],
        "chrome": ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser"],
        "firefox": ["firefox"],
        "brave": ["brave-browser", "brave"],
        "safari": ["safari"],
    }
    return any(shutil.which(n) for n in names.get(browser, [browser]))


def main() -> int:
    p = argparse.ArgumentParser(
        prog=APP_NAME,
        description="Download YouTube audio as MP3. Requires yt-dlp; ffmpeg for conversion.",
    )
    p.add_argument("urls", nargs="+", help="YouTube URL(s), separated by spaces")
    p.add_argument("-o", "--output", default=None,
                   help="output directory (default: platform Downloads folder)")
    p.add_argument("-q", "--quality", default="192",
                   help="audio bitrate kbps, 0=best (default: 192)")
    p.add_argument("-p", "--playlist", action="store_true",
                   help="download whole playlist")
    p.add_argument("--no-cookies", action="store_true",
                   help="skip browser cookie extraction")
    p.add_argument("--cookies", default=None,
                   help="path to a Netscape cookies.txt file")
    p.add_argument("--yt-dlp", default=None, help="path to the yt-dlp binary")
    p.add_argument("--js-runtime", default="deno",
                   help="JS runtime for YouTube challenges: deno|node|none (default: deno)")
    p.add_argument("--update", action="store_true", help="update yt-dlp then exit")
    p.add_argument("--version", action="version", version=f"{APP_NAME} {VERSION}")
    args = p.parse_args()

    if args.yt_dlp:
        ytdlp = Path(args.yt_dlp)
        if not ytdlp.is_file():
            print(f"error: --yt-dlp path not found: {ytdlp}", file=sys.stderr)
            return 1
    else:
        ytdlp = find_ytdlp()
    if not ytdlp:
        print(
            "error: yt-dlp not found.\n"
            "Install it, then retry:\n"
            "  Windows:  winget install yt-dlp.yt-dlp\n"
            "  Linux:    sudo curl -L https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp -o /usr/local/bin/yt-dlp && sudo chmod +x /usr/local/bin/yt-dlp\n"
            "  macOS:    brew install yt-dlp\n"
            "  Termux:   pkg install yt-dlp\n"
            "or pass --yt-dlp /path/to/yt-dlp",
            file=sys.stderr,
        )
        return 1

    if args.update:
        return subprocess.call([str(ytdlp), "--update"])

    out_dir = Path(args.output) if args.output else default_downloads_dir()
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        print(f"error: cannot create output dir {out_dir}: {e}", file=sys.stderr)
        return 1

    cmd = [str(ytdlp)]
    if not args.no_cookies and not args.cookies and platform() != "termux":
        for b in detect_browsers():
            if browser_is_installed(b):
                cmd += ["--cookies-from-browser", b]
                break
    if args.cookies:
        cmd += ["--cookies", args.cookies]
    if args.js_runtime != "none":
        cmd += ["--remote-components", "ejs:npm", "--js-runtimes", args.js_runtime]
    cmd += [
        "--extract-audio",
        "--audio-format", "mp3",
        "--embed-metadata",
        "--newline",
        "--output", str(out_dir / "%(title)s [%(id)s].%(ext)s"),
    ]
    if args.quality != "0":
        cmd += ["--audio-quality", args.quality]
    if not args.playlist:
        cmd += ["--no-playlist"]
    cmd += args.urls

    print(f"[{APP_NAME}] yt-dlp: {ytdlp}")
    print(f"[{APP_NAME}] output: {out_dir}")
    return subprocess.call(cmd)


if __name__ == "__main__":
    sys.exit(main())
