#!/usr/bin/env python3
"""
Create PDF from slides
"""

from PIL import Image
import os
from pathlib import Path

def create_pdf_from_slides(slides_dir="SLIDES_r9"):
    slides_path = Path(slides_dir)
    
    # Get all slide images
    slide_files = sorted(list(slides_path.glob("slide_*.jpg")))
    
    if not slide_files:
        print(f"❌ No slides found in {slides_dir}")
        return
    
    print(f"📄 Creating PDF from {len(slide_files)} slides...")
    
    # Convert images to PIL format
    images = []
    for slide_file in slide_files:
        img = Image.open(slide_file)
        # Convert to RGB if needed
        if img.mode != 'RGB':
            img = img.convert('RGB')
        images.append(img)
        print(f"✅ Added {slide_file.name}")
    
    # Save as PDF
    pdf_path = slides_path / "MoCo_Slides.pdf"
    
    if images:
        # First image is the base, rest are appended
        images[0].save(
            pdf_path,
            save_all=True,
            append_images=images[1:],
            format='PDF'
        )
        
        print(f"🎉 PDF created: {pdf_path}")
        print(f"📊 {len(images)} slides compiled into PDF")
    else:
        print("❌ No images to convert")

if __name__ == "__main__":
    create_pdf_from_slides()
