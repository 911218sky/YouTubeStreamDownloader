# YouTube Stream Downloader

A simple YouTube livestream downloader powered by [yt-dlp](https://github.com/yt-dlp/yt-dlp).

## Features

- Download YouTube livestreams from the beginning
- Auto-detect video title and use it as the filename
- Auto-reconnect on interruption
- Loop mode — download multiple streams without restarting

## Usage

### From source

Requires [uv](https://docs.astral.sh/uv/):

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

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) must be installed and available in PATH
- Python 3.12+ (only when running from source)

## Acknowledgements

Thanks to the authors and contributors of [yt-dlp](https://github.com/yt-dlp/yt-dlp) for building and maintaining such a powerful media downloading tool. This project would not be possible without their work.

## License

[Apache License 2.0](LICENSE)
