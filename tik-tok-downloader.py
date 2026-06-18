import os
import re
import requests
from datetime import datetime

class TikTokDownloader:
    def __init__(self, save_path='tiktok_videos'):
        self.save_path = save_path
        os.makedirs(save_path, exist_ok=True)

    def validate_url(self, url):
        return bool(re.match(r'https?://((?:vm|vt|www)\.)?tiktok\.com/.*', url))

    def get_filename(self, custom_name=None):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        if custom_name:
            return f"{custom_name}_{timestamp}.mp4"
        return f"tiktok_{timestamp}.mp4"

    def download(self, video_url, custom_name=None):
        """Download a TikTok video via TikWM API."""
        if not self.validate_url(video_url):
            print("Error: Invalid TikTok URL")
            return None

        filename = self.get_filename(custom_name)
        output_path = os.path.join(self.save_path, filename)

        try:
            response = requests.post(
                "https://www.tikwm.com/api/",
                data={"url": video_url, "hd": 1},
                timeout=30,
            )
            data = response.json()

            if data.get("code") != 0 or not data.get("data"):
                print(f"API error: {data.get('msg', 'Unknown error')}")
                return None

            download_url = data["data"].get("hdplay") or data["data"].get("play")
            if not download_url:
                print("Error: No download URL found")
                return None

            print("Downloading video...")
            video_response = requests.get(download_url, stream=True, timeout=60)
            video_response.raise_for_status()

            total_size = int(video_response.headers.get('content-length', 0))
            downloaded = 0

            with open(output_path, 'wb') as f:
                for chunk in video_response.iter_content(chunk_size=8192):
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_size:
                        progress = (downloaded / total_size) * 100
                        print(f"\rProgress: {progress:.1f}%", end='')

            print(f"\nVideo successfully downloaded: {output_path}")
            return output_path

        except Exception as e:
            print(f"Download failed: {e}")
            return None

if __name__ == "__main__":
    downloader = TikTokDownloader(save_path='downloaded_tiktoks')

    print("=== TikTok Video Downloader ===")
    print("Enter 'q' to quit\n")

    while True:
        video_url = input("Enter TikTok URL: ").strip()

        if video_url.lower() == 'q':
            print("Goodbye!")
            break

        if not video_url:
            print("Please enter a valid URL\n")
            continue

        downloader.download(video_url)
        print()
