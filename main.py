#!/usr/bin/env python3
"""
Restaurant Recommendation System - Main Launcher
=================================================

This is the main entry point for the Restaurant Recommendation System.
It provides options to run the web interface, command-line demo, or interactive console.

Author: Restaurant Recommendation System Team
Version: 1.0
"""

import subprocess
import sys
import os
import webbrowser
import time
import threading
from pathlib import Path

def print_banner():
    """Print the application banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║        🍽️  RESTAURANT RECOMMENDATION SYSTEM  🍽️             ║
    ║                                                              ║
    ║        AI-Powered Restaurant Discovery Platform              ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def check_requirements():
    """Check if all required packages are installed"""
    print("🔍 Checking system requirements...")
    
    required_packages = [
        ('pandas', 'pandas'),
        ('numpy', 'numpy'), 
        ('scikit-learn', 'sklearn'),
        ('streamlit', 'streamlit'),
        ('plotly', 'plotly')
    ]
    
    missing_packages = []
    
    for display_name, import_name in required_packages:
        try:
            __import__(import_name)
            print(f"   ✅ {display_name}")
        except ImportError:
            missing_packages.append(display_name)
            print(f"   ❌ {display_name} (missing)")
    
    if missing_packages:
        print(f"\n⚠️  Missing packages detected: {', '.join(missing_packages)}")
        install = input("Would you like to install missing packages? (y/n): ").lower().strip()
        
        if install == 'y':
            return install_requirements()
        else:
            print("❌ Cannot proceed without required packages.")
            return False
    else:
        print("✅ All requirements satisfied!")
        return True

def install_requirements():
    """Install required packages from requirements.txt"""
    print("\n📦 Installing required packages...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False

def open_browser_delayed():
    """Open the web browser after a short delay"""
    time.sleep(4)  # Wait for Streamlit to fully start
    try:
        webbrowser.open('http://localhost:8501')
        print("🌐 Web browser opened automatically!")
    except Exception as e:
        print(f"⚠️  Could not open browser automatically: {e}")
        print("📱 Please manually open: http://localhost:8501")

def run_web_app():
    """Launch the Streamlit web application"""
    print("\n🚀 Launching Restaurant Recommendation Web App...")
    print("=" * 60)
    print("🌐 Web Interface Features:")
    print("   • Interactive recommendation engine")
    print("   • Real-time analytics dashboard")
    print("   • Data exploration tools")
    print("   • Export recommendations to CSV")
    print("   • Responsive design for all devices")
    print("=" * 60)
    print("📱 The app will open automatically in your default browser")
    print("🔗 URL: http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 60)
    
    # Start browser opening in a separate thread
    browser_thread = threading.Thread(target=open_browser_delayed)
    browser_thread.daemon = True
    browser_thread.start()
    
    try:
        # Run Streamlit app
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "web_app.py",
            "--server.headless", "true",
            "--server.port", "8501",
            "--browser.gatherUsageStats", "false"
        ])
    except KeyboardInterrupt:
        print("\n\n🛑 Web app stopped. Thank you for using the Restaurant Recommendation System!")
    except Exception as e:
        print(f"\n❌ Error running the web app: {e}")
        print("💡 Try running: streamlit run web_app.py")

def run_demo():
    """Run the command-line demo"""
    print("\n🎯 Running Restaurant Recommendation System Demo...")
    print("=" * 60)
    try:
        subprocess.run([sys.executable, "demo.py"])
    except Exception as e:
        print(f"❌ Error running demo: {e}")

def run_interactive():
    """Run the interactive console version"""
    print("\n💬 Starting Interactive Restaurant Recommender...")
    print("=" * 60)
    try:
        subprocess.run([sys.executable, "interactive_recommender.py"])
    except Exception as e:
        print(f"❌ Error running interactive mode: {e}")

def show_project_info():
    """Display project information"""
    print("\n📋 Project Information")
    print("=" * 60)
    print("🏗️  Architecture: Content-Based Filtering")
    print("🧠 Algorithm: Cosine Similarity")
    print("📊 Features: Cuisine, Price, Location, Rating, Dietary Preferences")
    print("🎯 Recommendation Types: Personalized, Multi-criteria")
    print("📈 Evaluation: Quality Score, Similarity Score, Diversity Score")
    print("\n📁 Project Structure:")
    
    files_info = {
        "main.py": "Main launcher (this file)",
        "web_app.py": "Streamlit web interface",
        "restaurant_recommender.py": "Core recommendation engine",
        "demo.py": "Command-line demonstration",
        "interactive_recommender.py": "Interactive console interface",
        "requirements.txt": "Python dependencies",
        "Dataset .csv": "Restaurant dataset",
        "README.md": "Project documentation"
    }
    
    for file, description in files_info.items():
        status = "✅" if os.path.exists(file) else "❌"
        print(f"   {status} {file:<25} - {description}")

def show_menu():
    """Display the main menu"""
    menu = """
    ┌──────────────────────────────────────────────────────────────┐
    │                        MAIN MENU                             │
    ├──────────────────────────────────────────────────────────────┤
    │                                                              │
    │  1. 🌐 Launch Web App (Recommended)                          │
    │     Interactive web interface with visualizations           │
    │                                                              │
    │  2. 🎯 Run Demo                                              │
    │     Command-line demonstration with test scenarios          │
    │                                                              │
    │  3. 💬 Interactive Console                                   │
    │     Text-based interactive recommendation session           │
    │                                                              │
    │  4. 📋 Project Information                                   │
    │     View system architecture and file structure             │
    │                                                              │
    │  5. 🔧 Check Requirements                                    │
    │     Verify and install required packages                    │
    │                                                              │
    │  6. ❌ Exit                                                  │
    │                                                              │
    └──────────────────────────────────────────────────────────────┘
    """
    print(menu)

def main():
    """Main application entry point"""
    # Clear screen (works on both Windows and Unix)
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print_banner()
    
    # Check if we're in the right directory
    if not os.path.exists("web_app.py"):
        print("❌ Error: web_app.py not found in current directory")
        print("📁 Please run this script from the Restaurant Recommendation system directory")
        input("\nPress Enter to exit...")
        return
    
    # Initial requirements check
    if not check_requirements():
        input("\nPress Enter to exit...")
        return
    
    while True:
        show_menu()
        
        try:
            choice = input("🎯 Please select an option (1-6): ").strip()
            
            if choice == '1':
                run_web_app()
            elif choice == '2':
                run_demo()
            elif choice == '3':
                run_interactive()
            elif choice == '4':
                show_project_info()
            elif choice == '5':
                check_requirements()
            elif choice == '6':
                print("\n👋 Thank you for using the Restaurant Recommendation System!")
                print("🌟 We hope you discovered some amazing restaurants!")
                break
            else:
                print("❌ Invalid option. Please select 1-6.")
            
            if choice in ['2', '3', '4', '5']:
                input("\n⏸️  Press Enter to return to main menu...")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Thank you for using the Restaurant Recommendation System!")
            break
        except Exception as e:
            print(f"\n❌ An error occurred: {e}")
            input("⏸️  Press Enter to continue...")

if __name__ == "__main__":
    main()