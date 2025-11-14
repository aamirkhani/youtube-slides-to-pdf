# AI Video Streaming Agent

A professional Flask-based web application for AI-powered video streaming with real-time chat assistance.

## Features

### 🎬 **Three-Panel Professional Interface**
- **Left Panel**: Hierarchical stream source selection
- **Center Panel**: Live streaming display with real-time metrics
- **Right Panel**: AI-powered chat assistant

### 🚀 **Core Functionality**
- **Video Streaming**: Real-time test data streaming simulation
- **AI Chat**: OpenAI GPT-powered assistant for streaming help
- **Stream Management**: Start/stop streaming with source selection
- **Real-time Metrics**: FPS, resolution, bitrate, AI analysis data
- **WebSocket Communication**: Live updates via Socket.IO

### 🎨 **Professional Design**
- Modern gradient backgrounds
- Glass morphism effects
- Responsive three-column layout
- Smooth animations and transitions
- Professional color scheme

## Installation

### Prerequisites
- Python 3.7+
- pip package manager

### Quick Start

1. **Clone/Navigate to the directory**
   ```bash
   cd /path/to/YoutubeDownloader_3rdparty_r5
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the application**
   ```bash
   python3 start_app.py
   ```

4. **Access the application**
   - Open your browser to: `http://localhost:6005`

## Usage

### Stream Sources
The left panel contains a hierarchical tree of streaming sources:

- **Video Sources**
  - YouTube (Trending, Educational, Entertainment)
  - Live Streams (News, Sports, Gaming)

- **AI Processing**
  - Video Analysis (Object Detection, Face Recognition, Scene Analysis)
  - Audio Processing (Speech Recognition, Music Analysis, Sound Classification)

- **Output Streams**
  - Real-time (WebRTC, WebSocket, HTTP)
  - Recorded (Local Storage, Cloud Storage, CDN)

### Streaming Process
1. **Select Source**: Click on any item in the left panel tree
2. **Start Stream**: Click the "Start" button in the center panel
3. **Monitor**: Watch real-time metrics and AI analysis data
4. **Stop Stream**: Click the "Stop" button when finished

### AI Chat Assistant
- Ask questions about streaming, video processing, or technical topics
- Get real-time responses from the AI assistant
- Contextual help for the streaming application

## Technical Details

### Architecture
- **Backend**: Flask with Socket.IO for real-time communication
- **Frontend**: Vanilla JavaScript with WebSocket integration
- **AI Integration**: OpenAI GPT-3.5-turbo for chat functionality
- **Styling**: Modern CSS with glass morphism and gradients

### API Endpoints
- `GET /`: Main application interface
- `POST /api/chat`: AI chat functionality
- `GET /api/streaming_items`: Get hierarchical stream sources
- **WebSocket Events**:
  - `start_stream`: Begin streaming
  - `stop_stream`: End streaming
  - `stream_data`: Real-time stream data
  - `stream_status`: Stream status updates

### File Structure
```
├── app.py                 # Main Flask application
├── start_app.py          # Startup script
├── requirements.txt      # Python dependencies
├── templates/
│   └── index.html       # Main HTML template
├── static/
│   ├── css/
│   │   └── style.css    # Professional styling
│   └── js/
│       └── app.js       # Frontend JavaScript
└── README.md            # This file
```

## Configuration

### OpenAI API Key
The application includes an OpenAI API key for chat functionality. For production use:
1. Replace the API key in `app.py`
2. Consider using environment variables for security

### Streaming Sources
Modify the `streaming_items` dictionary in `app.py` to customize available stream sources.

### Styling
Customize the appearance by modifying `static/css/style.css`.

## Development

### Adding New Features
1. **Backend**: Add routes and Socket.IO handlers in `app.py`
2. **Frontend**: Extend functionality in `static/js/app.js`
3. **Styling**: Update `static/css/style.css`

### Testing
- The application includes test data streaming simulation
- Real-time metrics are generated for demonstration
- AI chat includes fallback responses for reliability

## Troubleshooting

### Common Issues
1. **Port 6005 in use**: Change the port in `app.py` and `start_app.py`
2. **Dependencies missing**: Run `pip install -r requirements.txt`
3. **OpenAI API errors**: Check API key and internet connection

### Browser Compatibility
- Modern browsers with WebSocket support
- Chrome, Firefox, Safari, Edge (latest versions)

## License

This project is for educational and demonstration purposes.

## Support

For technical questions, use the built-in AI chat assistant or refer to the Flask and Socket.IO documentation.
