#!/usr/bin/env python3
"""
0CORE AUTO-UPDATER
Pushes updates to localhost:8089/debug_launch_monitor
No more batch files - single source of truth
"""

import subprocess
import time
import json
import requests
from pathlib import Path
import threading

class CoreAutoUpdater:
    """Auto-updater for 0CORE components"""
    
    def __init__(self):
        self.workspace = Path(__file__).parent
        self.update_endpoint = "http://localhost:8089"
        self.version = "2.0.1"
        
    def push_update(self, update_type, data):
        """Push update to local server"""
        try:
            payload = {
                "type": update_type,
                "data": data,
                "timestamp": time.time(),
                "version": self.version
            }
            
            response = requests.post(
                f"{self.update_endpoint}/update",
                json=payload,
                timeout=5
            )
            
            return response.status_code == 200
            
        except:
            return False
    
    def update_debug_monitor(self, error_message=None, status=None):
        """Update debug monitor display"""
        data = {
            "error": error_message,
            "status": status,
            "monitor_file": str(self.workspace / "0CORE_Overnight_Monitor.py")
        }
        
        self.push_update("debug_monitor", data)
    
    def update_youtube_queue(self, total, processed, remaining, percentage):
        """Update YouTube processing queue"""
        data = {
            "total": total,
            "processed": processed,
            "remaining": remaining,
            "percentage": percentage
        }
        
        self.push_update("youtube_queue", data)
    
    def update_knowledge_scopes(self, scopes, categorized, pending):
        """Update knowledge categorization"""
        data = {
            "scopes": scopes,
            "categorized": categorized,
            "pending": pending
        }
        
        self.push_update("knowledge_scopes", data)
    
    def update_service_status(self, service_name, status, activity):
        """Update background service status"""
        data = {
            "service": service_name,
            "status": status,
            "activity": activity
        }
        
        self.push_update("service_status", data)
    
    def start_continuous_updates(self):
        """Start continuous update stream"""
        def update_loop():
            while True:
                # Simulate updates
                import random
                
                # YouTube updates
                total = 5
                processed = random.randint(1, 5)
                remaining = total - processed
                percentage = (processed / total * 100)
                self.update_youtube_queue(total, processed, remaining, percentage)
                
                # Service status updates
                services = ["Ollama", "OpenClaw", "N8N", "ComfyUI"]
                for service in services:
                    status = "Active" if random.random() > 0.3 else "Idle"
                    activity = "Processing requests" if status == "Active" else "No recent activity"
                    self.update_service_status(service, status, activity)
                
                time.sleep(3)  # Update every 3 seconds
        
        threading.Thread(target=update_loop, daemon=True).start()

def main():
    updater = CoreAutoUpdater()
    
    # Push initial update
    updater.update_debug_monitor(status="Updater connected")
    
    # Start continuous updates
    updater.start_continuous_updates()
    
    print("0CORE Auto-Updater running")
    print(f"Pushing updates to: {updater.update_endpoint}")
    print("Press Ctrl+C to stop")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nUpdater stopped")

if __name__ == "__main__":
    main()
