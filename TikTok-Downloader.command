#!/bin/bash
cd "$(dirname "$0")"
source venv/bin/activate
python tik-tok-downloader.py
read -p "Press Enter to close..."
