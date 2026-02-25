# AGENTS.md

This file provides guidance for AI agents working on this repository.

## Project Overview

YouTube Stream Downloader is a CLI tool that downloads YouTube livestreams using yt-dlp. It auto-fetches the video title for the filename, supports recording from the start of a stream, and auto-reconnects on failure.

## Tech Stack

- Python 3.12+
- yt-dlp (external dependency, must be in PATH)
- PyInstaller (for building executables)
- uv (package manager)

## Project Structure

- `main.py` — Entry point and all application logic
- `run.bat` — Windows batch file for quick execution
- `requirements.txt` — pip dependencies
- `pyproject.toml` — uv/Python project config
- `.github/workflows/build.yml` — CI to build executables for Windows/Linux/macOS
- `.github/workflows/record.yml` — Manual workflow to record a livestream and publish to Releases

## yt-dlp Reference

When adding or modifying yt-dlp features, consult these resources:

### Official Documentation
- **README (full options reference)**: https://github.com/yt-dlp/yt-dlp/blob/master/README.md
- **Wiki home**: https://github.com/yt-dlp/yt-dlp/wiki
- **Installation guide**: https://github.com/yt-dlp/yt-dlp/wiki/Installation
- **FAQ**: https://github.com/yt-dlp/yt-dlp/wiki/FAQ
- **Extractors (site-specific notes)**: https://github.com/yt-dlp/yt-dlp/wiki/extractors
- **EJS (YouTube JS challenges)**: https://github.com/yt-dlp/yt-dlp/wiki/EJS
- **PyPI page**: https://pypi.org/project/yt-dlp/
- **Man page (Arch)**: https://man.archlinux.org/man/yt-dlp.1

### Key yt-dlp Options Used in This Project
- `--live-from-start` — Record livestream from the beginning
- `--quiet` — Suppress console output
- `--no-warnings` — Suppress warning messages
- `-f bestvideo+bestaudio/best` — Select best quality
- `-o TEMPLATE` — Output filename template
- `--print FIELD` — Print metadata field (e.g., `title`) without downloading
- `--merge-output-format FORMAT` — Force merge into specific container (e.g., `mp4`)

### Useful yt-dlp Options to Consider Adding
Agents should look up these options in the README when implementing new features:
- `-F` / `--list-formats` — List available formats
- `--cookies` / `--cookies-from-browser` — Authentication for private/age-restricted content
- `--download-archive FILE` — Skip already-downloaded videos
- `--output` template variables: `%(title)s`, `%(id)s`, `%(upload_date)s`, `%(uploader)s`, `%(duration)s`, `%(resolution)s`
- `--write-thumbnail` — Save video thumbnail
- `--write-description` — Save video description
- `--write-info-json` — Save full metadata as JSON
- `--embed-thumbnail` — Embed thumbnail in file
- `--embed-metadata` — Embed metadata in file
- `--embed-subs` — Embed subtitles
- `--write-subs` / `--write-auto-subs` — Download subtitles
- `--sub-langs` — Specify subtitle languages
- `--sponsorblock-mark` / `--sponsorblock-remove` — SponsorBlock integration
- `--proxy URL` — Use a proxy
- `--limit-rate RATE` — Limit download speed
- `--retries N` — Number of retries
- `--fragment-retries N` — Number of retries for fragments
- `--concurrent-fragments N` — Download multiple fragments concurrently
- `--wait-for-video MIN[-MAX]` — Wait for scheduled livestream
- `--progress-template` — Customize progress output format
- `--exec CMD` — Execute command after download
- `--match-filter FILTER` — Filter videos by field values
- `--date` / `--datebefore` / `--dateafter` — Filter by upload date
- `--playlist-items` — Select specific playlist items
- `--no-playlist` — Download single video even if URL is a playlist

### yt-dlp Python API
If we ever switch from subprocess to library usage:
- Import: `import yt_dlp`
- Usage pattern:
  ```python
  ydl_opts = {"format": "bestvideo+bestaudio/best", "outtmpl": "%(title)s.%(ext)s"}
  with yt_dlp.YoutubeDL(ydl_opts) as ydl:
      ydl.download([url])
  ```
- API mirrors CLI options as dict keys (remove `--` prefix, replace `-` with `_`)

## Development

```bash
uv run main.py
```

## Build

Executables are built via GitHub Actions on tag push (`v*`). Uses PyInstaller with `--onefile`.

## Key Design Decisions

- No GUI dependencies — pure CLI for portability and CI compatibility
- yt-dlp is called as a subprocess, not as a library, to avoid version coupling
- `--live-from-start` is always used to capture the full stream
- `--quiet --no-warnings` with `stdout/stderr=DEVNULL` to suppress yt-dlp verbose output
- 120-second timeout for detecting stalled downloads
- Unsafe filename characters are stripped via regex

## Conventions

- All code in English
- Type annotations on all functions and variables
- Snake_case for functions and variables
- Keep everything in a single `main.py` unless complexity grows significantly