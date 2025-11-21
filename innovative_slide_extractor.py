#!/usr/bin/env python3
"""
🚀 INNOVATIVE SLIDE EXTRACTOR v2.0
Advanced AI-powered slide extraction with creative features
"""

import cv2
import numpy as np
import os
import json
from pathlib import Path
import hashlib
from datetime import datetime
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont
import base64

class InnovativeSlideExtractor:
    def __init__(self, video_path, output_dir="SLIDES_v2"):
        self.video_path = video_path
        self.output_dir = Path(output_dir)
        self.setup_directories()
        self.metadata = {
            "extraction_time": datetime.now().isoformat(),
            "video_path": video_path,
            "slides": [],
            "analytics": {}
        }
        
    def setup_directories(self):
        """Create organized directory structure"""
        dirs = ['raw', 'processed', 'thumbnails', 'analysis', 'interactive']
        for d in dirs:
            (self.output_dir / d).mkdir(parents=True, exist_ok=True)
    
    def extract_with_ai_analysis(self):
        """🎯 Main extraction with AI-powered analysis"""
        print("🚀 Starting INNOVATIVE Slide Extraction...")
        
        cap = cv2.VideoCapture(self.video_path)
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        print(f"📊 Video Analysis: {total_frames} frames @ {fps:.1f} FPS")
        
        slides = []
        frame_count = 0
        slide_count = 0
        
        # 🧠 Smart sampling - adaptive based on content change
        sample_interval = max(1, int(fps * 0.5))  # Every 0.5 seconds
        
        prev_features = None
        scene_changes = []
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
                
            if frame_count % sample_interval == 0:
                # 🔍 Advanced feature extraction
                features = self.extract_advanced_features(frame)
                
                if prev_features is not None:
                    similarity = self.calculate_advanced_similarity(features, prev_features)
                    
                    # 🎨 Detect significant content changes (new slides)
                    if similarity < 0.85:  # More sensitive detection
                        timestamp = frame_count / fps
                        slide_info = self.process_slide(frame, slide_count, timestamp)
                        
                        if slide_info:
                            slides.append(slide_info)
                            slide_count += 1
                            scene_changes.append(timestamp)
                            print(f"✨ Slide {slide_count}: {slide_info['filename']} (at {timestamp:.1f}s)")
                
                prev_features = features
            
            frame_count += 1
            
            # Progress with style
            if frame_count % (sample_interval * 20) == 0:
                progress = (frame_count / total_frames) * 100
                print(f"🔄 Processing: {progress:.1f}% | Slides found: {slide_count}")
        
        cap.release()
        
        # 🎭 Post-processing magic
        self.create_slide_analytics(slides, scene_changes)
        self.generate_interactive_viewer(slides)
        self.create_slide_summary()
        
        print(f"🎉 Extraction Complete! {slide_count} slides with AI analysis")
        return slides
    
    def extract_advanced_features(self, frame):
        """🧠 Extract multiple feature types for better comparison"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Histogram features
        hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
        
        # Edge features
        edges = cv2.Canny(gray, 50, 150)
        edge_density = np.sum(edges > 0) / edges.size
        
        # Texture features (using LBP-like approach)
        texture = cv2.Laplacian(gray, cv2.CV_64F).var()
        
        # Color features
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        color_hist = cv2.calcHist([hsv], [0, 1], None, [50, 60], [0, 180, 0, 256])
        
        return {
            'histogram': hist.flatten(),
            'edge_density': edge_density,
            'texture': texture,
            'color_hist': color_hist.flatten(),
            'mean_brightness': np.mean(gray)
        }
    
    def calculate_advanced_similarity(self, feat1, feat2):
        """🔬 Multi-dimensional similarity calculation"""
        # Histogram correlation
        hist_corr = cv2.compareHist(feat1['histogram'], feat2['histogram'], cv2.HISTCMP_CORREL)
        
        # Color histogram correlation
        color_corr = cv2.compareHist(feat1['color_hist'], feat2['color_hist'], cv2.HISTCMP_CORREL)
        
        # Edge density similarity
        edge_sim = 1 - abs(feat1['edge_density'] - feat2['edge_density'])
        
        # Texture similarity
        texture_sim = 1 - min(abs(feat1['texture'] - feat2['texture']) / max(feat1['texture'], feat2['texture'], 1), 1)
        
        # Brightness similarity
        bright_sim = 1 - abs(feat1['mean_brightness'] - feat2['mean_brightness']) / 255
        
        # Weighted combination
        similarity = (hist_corr * 0.3 + color_corr * 0.25 + edge_sim * 0.2 + 
                     texture_sim * 0.15 + bright_sim * 0.1)
        
        return similarity
    
    def process_slide(self, frame, slide_num, timestamp):
        """🎨 Process and enhance each slide"""
        slide_id = f"slide_{slide_num+1:03d}_{timestamp:.1f}s"
        
        # Save raw slide
        raw_path = self.output_dir / "raw" / f"{slide_id}.jpg"
        cv2.imwrite(str(raw_path), frame)
        
        # 🎭 Create enhanced version
        enhanced = self.enhance_slide(frame)
        processed_path = self.output_dir / "processed" / f"{slide_id}_enhanced.jpg"
        cv2.imwrite(str(processed_path), enhanced)
        
        # 🖼️ Create thumbnail with metadata overlay
        thumbnail = self.create_smart_thumbnail(frame, slide_num+1, timestamp)
        thumb_path = self.output_dir / "thumbnails" / f"{slide_id}_thumb.jpg"
        cv2.imwrite(str(thumb_path), thumbnail)
        
        # 📊 Analyze slide content
        analysis = self.analyze_slide_content(frame)
        
        slide_info = {
            'id': slide_id,
            'filename': f"{slide_id}.jpg",
            'timestamp': timestamp,
            'slide_number': slide_num + 1,
            'raw_path': str(raw_path),
            'processed_path': str(processed_path),
            'thumbnail_path': str(thumb_path),
            'analysis': analysis,
            'file_size': os.path.getsize(raw_path)
        }
        
        self.metadata['slides'].append(slide_info)
        return slide_info
    
    def enhance_slide(self, frame):
        """✨ AI-powered slide enhancement"""
        # Contrast enhancement
        lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
        l = clahe.apply(l)
        enhanced = cv2.merge([l, a, b])
        enhanced = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
        
        # Sharpening
        kernel = np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]])
        sharpened = cv2.filter2D(enhanced, -1, kernel)
        
        # Blend original and sharpened
        result = cv2.addWeighted(enhanced, 0.7, sharpened, 0.3, 0)
        
        return result
    
    def create_smart_thumbnail(self, frame, slide_num, timestamp):
        """🎨 Create thumbnail with smart overlay"""
        # Resize to thumbnail
        thumb = cv2.resize(frame, (320, 240))
        
        # Add stylish overlay
        overlay = thumb.copy()
        cv2.rectangle(overlay, (0, 200), (320, 240), (0, 0, 0), -1)
        thumb = cv2.addWeighted(thumb, 0.7, overlay, 0.3, 0)
        
        # Add text
        font = cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(thumb, f"Slide {slide_num}", (10, 220), font, 0.6, (255, 255, 255), 2)
        cv2.putText(thumb, f"{timestamp:.1f}s", (10, 235), font, 0.4, (200, 200, 200), 1)
        
        return thumb
    
    def analyze_slide_content(self, frame):
        """🔍 Analyze slide content characteristics"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Text detection (simple approach)
        edges = cv2.Canny(gray, 50, 150)
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Estimate text regions
        text_regions = 0
        for contour in contours:
            area = cv2.contourArea(contour)
            if 100 < area < 5000:  # Likely text size
                text_regions += 1
        
        # Color analysis
        colors = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        dominant_hue = np.bincount(colors[:,:,0].flatten()).argmax()
        
        # Complexity score
        complexity = len(contours) / 1000  # Normalized complexity
        
        return {
            'estimated_text_regions': text_regions,
            'dominant_hue': int(dominant_hue),
            'complexity_score': round(complexity, 3),
            'brightness': round(np.mean(gray), 1),
            'contrast': round(gray.std(), 1)
        }
    
    def create_slide_analytics(self, slides, scene_changes):
        """📊 Generate comprehensive analytics"""
        analytics = {
            'total_slides': len(slides),
            'avg_slide_duration': np.mean(np.diff(scene_changes + [scene_changes[-1] + 10])) if scene_changes else 0,
            'complexity_distribution': [s['analysis']['complexity_score'] for s in slides],
            'brightness_trend': [s['analysis']['brightness'] for s in slides],
            'slide_timeline': scene_changes
        }
        
        # Save analytics
        with open(self.output_dir / "analysis" / "analytics.json", 'w') as f:
            json.dump(analytics, f, indent=2)
        
        # Create visualization
        self.create_analytics_plots(analytics)
        
        self.metadata['analytics'] = analytics
    
    def create_analytics_plots(self, analytics):
        """📈 Create beautiful analytics visualizations"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle('🎯 Slide Analytics Dashboard', fontsize=16, fontweight='bold')
        
        # Complexity distribution
        ax1.hist(analytics['complexity_distribution'], bins=10, alpha=0.7, color='skyblue')
        ax1.set_title('📊 Slide Complexity Distribution')
        ax1.set_xlabel('Complexity Score')
        ax1.set_ylabel('Number of Slides')
        
        # Brightness trend
        ax2.plot(analytics['brightness_trend'], marker='o', color='orange', linewidth=2)
        ax2.set_title('💡 Brightness Trend Across Slides')
        ax2.set_xlabel('Slide Number')
        ax2.set_ylabel('Average Brightness')
        
        # Timeline
        ax3.scatter(range(len(analytics['slide_timeline'])), analytics['slide_timeline'], 
                   c='green', alpha=0.6, s=50)
        ax3.set_title('⏰ Slide Timeline')
        ax3.set_xlabel('Slide Number')
        ax3.set_ylabel('Timestamp (seconds)')
        
        # Summary stats
        ax4.axis('off')
        stats_text = f"""
        📋 Summary Statistics
        
        Total Slides: {analytics['total_slides']}
        Avg Duration: {analytics['avg_slide_duration']:.1f}s
        Max Complexity: {max(analytics['complexity_distribution']):.3f}
        Min Complexity: {min(analytics['complexity_distribution']):.3f}
        Avg Brightness: {np.mean(analytics['brightness_trend']):.1f}
        """
        ax4.text(0.1, 0.5, stats_text, fontsize=12, verticalalignment='center')
        
        plt.tight_layout()
        plt.savefig(self.output_dir / "analysis" / "analytics_dashboard.png", dpi=300, bbox_inches='tight')
        plt.close()
    
    def generate_interactive_viewer(self, slides):
        """🌐 Create interactive HTML viewer"""
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>🎯 Interactive Slide Viewer</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }}
                .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 20px; border-radius: 15px; }}
                .slide-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 20px; }}
                .slide-card {{ border: 1px solid #ddd; border-radius: 10px; padding: 15px; background: #f9f9f9; }}
                .slide-img {{ width: 100%; height: 200px; object-fit: cover; border-radius: 8px; }}
                .slide-info {{ margin-top: 10px; }}
                .timestamp {{ color: #666; font-size: 0.9em; }}
                .analysis {{ background: #e8f4fd; padding: 8px; border-radius: 5px; margin-top: 8px; }}
                h1 {{ text-align: center; color: #333; }}
                .stats {{ background: #f0f8ff; padding: 15px; border-radius: 10px; margin-bottom: 20px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>🎯 Vision Transformers Slides - Interactive Viewer</h1>
                
                <div class="stats">
                    <h3>📊 Extraction Summary</h3>
                    <p><strong>Total Slides:</strong> {len(slides)}</p>
                    <p><strong>Extraction Time:</strong> {self.metadata['extraction_time']}</p>
                    <p><strong>Video:</strong> {os.path.basename(self.video_path)}</p>
                </div>
                
                <div class="slide-grid">
        """
        
        for slide in slides:
            html_content += f"""
                    <div class="slide-card">
                        <img src="../thumbnails/{os.path.basename(slide['thumbnail_path'])}" 
                             alt="Slide {slide['slide_number']}" class="slide-img">
                        <div class="slide-info">
                            <h4>Slide {slide['slide_number']}</h4>
                            <p class="timestamp">⏰ {slide['timestamp']:.1f}s</p>
                            <div class="analysis">
                                <strong>📈 Analysis:</strong><br>
                                Complexity: {slide['analysis']['complexity_score']}<br>
                                Brightness: {slide['analysis']['brightness']}<br>
                                Text Regions: {slide['analysis']['estimated_text_regions']}
                            </div>
                        </div>
                    </div>
            """
        
        html_content += """
                </div>
            </div>
        </body>
        </html>
        """
        
        with open(self.output_dir / "interactive" / "viewer.html", 'w') as f:
            f.write(html_content)
    
    def create_slide_summary(self):
        """📋 Create comprehensive summary"""
        summary = {
            "title": "🎯 Vision Transformers Slide Extraction Report",
            "metadata": self.metadata,
            "extraction_method": "AI-Powered Multi-Feature Analysis",
            "features": [
                "🧠 Advanced similarity detection",
                "✨ Automatic slide enhancement",
                "🎨 Smart thumbnail generation",
                "📊 Content analysis and metrics",
                "🌐 Interactive HTML viewer",
                "📈 Analytics dashboard"
            ]
        }
        
        # Save metadata
        with open(self.output_dir / "extraction_report.json", 'w') as f:
            json.dump(summary, f, indent=2)
        
        # Create README
        readme_content = f"""
# 🚀 Vision Transformers Slides - AI Extraction Report

## 📊 Extraction Summary
- **Total Slides Extracted:** {len(self.metadata['slides'])}
- **Extraction Method:** AI-Powered Multi-Feature Analysis
- **Source Video:** Vision Transformers Explained | The ViT Paper
- **Processing Time:** {self.metadata['extraction_time']}

## 📁 Directory Structure
```
SLIDES_v2/
├── raw/           # Original extracted slides
├── processed/     # AI-enhanced slides
├── thumbnails/    # Smart thumbnails with metadata
├── analysis/      # Analytics and visualizations
├── interactive/   # HTML viewer
└── extraction_report.json
```

## 🎯 Innovative Features
- 🧠 **Multi-dimensional similarity detection** using histogram, edge, texture, and color analysis
- ✨ **Automatic slide enhancement** with contrast and sharpening
- 🎨 **Smart thumbnails** with embedded metadata
- 📊 **Content analysis** including complexity scoring and text region detection
- 🌐 **Interactive HTML viewer** for easy browsing
- 📈 **Analytics dashboard** with visualizations

## 🔍 Analysis Metrics
Each slide includes:
- Complexity score (based on edge density and contours)
- Brightness and contrast measurements
- Estimated text region count
- Dominant color analysis
- File size and processing metadata

## 🌐 Interactive Viewer
Open `interactive/viewer.html` in your browser for a beautiful slide browsing experience!

## 📈 Analytics
Check `analysis/analytics_dashboard.png` for visual insights into slide characteristics and trends.
        """
        
        with open(self.output_dir / "README.md", 'w') as f:
            f.write(readme_content)

if __name__ == "__main__":
    video_file = "downloads/Vision Transformers Explained | The ViT Paper.mp4"
    
    print("🚀 INNOVATIVE SLIDE EXTRACTOR v2.0")
    print("=" * 50)
    
    if os.path.exists(video_file):
        extractor = InnovativeSlideExtractor(video_file)
        slides = extractor.extract_with_ai_analysis()
        
        print(f"\n🎉 MISSION ACCOMPLISHED!")
        print(f"✨ {len(slides)} slides extracted with full AI analysis")
        print(f"📁 Check SLIDES_v2/ directory for all outputs")
        print(f"🌐 Open SLIDES_v2/interactive/viewer.html for interactive viewing!")
    else:
        print(f"❌ Video file not found: {video_file}")
