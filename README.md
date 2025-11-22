# 🎬 YouTube Slides to PDF

**Automatically extract presentation slides from YouTube videos and convert them to PDF**

Transform any YouTube presentation video into a clean, organized PDF of slides with just one command. Perfect for students, researchers, and professionals who want to study presentation content offline.

## ✨ Features

- 🎯 **Smart Slide Detection** - Automatically identifies unique slides using computer vision
- 📄 **PDF Generation** - Creates clean, multi-page PDFs from extracted slides  
- 🚀 **One Command** - Simple command-line interface
- 🔍 **Duplicate Removal** - Eliminates redundant frames and transitions
- ⚡ **Fast Processing** - Efficient sampling and similarity detection
- 📊 **Progress Tracking** - Real-time extraction progress

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/youtube-slides-to-pdf.git
cd youtube-slides-to-pdf

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

```bash
# Extract slides from any YouTube presentation
python youtube_slides_to_pdf.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Example

```bash
# Real example - MoCo paper presentation
python youtube_slides_to_pdf.py "https://www.youtube.com/watch?v=4VVGtYPM8JE"
```

**Output:**
```
🎬 YouTube Slides to PDF Converter
========================================
📥 Downloading video from: https://www.youtube.com/watch?v=4VVGtYPM8JE
✅ Downloaded: Momentum Contrast for Unsupervised Visual Representation Learning
🎬 Extracting slides from video...
📊 Video: 292.5s, 30.0 FPS
  ✅ Slide 1 at 0.0s
  ✅ Slide 2 at 14.0s
  ✅ Slide 3 at 20.0s
  ...
🎯 Extracted 26 unique slides
📄 Creating PDF...
✅ PDF created: output/slides/Momentum_Contrast_for_Unsupervised_Visual_slides.pdf

🎉 SUCCESS!
📊 Extracted 26 slides
📄 PDF: output/slides/Momentum_Contrast_for_Unsupervised_Visual_slides.pdf
```

## 📋 Sample Results

| Video | Slides Extracted | PDF Sample |
|-------|------------------|------------|
| [MoCo Paper Presentation](https://www.youtube.com/watch?v=4VVGtYPM8JE) | 26 slides | [📄 MoCo_Slides_Sample.pdf](samples/MoCo_Slides_Sample.pdf) |
| [Vision Transformers Explained](https://www.youtube.com/watch?v=NetSJM590Lo) | 59 slides | Available in samples/ |
| [VGGT Paper Presentation](https://www.youtube.com/watch?v=eoN6VTDZi5g) | 49 slides | Available in samples/ |

## ⚙️ Advanced Options

```bash
# Custom output directory
python youtube_slides_to_pdf.py "VIDEO_URL" -o my_slides

# Adjust similarity threshold (0.9-0.99, higher = more strict)
python youtube_slides_to_pdf.py "VIDEO_URL" -s 0.98

# Change sampling interval (1-5 seconds)
python youtube_slides_to_pdf.py "VIDEO_URL" -i 3

# Full example with all options
python youtube_slides_to_pdf.py "VIDEO_URL" -o research_papers -s 0.97 -i 2
```

### Parameters Explained

- **`-o, --output`**: Output directory (default: `output`)
- **`-s, --similarity`**: Similarity threshold for duplicate detection (default: `0.95`)
  - Higher values (0.98-0.99) = more strict, fewer slides
  - Lower values (0.90-0.95) = more permissive, more slides
- **`-i, --interval`**: Sampling interval in seconds (default: `2`)
  - Lower values (1s) = more thorough but slower
  - Higher values (3-5s) = faster but might miss quick slides

## 🎯 How It Works

1. **Download**: Uses `yt-dlp` to download the YouTube video
2. **Sample**: Extracts frames every N seconds (configurable)
3. **Compare**: Uses OpenCV template matching to detect similar frames
4. **Filter**: Removes duplicates using similarity threshold and hash comparison
5. **Generate**: Converts unique slides to a multi-page PDF using Pillow

## 📁 Output Structure

```
output/
├── slides/
│   ├── slide_001_0.0s.jpg
│   ├── slide_002_14.0s.jpg
│   ├── slide_003_20.0s.jpg
│   └── ...
└── Video_Title_slides.pdf
```

## 🔧 Requirements

- Python 3.7+
- OpenCV (cv2)
- Pillow (PIL)
- yt-dlp
- NumPy

## 💡 Tips for Best Results

### ✅ Works Best With:
- Academic presentations and lectures
- Conference talks with clear slide transitions
- Tutorial videos with distinct slides
- Webinars and online courses

### ⚠️ May Need Adjustment For:
- Videos with animations (try higher similarity threshold)
- Fast-paced presentations (try lower sampling interval)
- Low-quality videos (try lower similarity threshold)

### 🎯 Optimization Tips:
- For **animation-heavy** presentations: use `-s 0.98`
- For **fast presentations**: use `-i 1`
- For **long videos**: use `-i 3` to speed up processing
- For **high-quality** results: use `-s 0.97 -i 1`

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup

```bash
git clone https://github.com/yourusername/youtube-slides-to-pdf.git
cd youtube-slides-to-pdf
pip install -r requirements.txt
```

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [OpenCV](https://opencv.org/) for computer vision
- Uses [yt-dlp](https://github.com/yt-dlp/yt-dlp) for YouTube downloading
- PDF generation with [Pillow](https://pillow.readthedocs.io/)

## 📞 Support

- 🐛 **Issues**: [GitHub Issues](https://github.com/yourusername/youtube-slides-to-pdf/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/yourusername/youtube-slides-to-pdf/discussions)
- 📧 **Email**: your.email@example.com

---

**⭐ If this tool helped you, please give it a star on GitHub!**
