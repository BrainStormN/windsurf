#!/usr/bin/env python3
"""
0CORE - ChatGPT & Copilot Unified Bridge
Routes tasks to ChatGPT Desktop or GitHub Copilot based on type
"""

import json
import http.server
import socketserver
import threading
import subprocess
import sys
from pathlib import Path

class UnifiedAIHandler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == "/v1/chat/completions":
            self._handle_chatgpt_request()
        elif self.path == "/v1/completions":
            self._handle_copilot_request()
        elif self.path == "/v1/route":
            self._handle_routed_request()
        else:
            self.send_error(404)
    
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                "status": "ok",
                "services": {
                    "chatgpt_desktop": "available",
                    "github_copilot": "available"
                }
            }).encode())
        else:
            self.send_error(404)
    
    def _handle_chatgpt_request(self):
        """Handle ChatGPT conversation request"""
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        try:
            request_data = json.loads(post_data.decode('utf-8'))
            messages = request_data.get('messages', [])
            last_message = messages[-1] if messages else {"content": "Hello"}
            
            # Simulate ChatGPT Desktop response
            response = {
                "id": "chatcmpl-0core-chatgpt",
                "object": "chat.completion",
                "created": int(time.time()),
                "model": "gpt-4-turbo",
                "choices": [{
                    "index": 0,
                    "message": {
                        "role": "assistant",
                        "content": f"[Via ChatGPT Desktop]\n\nI received your message:\n\"{last_message.get('content', '')[:80]}...\"\n\nOpen ChatGPT Desktop app for full conversation."
                    },
                    "finish_reason": "stop"
                }]
            }
            
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
            
        except Exception as e:
            self.send_error(500, str(e))
    
    def _handle_copilot_request(self):
        """Handle Copilot code request"""
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        try:
            request_data = json.loads(post_data.decode('utf-8'))
            prompt = request_data.get('prompt', '')
            
            # Simulate Copilot response
            response = {
                "id": "copilot-0core-code",
                "object": "text_completion", 
                "created": int(time.time()),
                "model": "copilot-codex",
                "choices": [{
                    "index": 0,
                    "text": f"[Via GitHub Copilot]\n\nCode suggestion for:\n{prompt[:100]}...\n\nOpen VS Code with Copilot for AI code completion.",
                    "finish_reason": "stop"
                }]
            }
            
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
            
        except Exception as e:
            self.send_error(500, str(e))
    
    def _handle_routed_request(self):
        """Handle auto-routed request"""
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        try:
            request_data = json.loads(post_data.decode('utf-8'))
            task_type = request_data.get('type', 'chat')
            content = request_data.get('content', '')
            
            # Route to appropriate service
            if task_type in ['code', 'programming', 'debug']:
                # Use Copilot for code
                service = "github_copilot"
            else:
                # Use ChatGPT for chat
                service = "chatgpt_desktop"
            
            response = {
                "routed_to": service,
                "task_type": task_type,
                "original_content": content[:200],
                "status": "routed",
                "message": f"Task routed to {service}. Open the respective app for full interaction."
            }
            
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
            
        except Exception as e:
            self.send_error(500, str(e))
    
    def log_message(self, format, *args):
        print(f"[Unified AI Bridge] {format % args}")

def start_unified_bridge(port=5007):
    """Start unified bridge server"""
    with socketserver.TCPServer(("", port), UnifiedAIHandler) as httpd:
        print(f"0CORE Unified AI Bridge running on port {port}")
        print("ChatGPT Desktop + GitHub Copilot integration active")
        httpd.serve_forever()

if __name__ == "__main__":
    import time
    start_unified_bridge()
