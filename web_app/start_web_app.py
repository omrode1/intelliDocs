#!/usr/bin/env python3
"""
Startup script for IntelliDocs Web Application
Runs both FastAPI backend and Streamlit frontend
"""

import subprocess
import time
import sys
import os
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = ['streamlit', 'fastapi', 'uvicorn', 'requests']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing required packages: {', '.join(missing_packages)}")
        print("Please install them using:")
        print(f"pip install {' '.join(missing_packages)}")
        return False
    
    return True

def start_fastapi():
    """Start the FastAPI backend server"""
    print("🚀 Starting FastAPI backend server...")
    
    # Change to web_app directory
    os.chdir(Path(__file__).parent)
    
    try:
        # Start FastAPI server in background
        process = subprocess.Popen([
            sys.executable, "api.py"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Wait a moment for server to start
        time.sleep(3)
        
        # Check if server is running
        try:
            import requests
            response = requests.get("http://localhost:8000/health", timeout=5)
            if response.status_code == 200:
                print("✅ FastAPI server started successfully on http://localhost:8000")
                return process
            else:
                print("❌ FastAPI server failed to start properly")
                return None
        except:
            print("❌ FastAPI server failed to start")
            return None
            
    except Exception as e:
        print(f"❌ Error starting FastAPI server: {e}")
        return None

def start_streamlit():
    """Start the Streamlit frontend"""
    print("🌐 Starting Streamlit frontend...")
    
    try:
        # Start Streamlit in background
        process = subprocess.Popen([
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.port", "8501",
            "--server.address", "localhost"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Wait a moment for app to start
        time.sleep(5)
        
        print("✅ Streamlit app started successfully on http://localhost:8501")
        return process
        
    except Exception as e:
        print(f"❌ Error starting Streamlit app: {e}")
        return None

def main():
    """Main startup function"""
    print("🎯 IntelliDocs Web Application Startup")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Start FastAPI backend
    api_process = start_fastapi()
    if not api_process:
        print("❌ Failed to start FastAPI backend. Exiting.")
        sys.exit(1)
    
    # Start Streamlit frontend
    streamlit_process = start_streamlit()
    if not streamlit_process:
        print("❌ Failed to start Streamlit frontend. Exiting.")
        api_process.terminate()
        sys.exit(1)
    
    print("\n🎉 IntelliDocs Web Application is running!")
    print("=" * 50)
    print("📱 Frontend: http://localhost:8501")
    print("🔧 Backend API: http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/docs")
    print("\n💡 Press Ctrl+C to stop both services")
    
    try:
        # Keep both processes running
        while True:
            time.sleep(1)
            
            # Check if processes are still running
            if api_process.poll() is not None:
                print("❌ FastAPI server stopped unexpectedly")
                break
                
            if streamlit_process.poll() is not None:
                print("❌ Streamlit app stopped unexpectedly")
                break
                
    except KeyboardInterrupt:
        print("\n🛑 Shutting down services...")
        
        # Terminate processes
        if api_process:
            api_process.terminate()
            print("✅ FastAPI server stopped")
            
        if streamlit_process:
            streamlit_process.terminate()
            print("✅ Streamlit app stopped")
            
        print("👋 Goodbye!")

if __name__ == "__main__":
    main()
