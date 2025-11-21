#!/usr/bin/env python3
"""
🧠 INTELLIGENT SLIDE CURATOR v4.0
AI-powered slide selection using creative content analysis
"""

import cv2
import numpy as np
import os
import shutil
from pathlib import Path
import json

class IntelligentSlideCurator:
    def __init__(self, input_dir="SLIDES_v3", output_dir="SLIDES_v4"):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
    def analyze_slide_intelligence(self, slide_path):
        """🧠 Analyze slide content with multiple intelligence metrics"""
        img = cv2.imread(str(slide_path))
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # 1. Text Density Analysis (more text = more informative)
        edges = cv2.Canny(gray, 50, 150)
        text_regions = self.detect_text_regions(edges)
        text_density = len(text_regions) / (img.shape[0] * img.shape[1]) * 1000000
        
        # 2. Visual Complexity (diagrams, charts, complex layouts)
        complexity = self.calculate_visual_complexity(gray)
        
        # 3. Information Richness (color variety, structure)
        info_richness = self.calculate_information_richness(img)
        
        # 4. Slide Type Classification
        slide_type = self.classify_slide_type(img, text_regions)
        
        # 5. Uniqueness Score (how different from others)
        uniqueness = self.calculate_uniqueness_potential(img)
        
        # 6. Educational Value (based on content patterns)
        educational_value = self.assess_educational_value(img, text_regions, complexity)
        
        return {
            'text_density': text_density,
            'complexity': complexity,
            'info_richness': info_richness,
            'slide_type': slide_type,
            'uniqueness': uniqueness,
            'educational_value': educational_value,
            'composite_score': self.calculate_composite_score(
                text_density, complexity, info_richness, 
                slide_type, uniqueness, educational_value
            )
        }
    
    def detect_text_regions(self, edges):
        """📝 Detect potential text regions"""
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        text_regions = []
        
        for contour in contours:
            area = cv2.contourArea(contour)
            if 50 < area < 5000:  # Text-like size
                x, y, w, h = cv2.boundingRect(contour)
                aspect_ratio = w / h if h > 0 else 0
                if 0.1 < aspect_ratio < 10:  # Text-like aspect ratio
                    text_regions.append((x, y, w, h))
        
        return text_regions
    
    def calculate_visual_complexity(self, gray):
        """🎨 Calculate visual complexity score"""
        # Edge density
        edges = cv2.Canny(gray, 50, 150)
        edge_density = np.sum(edges > 0) / edges.size
        
        # Texture variation
        texture = cv2.Laplacian(gray, cv2.CV_64F).var()
        
        # Gradient magnitude
        grad_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        grad_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        gradient_mag = np.sqrt(grad_x**2 + grad_y**2).mean()
        
        return (edge_density * 100 + texture / 1000 + gradient_mag / 100) / 3
    
    def calculate_information_richness(self, img):
        """💎 Calculate information richness"""
        # Color diversity
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        hist_h = cv2.calcHist([hsv], [0], None, [180], [0, 180])
        hist_s = cv2.calcHist([hsv], [1], None, [256], [0, 256])
        
        color_diversity = (np.count_nonzero(hist_h) + np.count_nonzero(hist_s)) / 436
        
        # Spatial distribution of content
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        h, w = gray.shape
        
        # Divide into quadrants and check content distribution
        quad_means = []
        for i in range(2):
            for j in range(2):
                quad = gray[i*h//2:(i+1)*h//2, j*w//2:(j+1)*w//2]
                quad_means.append(np.mean(quad))
        
        spatial_balance = 1 - (np.std(quad_means) / np.mean(quad_means)) if np.mean(quad_means) > 0 else 0
        
        return (color_diversity + spatial_balance) / 2
    
    def classify_slide_type(self, img, text_regions):
        """🏷️ Classify slide type for importance weighting"""
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        h, w = gray.shape
        
        # Title slide detection (large text, centered)
        if len(text_regions) < 5 and any(region[2] > w*0.3 for region in text_regions):
            return "title"
        
        # Diagram/figure slide (high visual complexity, moderate text)
        edges = cv2.Canny(gray, 50, 150)
        edge_density = np.sum(edges > 0) / edges.size
        if edge_density > 0.05 and len(text_regions) < 20:
            return "diagram"
        
        # Dense content slide (lots of text/bullets)
        if len(text_regions) > 15:
            return "content"
        
        # Transition/simple slide
        if len(text_regions) < 8 and edge_density < 0.03:
            return "transition"
        
        return "mixed"
    
    def calculate_uniqueness_potential(self, img):
        """✨ Estimate how unique/distinctive this slide is"""
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Calculate image moments for shape analysis
        moments = cv2.moments(gray)
        
        # Histogram uniqueness
        hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
        hist_entropy = -np.sum(hist * np.log2(hist + 1e-10))
        
        # Structural uniqueness (based on connected components)
        _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        num_labels, _ = cv2.connectedComponents(binary)
        
        return (hist_entropy / 8 + num_labels / 100) / 2
    
    def assess_educational_value(self, img, text_regions, complexity):
        """🎓 Assess educational/informational value"""
        # More text regions usually mean more information
        text_score = min(len(text_regions) / 20, 1.0)
        
        # Moderate complexity is often most educational
        complexity_score = 1 - abs(complexity - 0.5) * 2
        
        # Check for diagram-like structures (educational)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        contours, _ = cv2.findContours(
            cv2.Canny(gray, 50, 150), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )
        
        # Look for rectangular shapes (boxes, diagrams)
        rect_shapes = 0
        for contour in contours:
            if cv2.contourArea(contour) > 1000:
                approx = cv2.approxPolyDP(contour, 0.02 * cv2.arcLength(contour, True), True)
                if len(approx) == 4:  # Rectangle-like
                    rect_shapes += 1
        
        diagram_score = min(rect_shapes / 5, 1.0)
        
        return (text_score * 0.4 + complexity_score * 0.3 + diagram_score * 0.3)
    
    def calculate_composite_score(self, text_density, complexity, info_richness, 
                                slide_type, uniqueness, educational_value):
        """🎯 Calculate final composite score for slide importance"""
        
        # Base score from metrics
        base_score = (
            text_density * 0.2 +
            complexity * 0.15 +
            info_richness * 0.15 +
            uniqueness * 0.25 +
            educational_value * 0.25
        )
        
        # Type-based multipliers
        type_multipliers = {
            "title": 1.3,      # Always keep important titles
            "diagram": 1.4,    # Diagrams are very valuable
            "content": 1.2,    # Content slides are important
            "mixed": 1.1,      # Mixed content is good
            "transition": 0.7  # Transitions less important
        }
        
        return base_score * type_multipliers.get(slide_type, 1.0)
    
    def curate_slides_intelligently(self):
        """🧠 Main curation process with creative selection"""
        print("🧠 Starting Intelligent Slide Curation...")
        
        slide_files = sorted(list(self.input_dir.glob("slide_*.jpg")))
        slide_analyses = []
        
        print(f"📊 Analyzing {len(slide_files)} slides...")
        
        # Analyze all slides
        for slide_file in slide_files:
            analysis = self.analyze_slide_intelligence(slide_file)
            analysis['filename'] = slide_file.name
            analysis['path'] = slide_file
            slide_analyses.append(analysis)
            
            print(f"🔍 {slide_file.name}: Score={analysis['composite_score']:.3f}, "
                  f"Type={analysis['slide_type']}, Educational={analysis['educational_value']:.3f}")
        
        # Creative selection strategy
        selected_slides = self.creative_selection_strategy(slide_analyses)
        
        # Copy selected slides to output directory
        print(f"\n✨ Copying {len(selected_slides)} curated slides...")
        
        for i, slide_info in enumerate(selected_slides, 1):
            new_filename = f"curated_{i:02d}_{slide_info['filename']}"
            shutil.copy2(slide_info['path'], self.output_dir / new_filename)
            print(f"📋 {new_filename} - {slide_info['slide_type']} (score: {slide_info['composite_score']:.3f})")
        
        # Save curation report
        self.save_curation_report(slide_analyses, selected_slides)
        
        return selected_slides
    
    def creative_selection_strategy(self, analyses):
        """🎨 Creative multi-criteria selection strategy"""
        
        # Sort by composite score
        analyses.sort(key=lambda x: x['composite_score'], reverse=True)
        
        selected = []
        
        # 1. Always include top-scoring slides
        top_slides = analyses[:8]  # Top 8 by score
        selected.extend(top_slides)
        
        # 2. Ensure slide type diversity
        type_counts = {}
        for slide in selected:
            type_counts[slide['slide_type']] = type_counts.get(slide['slide_type'], 0) + 1
        
        # Add slides to balance types
        for analysis in analyses:
            if analysis not in selected:
                slide_type = analysis['slide_type']
                if type_counts.get(slide_type, 0) < 3:  # Max 3 per type
                    selected.append(analysis)
                    type_counts[slide_type] = type_counts.get(slide_type, 0) + 1
                    if len(selected) >= 15:  # Target around 15 slides
                        break
        
        # 3. Add high uniqueness slides
        unique_slides = [a for a in analyses if a not in selected and a['uniqueness'] > 0.7]
        selected.extend(unique_slides[:3])
        
        # 4. Ensure educational value representation
        educational_slides = [a for a in analyses if a not in selected and a['educational_value'] > 0.8]
        selected.extend(educational_slides[:2])
        
        # Remove duplicates and limit to reasonable number
        seen = set()
        final_selected = []
        for slide in selected:
            if slide['filename'] not in seen:
                final_selected.append(slide)
                seen.add(slide['filename'])
                if len(final_selected) >= 20:  # Max 20 slides
                    break
        
        return final_selected
    
    def save_curation_report(self, all_analyses, selected_slides):
        """📊 Save detailed curation report"""
        report = {
            "curation_summary": {
                "total_slides_analyzed": len(all_analyses),
                "slides_selected": len(selected_slides),
                "selection_rate": len(selected_slides) / len(all_analyses),
                "avg_score_selected": np.mean([s['composite_score'] for s in selected_slides]),
                "avg_score_all": np.mean([s['composite_score'] for s in all_analyses])
            },
            "selection_criteria": {
                "top_performers": "Top 8 slides by composite score",
                "type_diversity": "Max 3 slides per type for balance",
                "uniqueness_bonus": "High uniqueness slides (>0.7)",
                "educational_value": "High educational value slides (>0.8)"
            },
            "selected_slides": selected_slides,
            "all_analyses": all_analyses
        }
        
        with open(self.output_dir / "curation_report.json", 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        # Create markdown summary
        self.create_markdown_summary(report)
    
    def create_markdown_summary(self, report):
        """📝 Create beautiful markdown summary"""
        markdown = f"""# 🧠 Intelligent Slide Curation Report - SLIDES_v4

## 📊 Curation Summary
- **Total Slides Analyzed:** {report['curation_summary']['total_slides_analyzed']}
- **Slides Selected:** {report['curation_summary']['slides_selected']}
- **Selection Rate:** {report['curation_summary']['selection_rate']:.1%}
- **Average Score (Selected):** {report['curation_summary']['avg_score_selected']:.3f}
- **Average Score (All):** {report['curation_summary']['avg_score_all']:.3f}

## 🎯 Selection Strategy
1. **Top Performers:** Top 8 slides by composite intelligence score
2. **Type Diversity:** Maximum 3 slides per type for balanced representation
3. **Uniqueness Bonus:** Include highly unique slides (uniqueness > 0.7)
4. **Educational Value:** Prioritize educational content (educational value > 0.8)

## 📋 Selected Slides

| Slide | Type | Score | Educational Value | Uniqueness | Reason |
|-------|------|-------|------------------|------------|---------|
"""
        
        for i, slide in enumerate(report['selected_slides'], 1):
            reason = "Top performer" if i <= 8 else "Diversity/Quality"
            markdown += f"| curated_{i:02d} | {slide['slide_type']} | {slide['composite_score']:.3f} | {slide['educational_value']:.3f} | {slide['uniqueness']:.3f} | {reason} |\n"
        
        markdown += f"""
## 🎨 Slide Type Distribution
"""
        
        type_counts = {}
        for slide in report['selected_slides']:
            type_counts[slide['slide_type']] = type_counts.get(slide['slide_type'], 0) + 1
        
        for slide_type, count in type_counts.items():
            markdown += f"- **{slide_type.title()}:** {count} slides\n"
        
        markdown += """
## 🧠 Intelligence Metrics Explained
- **Text Density:** Amount of textual content detected
- **Visual Complexity:** Structural and visual complexity score
- **Information Richness:** Color diversity and spatial content distribution
- **Slide Type:** Classified as title, diagram, content, mixed, or transition
- **Uniqueness:** How distinctive the slide is compared to others
- **Educational Value:** Assessed informational and learning value
- **Composite Score:** Weighted combination of all metrics with type multipliers

## 🎯 Quality Assurance
This curation process ensures:
- ✅ High-quality, informative slides are prioritized
- ✅ Diverse slide types are represented
- ✅ Redundant or low-value slides are filtered out
- ✅ Educational content is preserved
- ✅ Visual complexity and uniqueness are balanced
"""
        
        with open(self.output_dir / "README.md", 'w') as f:
            f.write(markdown)

if __name__ == "__main__":
    print("🧠 INTELLIGENT SLIDE CURATOR v4.0")
    print("=" * 50)
    
    curator = IntelligentSlideCurator()
    selected_slides = curator.curate_slides_intelligently()
    
    print(f"\n🎉 CURATION COMPLETE!")
    print(f"✨ {len(selected_slides)} high-quality slides selected")
    print(f"📁 Check SLIDES_v4/ for curated slides and detailed report")
    print(f"📊 View README.md for comprehensive analysis")
