#!/usr/bin/env python3
"""
YouTube Slides to PDF Converter
Automatically extracts presentation slides from YouTube videos and creates a PDF
"""

import cv2
import numpy as np
import os
import hashlib
import argparse
import subprocess
import sys
from pathlib import Path
from PIL import Image
import tempfile
import glob

class YouTubeSlidesToPDF:
    def __init__(self, similarity_threshold=0.95, sample_interval=2):
        self.similarity_threshold = similarity_threshold
        self.sample_interval = sample_interval
    
    def download_video(self, url, output_dir):
        """Download YouTube video using existing utility"""
        print(f"📥 Downloading video from: {url}")
        
        # Use existing downloader
        result = subprocess.run([
            sys.executable, "Youtube_Downloader_Helper_Utility.py", "download", url
        ], capture_output=True, text=True)
        
        if result.returncode != 0:
            raise Exception(f"Download failed: {result.stderr}")
        
        # Find the downloaded video file
        downloads_dir = Path("downloads")
        video_files = list(downloads_dir.glob("*.mp4"))
        
        if not video_files:
            raise Exception("No video file found after download")
        
        # Get the most recent video file
        video_file = max(video_files, key=os.path.getctime)
        video_title = video_file.stem
        
        print(f"✅ Downloaded: {video_title}")
        return str(video_file), video_title
    
    def extract_slides(self, video_path, output_dir):
        """Extract unique slides from video"""
        print(f"🎬 Extracting slides from video...")
        
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            raise Exception(f"Cannot open video: {video_path}")
        
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        duration = total_frames / fps
        
        print(f"📊 Video: {duration:.1f}s, {fps:.1f} FPS")
        
        unique_slides = []
        slide_hashes = set()
        frame_count = 0
        slide_count = 0
        sample_interval = int(fps * self.sample_interval)
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            if frame_count % sample_interval == 0:
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                frame_hash = hashlib.md5(gray.tobytes()).hexdigest()
                
                is_unique = True
                
                # Check similarity with existing slides
                for existing_slide in unique_slides:
                    similarity = cv2.matchTemplate(gray, existing_slide['gray'], cv2.TM_CCOEFF_NORMED)[0][0]
                    if similarity > self.similarity_threshold:
                        is_unique = False
                        break
                
                if frame_hash in slide_hashes:
                    is_unique = False
                
                if is_unique:
                    slide_count += 1
                    timestamp = frame_count / fps
                    
                    slide_filename = f"slide_{slide_count:03d}_{timestamp:.1f}s.jpg"
                    slide_path = os.path.join(output_dir, slide_filename)
                    cv2.imwrite(slide_path, frame)
                    
                    unique_slides.append({
                        'gray': gray,
                        'path': slide_path,
                        'timestamp': timestamp
                    })
                    slide_hashes.add(frame_hash)
                    
                    print(f"  ✅ Slide {slide_count} at {timestamp:.1f}s")
            
            frame_count += 1
            
            # Progress indicator
            if frame_count % (sample_interval * 15) == 0:
                progress = (frame_count / total_frames) * 100
                print(f"  📈 Progress: {progress:.1f}%")
        
        cap.release()
        print(f"🎯 Extracted {slide_count} unique slides")
        return slide_count
    
    def create_pdf(self, slides_dir, output_name):
        """Create PDF from extracted slides"""
        print(f"📄 Creating PDF...")
        
        slides_path = Path(slides_dir)
        slide_files = sorted(list(slides_path.glob("slide_*.jpg")))
        
        if not slide_files:
            raise Exception("No slides found to create PDF")
        
        images = []
        for slide_file in slide_files:
            img = Image.open(slide_file)
            if img.mode != 'RGB':
                img = img.convert('RGB')
            images.append(img)
        
        pdf_path = slides_path / f"{output_name}.pdf"
        
        if images:
            images[0].save(
                pdf_path,
                save_all=True,
                append_images=images[1:],
                format='PDF'
            )
            
            print(f"✅ PDF created: {pdf_path}")
            return str(pdf_path)
        
        raise Exception("No images to convert to PDF")
    
    def process_youtube_video(self, url, output_dir=None):
        """Main processing function"""
        if output_dir is None:
            output_dir = "output"
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        try:
            # Download video
            video_file, video_title = self.download_video(url, output_dir)
            
            # Create slides directory
            slides_dir = os.path.join(output_dir, "slides")
            os.makedirs(slides_dir, exist_ok=True)
            
            # Extract slides
            slide_count = self.extract_slides(video_file, slides_dir)
            
            # Create PDF
            safe_title = "".join(c for c in video_title if c.isalnum() or c in (' ', '-', '_')).rstrip()
            safe_title = safe_title.replace(' ', '_')[:50]  # Limit length
            
            pdf_path = self.create_pdf(slides_dir, f"{safe_title}_slides")
            
            print(f"\n🎉 SUCCESS!")
            print(f"📊 Extracted {slide_count} slides")
            print(f"📄 PDF: {pdf_path}")
            
            return pdf_path, slide_count
            
        except Exception as e:
            print(f"❌ Error: {e}")
            raise

def main():
    parser = argparse.ArgumentParser(description='Convert YouTube presentation videos to PDF slides')
    parser.add_argument('url', help='YouTube video URL')
    parser.add_argument('-o', '--output', default='output', help='Output directory (default: output)')
    parser.add_argument('-s', '--similarity', type=float, default=0.95, 
                       help='Similarity threshold for duplicate detection (default: 0.95)')
    parser.add_argument('-i', '--interval', type=int, default=2,
                       help='Sampling interval in seconds (default: 2)')
    
    args = parser.parse_args()
    
    print("🎬 YouTube Slides to PDF Converter")
    print("=" * 40)
    
    converter = YouTubeSlidesToPDF(
        similarity_threshold=args.similarity,
        sample_interval=args.interval
    )
    
    try:
        pdf_path, slide_count = converter.process_youtube_video(args.url, args.output)
        print(f"\n✨ Conversion complete! Check: {pdf_path}")
    except Exception as e:
        print(f"\n❌ Failed: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
