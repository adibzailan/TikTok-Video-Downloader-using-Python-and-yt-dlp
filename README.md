# TikTok Video Downloader
![TikTok Cover](LogoTikTok.png)

A Python CLI tool for downloading TikTok videos via the TikWM API.

[![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

## Features

- Downloads TikTok videos in HD when available
- Progress tracking during download
- Timestamped filenames
- Supports vm.tiktok.com, vt.tiktok.com, and www.tiktok.com URLs

## Prerequisites

- Python 3.7+
- `requests`

## Installation

1. Clone the repository:
```bash
git clone https://github.com/adibzailan/tiktok-downloader.git
cd tiktok-downloader
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

```bash
python tik-tok-downloader.py
```

The tool prompts for TikTok URLs in a loop. Enter `q` to quit.

### Example

```
=== TikTok Video Downloader ===
Enter 'q' to quit

Enter TikTok URL: https://www.tiktok.com/@user/video/1234567890
Downloading video...
Progress: 100.0%
Video successfully downloaded: downloaded_tiktoks/tiktok_20260209_143012.mp4
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Disclaimer

This tool is for educational purposes only. Comply with TikTok's terms of service and respect content creators' rights.
