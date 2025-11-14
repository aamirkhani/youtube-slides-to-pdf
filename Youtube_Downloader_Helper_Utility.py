#!/usr/bin/env python3
"""
YouTube Downloader Helper Utility v1.1
Consolidated utility for searching and downloading YouTube videos using RapidAPI
Auto-commits enabled for all changes
"""

import requests
import json
import os
import re
import random
from urllib.parse import urlparse

class YouTubeDownloaderHelper:
    def __init__(self):
        # API key pool - rotates through keys for reliability
        self.api_keys = [
            "04df553b3amsh87b2e843c5d6d57p1c2f17jsn72f5beccca63",
            "d1d3d44987msh91a3a6e9a3f0c26p10dfc5jsn7bc2a7bb061f"
        ]
        self.base_url = "https://youtube-media-downloader.p.rapidapi.com/v2"
        self.download_dir = "/mnt/c/q/YoutubeDeepResearch/YoutubeDownloader_3rdparty_r5/downloads"
        
        # Create download directory if it doesn't exist
        os.makedirs(self.download_dir, exist_ok=True)
    
    def get_random_api_key(self):
        """Get random API key from pool"""
        return random.choice(self.api_keys)
    
    def test_api_key(self, api_key):
        """Test if API key works"""
        url = f"{self.base_url}/video/details"
        headers = {
            "X-RapidAPI-Key": api_key,
            "X-RapidAPI-Host": "youtube-media-downloader.p.rapidapi.com"
        }
        params = {"videoId": "dQw4w9WgXcQ"}  # Test video
        
        try:
            response = requests.get(url, headers=headers, params=params, timeout=30)
            return response.status_code == 200
        except:
            return False
    
    def extract_video_id(self, url):
        """Extract video ID from YouTube URL"""
        match = re.search(r'(?:v=|\/)([0-9A-Za-z_-]{11})', url)
        return match.group(1) if match else None
    
    def search_videos(self, query, limit=10):
        """Search YouTube videos using RapidAPI"""
        url = f"{self.base_url}/search/videos"
        
        for api_key in self.api_keys:
            headers = {
                "X-RapidAPI-Key": api_key,
                "X-RapidAPI-Host": "youtube-media-downloader.p.rapidapi.com"
            }
            
            params = {
                "keyword": query,
                "limit": limit
            }
            
            try:
                print(f"🔍 Searching for: '{query}'")
                response = requests.get(url, headers=headers, params=params, timeout=30)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    if 'items' in data and data['items']:
                        results = []
                        print(f"✅ Found {len(data['items'])} results:")
                        print("=" * 60)
                        
                        for i, item in enumerate(data['items'][:limit], 1):
                            video_info = {
                                'title': item.get('title', 'Unknown'),
                                'channel': item.get('channelTitle', 'Unknown'),
                                'video_id': item.get('id', 'Unknown'),
                                'url': f"https://www.youtube.com/watch?v={item.get('id', '')}"
                            }
                            results.append(video_info)
                            
                            print(f"{i}. {video_info['title']}")
                            print(f"   Channel: {video_info['channel']}")
                            print(f"   URL: {video_info['url']}")
                            print()
                        
                        return results
                    else:
                        print("❌ No results found")
                        return []
                else:
                    print(f"❌ Search failed with key: {response.status_code}")
                    continue
                    
            except Exception as e:
                print(f"❌ Search error with key: {e}")
                continue
        
        print("❌ All API keys failed for search")
        return []
    
    def get_video_details(self, video_url):
        """Get video details and download URL"""
        video_id = self.extract_video_id(video_url)
        if not video_id:
            print("❌ Invalid YouTube URL")
            return None
        
        url = f"{self.base_url}/video/details"
        
        for api_key in self.api_keys:
            headers = {
                "X-RapidAPI-Key": api_key,
                "X-RapidAPI-Host": "youtube-media-downloader.p.rapidapi.com"
            }
            params = {"videoId": video_id}
            
            try:
                response = requests.get(url, headers=headers, params=params, timeout=30)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    if 'videos' in data and data['videos'] and 'items' in data['videos']:
                        video_info = {
                            'title': data.get('title', 'Unknown'),
                            'download_url': data['videos']['items'][0]['url'],
                            'video_id': video_id
                        }
                        return video_info
                    else:
                        print("❌ No video data found")
                        return None
                else:
                    print(f"❌ API failed with key: {response.status_code}")
                    continue
                    
            except Exception as e:
                print(f"❌ Error with key: {e}")
                continue
        
        print("❌ All API keys failed for video details")
        return None
    
    def download_video(self, video_url):
        """Download YouTube video"""
        print(f"🎬 Downloading: {video_url}")
        
        # Get video details
        video_info = self.get_video_details(video_url)
        if not video_info:
            return False
        
        title = video_info['title']
        download_url = video_info['download_url']
        
        print(f"📹 Title: {title}")
        print("⬇️ Starting download...")
        
        try:
            # Download with proper headers
            download_headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Accept': 'video/mp4,video/*',
                'Referer': 'https://www.youtube.com/',
                'Origin': 'https://www.youtube.com'
            }
            
            response = requests.get(download_url, headers=download_headers, stream=True, timeout=120)
            
            if response.status_code == 200:
                # Clean filename
                filename = f"{title[:50].replace('/', '_').replace(':', '_').replace('?', '_')}.mp4"
                filepath = os.path.join(self.download_dir, filename)
                
                with open(filepath, 'wb') as f:
                    downloaded = 0
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)
                            downloaded += len(chunk)
                            if downloaded % 5000000 == 0:  # Every 5MB
                                print(f"Downloaded: {downloaded/1024/1024:.1f} MB")
                
                # Validate file
                if self.validate_video_file(filepath):
                    file_size = os.path.getsize(filepath)
                    print(f"✅ Success! Downloaded: {filename}")
                    print(f"📁 Size: {file_size/1024/1024:.2f} MB")
                    print(f"📂 Location: {filepath}")
                    return filepath
                else:
                    print("❌ Downloaded file validation failed")
                    return False
            else:
                print(f"❌ Download failed: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ Download error: {e}")
            return False
    
    def validate_video_file(self, filepath):
        """Validate downloaded video file"""
        try:
            file_size = os.path.getsize(filepath)
            
            # Check file size
            if file_size < 1000:
                print("❌ File too small")
                return False
            
            # Check file header for video signatures
            with open(filepath, 'rb') as f:
                header = f.read(16)
            
            # Common video file signatures
            video_signatures = [
                b'\x00\x00\x00\x18ftypmp4',  # MP4
                b'\x00\x00\x00\x20ftypmp4',  # MP4
                b'ftyp',  # General MP4/MOV
            ]
            
            is_video = any(sig in header for sig in video_signatures)
            return is_video or file_size > 100000  # Accept if reasonably sized
            
        except Exception as e:
            print(f"❌ Validation error: {e}")
            return False
    
    def download_from_search(self, query, video_index=0):
        """Search and download video by index"""
        results = self.search_videos(query)
        
        if not results:
            return False
        
        if video_index >= len(results):
            print(f"❌ Invalid index. Found {len(results)} videos.")
            return False
        
        selected_video = results[video_index]
        print(f"🎯 Selected: {selected_video['title']}")
        
        return self.download_video(selected_video['url'])

# Convenience functions for direct usage
def search_youtube(query, limit=10):
    """Search YouTube videos"""
    helper = YouTubeDownloaderHelper()
    return helper.search_videos(query, limit)

def download_youtube_video(video_url):
    """Download YouTube video"""
    helper = YouTubeDownloaderHelper()
    return helper.download_video(video_url)

def search_and_download(query, video_index=0):
    """Search and download video by index"""
    helper = YouTubeDownloaderHelper()
    return helper.download_from_search(query, video_index)

if __name__ == "__main__":
    import sys
    
    print("🎬 YouTube Downloader Helper Utility")
    print("=" * 50)
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  Search: python Youtube_Downloader_Helper_Utility.py search 'query'")
        print("  Download: python Youtube_Downloader_Helper_Utility.py download 'youtube_url'")
        print("  Search+Download: python Youtube_Downloader_Helper_Utility.py auto 'query' [index]")
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == "search" and len(sys.argv) >= 3:
        query = sys.argv[2]
        search_youtube(query)
    
    elif command == "download" and len(sys.argv) >= 3:
        video_url = sys.argv[2]
        download_youtube_video(video_url)
    
    elif command == "auto" and len(sys.argv) >= 3:
        query = sys.argv[2]
        index = int(sys.argv[3]) if len(sys.argv) >= 4 else 0
        search_and_download(query, index)
    
    else:
        print("❌ Invalid command or missing arguments")
