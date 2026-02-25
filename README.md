# YouTube Stream Downloader

A simple YouTube livestream downloader powered by [yt-dlp](https://github.com/yt-dlp/yt-dlp).

## Features

- Download YouTube livestreams from the beginning
- Auto-detect video title and use it as the filename
- Auto-reconnect on interruption
- Loop mode — download multiple streams without restarting

## Setup

### 1. Install yt-dlp

yt-dlp must be installed and available in your PATH.

**Windows (winget):**
```bash
winget install yt-dlp
```

**Windows (pip):**
```bash
pip install yt-dlp
```

**macOS (Homebrew):**
```bash
brew install yt-dlp
```

**Linux (pip):**
```bash
pip install yt-dlp
```

See the [yt-dlp installation guide](https://github.com/yt-dlp/yt-dlp/wiki/Installation) for more options.

### 2. Install uv (for running from source)

**Windows (PowerShell):**
```powershell
irm https://astral.sh/uv/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

See the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/) for more options.

### 3. Set up the project

```bash
git clone https://github.com/your-username/YouTubeStreamDownloader.git
cd YouTubeStreamDownloader
uv sync
```

This will create a `.venv` with Python 3.12 and install all dependencies automatically.

## Usage

### From source

```bash
uv run main.py
```

### From Release

Download the executable for your platform from the [Releases](../../releases) page and run it directly.

Windows users can also double-click `run.bat`.

### Record via GitHub Actions

1. Go to **Actions** → **Record Stream**
2. Click **Run workflow**
3. Enter the livestream URL and optional max duration
4. The recording will be uploaded to Releases automatically

## Prerequisites

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) — must be installed and in PATH
- [Python 3.12+](https://www.python.org/downloads/) — only when running from source
- [uv](https://docs.astral.sh/uv/) — only when running from source
- [ffmpeg](https://ffmpeg.org/download.html) — recommended, for merging video/audio streams

## Acknowledgements

Thanks to the authors and contributors of [yt-dlp](https://github.com/yt-dlp/yt-dlp) for building and maintaining such a powerful media downloading tool. This project would not be possible without their work.

## License

[Apache License 2.0](LICENSE)
