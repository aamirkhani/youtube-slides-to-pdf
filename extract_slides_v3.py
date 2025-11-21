#!/usr/bin/env python3
"""
Extract unique slides from presentation video using the proven technique
"""

import cv2
import numpy as np
import os
from pathlib import Path
import hashlib
from datetime import datetime

def extract_unique_slides(video_path, output_dir, similarity_threshold=0.95):
    """Extract unique slides from video based on frame similarity"""
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Open video
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"❌ Error opening video: {video_path}")
        return
    
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = total_frames / fps
    
    print(f"📹 Video info: {duration:.1f}s, {fps:.1f} FPS, {total_frames} frames")
    
    unique_slides = []
    slide_hashes = set()
    frame_count = 0
    slide_count = 0
    
    # Sample every 2 seconds to find slide changes
    sample_interval = int(fps * 2)
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        if frame_count % sample_interval == 0:
            # Convert to grayscale for comparison
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Calculate frame hash for duplicate detection
            frame_hash = hashlib.md5(gray.tobytes()).hexdigest()
            
            is_unique = True
            
            # Compare with existing slides
            for existing_slide in unique_slides:
                # Calculate structural similarity
                similarity = cv2.matchTemplate(gray, existing_slide['gray'], cv2.TM_CCOEFF_NORMED)[0][0]
                
                if similarity > similarity_threshold:
                    is_unique = False
                    break
            
            # Check hash for exact duplicates
            if frame_hash in slide_hashes:
                is_unique = False
            
            if is_unique:
                slide_count += 1
                timestamp = frame_count / fps
                
                # Save slide
                slide_filename = f"slide_{slide_count:03d}_{timestamp:.1f}s.jpg"
                slide_path = os.path.join(output_dir, slide_filename)
                cv2.imwrite(slide_path, frame)
                
                # Store for comparison
                unique_slides.append({
                    'gray': gray,
                    'path': slide_path,
                    'timestamp': timestamp
                })
                slide_hashes.add(frame_hash)
                
                print(f"✅ Slide {slide_count}: {slide_filename} (at {timestamp:.1f}s)")
        
        frame_count += 1
        
        # Progress indicator
        if frame_count % (sample_interval * 10) == 0:
            progress = (frame_count / total_frames) * 100
            print(f"📊 Progress: {progress:.1f}%")
    
    cap.release()
    
    print(f"🎯 Extracted {slide_count} unique slides to {output_dir}")
    return slide_count

if __name__ == "__main__":
    video_file = "downloads/Vision Transformers Explained | The ViT Paper.mp4"
    slides_dir = "SLIDES_v3"
    
    print("🎬 Extracting slides using proven technique...")
    
    if os.path.exists(video_file):
        slide_count = extract_unique_slides(video_file, slides_dir)
        print(f"\n✅ Complete! {slide_count} unique slides saved in '{slides_dir}' directory")
    else:
        print(f"❌ Video file not found: {video_file}")
