#!/usr/bin/env python3
"""
Startup script for AI Video Streaming Agent
"""

import subprocess
import sys
import os
import time

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = ['flask', 'flask_socketio', 'openai']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing packages: {', '.join(missing_packages)}")
        print("Installing dependencies...")
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
    else:
        print("✅ All dependencies are installed")

def start_application():
    """Start the Flask application"""
    print("🚀 Starting AI Video Streaming Agent...")
    print("📡 Server will be available at: http://localhost:6005")
    print("🔧 Press Ctrl+C to stop the server")
    print("=" * 60)
    
    try:
        # Import and run the app
        from app import app, socketio
        socketio.run(app, debug=False, host='0.0.0.0', port=6005, allow_unsafe_werkzeug=True)
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        print("🔧 Trying alternative startup method...")
        try:
            from app import app
            app.run(debug=False, host='0.0.0.0', port=6005)
        except Exception as e2:
            print(f"❌ Alternative startup failed: {e2}")

if __name__ == "__main__":
    print("🎬 AI Video Streaming Agent - Startup")
    print("=" * 60)
    
    # Check dependencies
    check_dependencies()
    
    # Start application
    start_application()
