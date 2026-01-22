import subprocess
import os
import re
import requests
from typing import Optional
from datetime import datetime

class TikTokDownloader:
    def __init__(self, save_path: str = 'tiktok_videos'):
        """
        Initialize TikTok downloader with configurable save path
        
        Args:
            save_path (str): Directory where videos will be saved
        """
        self.save_path = save_path
        self.create_save_directory()
    
    def create_save_directory(self) -> None:
        """Create the save directory if it doesn't exist"""
        if not os.path.exists(self.save_path):
            os.makedirs(self.save_path)
    
    @staticmethod
    def validate_url(url: str) -> bool:
        """
        Validate if the provided URL is a TikTok URL
        
        Args:
            url (str): URL to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        tiktok_pattern = r'https?://((?:vm|vt|www)\.)?tiktok\.com/.*'
        return bool(re.match(tiktok_pattern, url))
    
    
    def get_filename(self, video_url: str, custom_name: Optional[str] = None) -> str:
        """
        Generate filename for the video
        
        Args:
            video_url (str): Video URL
            custom_name (Optional[str]): Custom name for the video file
            
        Returns:
            str: Generated filename
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        if custom_name:
            return f"{custom_name}_{timestamp}.mp4"
        return f"tiktok_{timestamp}.mp4"
    
    def download_via_api(self, video_url: str, output_path: str) -> bool:
        """
        Download TikTok video via TikWM API (fallback method)
        """
        try:
            api_url = "https://www.tikwm.com/api/"
            response = requests.post(api_url, data={"url": video_url, "hd": 1}, timeout=30)
            data = response.json()

            if data.get("code") == 0 and data.get("data"):
                video_data = data["data"]
                # Try HD first, then regular play URL
                download_url = video_data.get("hdplay") or video_data.get("play")

                if download_url:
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

                    print()  # Newline after progress
                    return True
            else:
                print(f"API error: {data.get('msg', 'Unknown error')}")
        except Exception as e:
            print(f"API download failed: {e}")
        return False

    def download_video(self, video_url: str, custom_name: Optional[str] = None) -> Optional[str]:
        """
        Download TikTok video - tries yt-dlp first, then falls back to API

        Args:
            video_url (str): URL of the TikTok video
            custom_name (Optional[str]): Custom name for the video file

        Returns:
            Optional[str]: Path to downloaded file if successful, None otherwise
        """
        if not self.validate_url(video_url):
            print("Error: Invalid TikTok URL")
            return None

        filename = self.get_filename(video_url, custom_name)
        output_path = os.path.join(self.save_path, filename)

        # Try yt-dlp first
        cmd = [
            'yt-dlp',
            '--impersonate', 'chrome',
            '--cookies-from-browser', 'chrome',
            '--no-check-certificate',
            '--quiet',
            '--progress',
            '-o', output_path,
            video_url
        ]

        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode == 0 and os.path.exists(output_path):
                print(f"Video successfully downloaded: {output_path}")
                return output_path
        except Exception:
            pass

        # Fallback to API method
        print("yt-dlp failed, trying alternative method...")
        if self.download_via_api(video_url, output_path):
            print(f"Video successfully downloaded: {output_path}")
            return output_path

        print("Error: Could not download video")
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

        downloader.download_video(video_url)
        print()
