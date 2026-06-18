# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Python CLI tool for downloading TikTok videos using the TikWM API.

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
- `download()` - Validates URL, calls TikWM API, streams video to file with progress
- `validate_url()` - Regex validation for TikTok URLs (supports vm.tiktok.com, vt.tiktok.com, www.tiktok.com)
- `get_filename()` - Generates timestamped filenames

## Dependencies

- `requests` - HTTP client for TikWM API calls
