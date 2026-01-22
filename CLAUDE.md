# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Python CLI tool for downloading TikTok videos using yt-dlp with a fallback to the TikWM API.

## Commands

### Setup
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Run
```bash
python tik-tok-downloader.py
```

## Architecture

Single-file application (`tik-tok-downloader.py`) with one class:

**TikTokDownloader** - Main downloader class with:
- `download_video()` - Primary entry point; tries yt-dlp first, falls back to TikWM API
- `download_via_api()` - Fallback download using TikWM API (tikwm.com)
- `validate_url()` - Regex validation for TikTok URLs (supports vm.tiktok.com, vt.tiktok.com, www.tiktok.com)
- `get_filename()` - Generates timestamped filenames

### Download Strategy
1. First attempts yt-dlp with Chrome impersonation and cookies
2. If yt-dlp fails, falls back to TikWM API for HD video fetch

## Dependencies

- `yt-dlp` - Primary download engine (requires Chrome browser for cookie integration)
- `requests` - Used for API fallback method
