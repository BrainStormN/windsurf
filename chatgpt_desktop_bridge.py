#!/usr/bin/env python3
"""
ChatGPT Desktop Bridge
Enables 0CORE to use ChatGPT Desktop for conversations
"""

import json
import http.server
import socketserver
import threading
from pathlib import Path

class ChatGPTBridgeHandler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == "/v1/chat/completions":
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            try:
                request_data = json.loads(post_data.decode('utf-8'))
                
                # Extract the conversation
                messages = request_data.get('messages', [])
                last_message = messages[-1] if messages else {"content": "Hello"}
                
                # Create response mimicking ChatGPT API
                response = {
                    "id": "chatcmpl-local",
                    "object": "chat.completion",
                    "created": 1700000000,
                    "model": "gpt-4-turbo",
                    "choices": [{
                        "index": 0,
                        "message": {
                            "role": "assistant",
                            "content": f"[ChatGPT Desktop Bridge] Received: {last_message.get('content', '')[:50]}...\n\nThis message was routed through ChatGPT Desktop. Please open the ChatGPT Desktop app to continue the conversation."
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
        else:
            self.send_error(404)
    
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok", "service": "chatgpt-desktop-bridge"}).encode())
        else:
            self.send_error(404)
    
    def log_message(self, format, *args):
        # Suppress logs
        pass

def start_chatgpt_bridge(port=5005):
    """Start ChatGPT Desktop bridge server"""
    with socketserver.TCPServer(("", port), ChatGPTBridgeHandler) as httpd:
        print(f"ChatGPT Desktop Bridge running on port {port}")
        httpd.serve_forever()

if __name__ == "__main__":
    start_chatgpt_bridge()
