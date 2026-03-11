#!/usr/bin/env python3
"""
0CORE LAUNCHER - Simple Click to Start
"""

import webbrowser
import time
from pathlib import Path

def launch_0core():
    """Launch 0Core interfaces"""
    print("Launching 0CORE...")
    
    # Try OpenClaw first
    try:
        webbrowser.open("http://127.0.0.1:18789")
        print("OpenClaw Dashboard opened")
    except:
        print("OpenClaw not available")
    
    # Wait a moment then open backup
    time.sleep(2)
    
    backup_ui = Path(__file__).parent / "working_ui.html"
    if backup_ui.exists():
        webbrowser.open(f"file://{backup_ui}")
        print("Backup UI opened")
    
    print("0CORE is ready to help you organize your life!")

if __name__ == "__main__":
    launch_0core()
    input("Press Enter to exit...")