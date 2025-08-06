#!/usr/bin/env python3
"""
Simple launcher script for the Restaurant Recommendation Web App
"""

import subprocess
import sys
import os
import webbrowser
import time
import threading

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("[SUCCESS] Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Error installing requirements: {e}")
        return False

def open_browser():
    """Open the web browser after a short delay"""
    time.sleep(3)  # Wait for Streamlit to start
    webbrowser.open('http://localhost:8501')

def run_streamlit_app():
    """Run the Streamlit web application"""
    print("Starting the Restaurant Recommendation Web App...")
    print("[WEB] The app will automatically open in your default web browser")
    print("[URL] http://localhost:8501")
    print("[STOP] Press Ctrl+C to stop the server")
    print("-" * 50)
    
    # Start browser opening in a separate thread
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "web_app.py", "--server.headless", "true"])
    except KeyboardInterrupt:
        print("\n[STOP] Web app stopped. Thank you for using the Restaurant Recommendation System!")
    except Exception as e:
        print(f"[ERROR] Error running the web app: {e}")

def main():
    """Main launcher function"""
    print("Restaurant Recommendation System - Web App Launcher")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists("web_app.py"):
        print("[ERROR] web_app.py not found in current directory")
        print("Please run this script from the Restaurant Recommendation system directory")
        return
    
    # Run the web application directly
    print("[INFO] Starting web application...")
    run_streamlit_app()

if __name__ == "__main__":
    main()
