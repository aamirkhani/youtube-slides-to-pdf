#!/usr/bin/env python3
"""
🎨 Creative Slide Collage Generator
Creates beautiful visual summaries of extracted slides
"""

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os
import json
from pathlib import Path

def create_slide_collage():
    """🎨 Create an artistic collage of all slides"""
    slides_dir = Path("SLIDES_v2/raw")
    output_dir = Path("SLIDES_v2/analysis")
    
    # Load all slides
    slide_files = sorted(list(slides_dir.glob("*.jpg")))
    
    if not slide_files:
        print("❌ No slides found!")
        return
    
    print(f"🎨 Creating collage from {len(slide_files)} slides...")
    
    # Calculate grid dimensions
    cols = min(4, len(slide_files))
    rows = (len(slide_files) + cols - 1) // cols
    
    # Load and resize slides
    slide_images = []
    target_size = (300, 225)  # 4:3 aspect ratio
    
    for slide_file in slide_files:
        img = cv2.imread(str(slide_file))
        img_resized = cv2.resize(img, target_size)
        slide_images.append(img_resized)
    
    # Create collage canvas
    canvas_width = cols * target_size[0] + (cols + 1) * 20  # 20px padding
    canvas_height = rows * target_size[1] + (rows + 1) * 20 + 100  # Extra space for title
    
    # Create gradient background
    canvas = np.zeros((canvas_height, canvas_width, 3), dtype=np.uint8)
    
    # Add gradient background
    for i in range(canvas_height):
        ratio = i / canvas_height
        color = [
            int(102 + (118 - 102) * ratio),  # Blue gradient
            int(126 + (75 - 126) * ratio),
            int(234 + (162 - 234) * ratio)
        ]
        canvas[i, :] = color
    
    # Add slides to canvas
    for idx, slide_img in enumerate(slide_images):
        row = idx // cols
        col = idx % cols
        
        x = 20 + col * (target_size[0] + 20)
        y = 80 + row * (target_size[1] + 20)  # 80px for title space
        
        # Add white border
        border_thickness = 5
        cv2.rectangle(canvas, 
                     (x - border_thickness, y - border_thickness),
                     (x + target_size[0] + border_thickness, y + target_size[1] + border_thickness),
                     (255, 255, 255), -1)
        
        # Place slide
        canvas[y:y+target_size[1], x:x+target_size[0]] = slide_img
        
        # Add slide number
        cv2.putText(canvas, f"{idx+1}", (x+10, y+30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    # Add title
    title = "Vision Transformers Explained - Slide Overview"
    cv2.putText(canvas, title, (20, 40), 
               cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
    
    # Save collage
    collage_path = output_dir / "slide_collage.jpg"
    cv2.imwrite(str(collage_path), canvas)
    
    print(f"✨ Collage saved: {collage_path}")
    
    # Create timeline visualization
    create_timeline_viz(slide_files, output_dir)

def create_timeline_viz(slide_files, output_dir):
    """📊 Create timeline visualization"""
    # Extract timestamps from filenames
    timestamps = []
    for slide_file in slide_files:
        # Extract timestamp from filename like "slide_001_0.5s.jpg"
        parts = slide_file.stem.split('_')
        if len(parts) >= 3:
            time_str = parts[2].replace('s', '')
            try:
                timestamps.append(float(time_str))
            except:
                timestamps.append(0)
    
    # Create timeline canvas
    timeline_width = 1200
    timeline_height = 200
    timeline = np.ones((timeline_height, timeline_width, 3), dtype=np.uint8) * 240
    
    if timestamps:
        max_time = max(timestamps)
        
        # Draw timeline bar
        cv2.rectangle(timeline, (50, 90), (timeline_width-50, 110), (100, 100, 100), -1)
        
        # Add slide markers
        for i, ts in enumerate(timestamps):
            x = int(50 + (ts / max_time) * (timeline_width - 100))
            
            # Draw marker
            cv2.circle(timeline, (x, 100), 8, (67, 126, 234), -1)
            cv2.circle(timeline, (x, 100), 10, (255, 255, 255), 2)
            
            # Add slide number
            cv2.putText(timeline, str(i+1), (x-5, 85), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (50, 50, 50), 1)
            
            # Add timestamp
            cv2.putText(timeline, f"{ts:.1f}s", (x-15, 130), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.3, (100, 100, 100), 1)
        
        # Add title and labels
        cv2.putText(timeline, "Slide Timeline", (50, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (50, 50, 50), 2)
        
        cv2.putText(timeline, "0s", (45, 150), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.4, (100, 100, 100), 1)
        
        cv2.putText(timeline, f"{max_time:.0f}s", (timeline_width-60, 150), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.4, (100, 100, 100), 1)
    
    # Save timeline
    timeline_path = output_dir / "slide_timeline.jpg"
    cv2.imwrite(str(timeline_path), timeline)
    
    print(f"📊 Timeline saved: {timeline_path}")

if __name__ == "__main__":
    print("🎨 Creating Creative Slide Visualizations...")
    create_slide_collage()
    print("🎉 Creative visualizations complete!")
