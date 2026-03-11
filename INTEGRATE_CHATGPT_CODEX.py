#!/usr/bin/env python3
"""
CHATGPT PREMIUM & CODEX LOCAL INTEGRATION
Connects local ChatGPT Premium and Codex models to 0CORE
"""

import json
import requests
import subprocess
import time
from pathlib import Path
from typing import Dict, List, Optional

class ChatGPTCodexIntegration:
    """Integration with locally installed ChatGPT Premium and Codex models"""
    
    def __init__(self):
        self.workspace = Path(__file__).parent
        self.config_file = self.workspace / "chatgpt_codex_config.json"
        
        # Default ports for local installations
        self.chatgpt_port = 5000  # Common local ChatGPT port
        self.codex_port = 5001   # Common local Codex port
        
        self.chatgpt_available = False
        self.codex_available = False
        
        self.load_or_create_config()
        self.detect_local_installations()
    
    def load_or_create_config(self):
        """Load or create configuration for ChatGPT/Codex"""
        if self.config_file.exists():
            with open(self.config_file, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = {
                "chatgpt_premium": {
                    "enabled": True,
                    "local_endpoint": "http://localhost:5000",
                    "model": "gpt-4-turbo-preview",
                    "api_key": "local_chatgpt_key",
                    "capabilities": [
                        "text_generation",
                        "code_analysis",
                        "document_processing",
                        "conversation",
                        "multi_turn_reasoning"
                    ]
                },
                "codex": {
                    "enabled": True,
                    "local_endpoint": "http://localhost:5001",
                    "model": "codex-latest",
                    "api_key": "local_codex_key",
                    "capabilities": [
                        "code_generation",
                        "code_completion",
                        "code_refactoring",
                        "bug_detection",
                        "documentation_generation",
                        "test_generation"
                    ]
                },
                "integration_settings": {
                    "auto_route_tasks": True,
                    "prefer_codex_for_code": True,
                    "prefer_chatgpt_for_text": True,
                    "enable_collaboration": True,
                    "fallback_to_ollama": True
                }
            }
            self.save_config()
    
    def save_config(self):
        """Save configuration to file"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def detect_local_installations(self):
        """Detect if ChatGPT Premium and Codex are running locally"""
        print("🔍 DETECTING LOCAL CHATGPT PREMIUM & CODEX")
        print("=" * 50)
        
        # Try to detect ChatGPT Premium
        try:
            response = requests.get(
                f"{self.config['chatgpt_premium']['local_endpoint']}/health",
                timeout=3
            )
            if response.status_code == 200:
                self.chatgpt_available = True
                print("✅ ChatGPT Premium detected (local)")
                print(f"   Endpoint: {self.config['chatgpt_premium']['local_endpoint']}")
            else:
                print("⚠️ ChatGPT Premium not responding on default port")
        except:
            print("⚠️ ChatGPT Premium not detected on port 5000")
            print("   Checking alternative ports...")
            self._scan_for_chatgpt()
        
        # Try to detect Codex
        try:
            response = requests.get(
                f"{self.config['codex']['local_endpoint']}/health",
                timeout=3
            )
            if response.status_code == 200:
                self.codex_available = True
                print("✅ Codex model detected (local)")
                print(f"   Endpoint: {self.config['codex']['local_endpoint']}")
            else:
                print("⚠️ Codex not responding on default port")
        except:
            print("⚠️ Codex not detected on port 5001")
            print("   Checking alternative ports...")
            self._scan_for_codex()
        
        # Auto-configure if found
        if self.chatgpt_available or self.codex_available:
            self._configure_integration()
    
    def _scan_for_chatgpt(self):
        """Scan for ChatGPT on alternative ports"""
        common_ports = [5000, 8080, 3000, 8000, 11435]
        
        for port in common_ports:
            try:
                response = requests.get(
                    f"http://localhost:{port}/health",
                    timeout=2
                )
                if response.status_code == 200:
                    self.config['chatgpt_premium']['local_endpoint'] = f"http://localhost:{port}"
                    self.chatgpt_available = True
                    print(f"✅ ChatGPT Premium found on port {port}")
                    self.save_config()
                    return
            except:
                continue
        
        print("❌ ChatGPT Premium not found on any scanned ports")
    
    def _scan_for_codex(self):
        """Scan for Codex on alternative ports"""
        common_ports = [5001, 8081, 3001, 8001, 11436]
        
        for port in common_ports:
            try:
                response = requests.get(
                    f"http://localhost:{port}/health",
                    timeout=2
                )
                if response.status_code == 200:
                    self.config['codex']['local_endpoint'] = f"http://localhost:{port}"
                    self.codex_available = True
                    print(f"✅ Codex found on port {port}")
                    self.save_config()
                    return
            except:
                continue
        
        print("❌ Codex not found on any scanned ports")
    
    def _configure_integration(self):
        """Configure integration with 0CORE"""
        print("\n🔗 CONFIGURING INTEGRATION WITH 0CORE")
        print("=" * 50)
        
        # Create OpenClaw agent configurations
        agents_config = []
        
        if self.chatgpt_available:
            agents_config.append({
                "id": "chatgpt-premium-agent",
                "name": "ChatGPT Premium Agent",
                "description": "Local ChatGPT Premium for text generation and analysis",
                "endpoint": self.config['chatgpt_premium']['local_endpoint'],
                "status": "active",
                "skills": [
                    "text-generation",
                    "document-analysis",
                    "conversation",
                    "reasoning",
                    "content-creation"
                ]
            })
        
        if self.codex_available:
            agents_config.append({
                "id": "codex-agent",
                "name": "Codex Agent",
                "description": "Local Codex model for code generation and analysis",
                "endpoint": self.config['codex']['local_endpoint'],
                "status": "active",
                "skills": [
                    "code-generation",
                    "code-completion",
                    "code-review",
                    "bug-fixing",
                    "test-generation"
                ]
            })
        
        # Save to OpenClaw agents config
        openclaw_dir = Path.home() / ".openclaw"
        openclaw_dir.mkdir(exist_ok=True)
        
        agents_file = openclaw_dir / "agents.json"
        
        # Load existing agents and append new ones
        existing_agents = []
        if agents_file.exists():
            with open(agents_file, 'r') as f:
                try:
                    existing_agents = json.load(f)
                except:
                    existing_agents = []
        
        # Add new agents
        for agent in agents_config:
            # Remove old version if exists
            existing_agents = [a for a in existing_agents if a['id'] != agent['id']]
            existing_agents.append(agent)
        
        with open(agents_file, 'w') as f:
            json.dump(existing_agents, f, indent=2)
        
        print(f"✅ {len(agents_config)} new agents added to OpenClaw")
        
        # Configure skills
        skills_config = []
        
        if self.chatgpt_available:
            skills_config.extend([
                {
                    "id": "chatgpt-text-generation",
                    "name": "ChatGPT Text Generation",
                    "description": "Generate text using local ChatGPT Premium",
                    "agent": "chatgpt-premium-agent",
                    "status": "available"
                },
                {
                    "id": "chatgpt-analysis",
                    "name": "ChatGPT Analysis",
                    "description": "Analyze documents and data with ChatGPT",
                    "agent": "chatgpt-premium-agent",
                    "status": "available"
                }
            ])
        
        if self.codex_available:
            skills_config.extend([
                {
                    "id": "codex-code-generation",
                    "name": "Codex Code Generation",
                    "description": "Generate code using local Codex model",
                    "agent": "codex-agent",
                    "status": "available"
                },
                {
                    "id": "codex-code-review",
                    "name": "Codex Code Review",
                    "description": "Review and fix code with Codex",
                    "agent": "codex-agent",
                    "status": "available"
                }
            ])
        
        skills_file = openclaw_dir / "skills.json"
        
        existing_skills = []
        if skills_file.exists():
            with open(skills_file, 'r') as f:
                try:
                    existing_skills = json.load(f)
                except:
                    existing_skills = []
        
        for skill in skills_config:
            existing_skills = [s for s in existing_skills if s['id'] != skill['id']]
            existing_skills.append(skill)
        
        with open(skills_file, 'w') as f:
            json.dump(existing_skills, f, indent=2)
        
        print(f"✅ {len(skills_config)} new skills added to OpenClaw")
    
    def query_chatgpt(self, prompt: str, system_prompt: Optional[str] = None) -> Dict:
        """Query local ChatGPT Premium"""
        if not self.chatgpt_available:
            return {"error": "ChatGPT Premium not available"}
        
        try:
            payload = {
                "model": self.config['chatgpt_premium']['model'],
                "messages": [
                    {"role": "system", "content": system_prompt or "You are a helpful assistant."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.7,
                "max_tokens": 2000
            }
            
            response = requests.post(
                f"{self.config['chatgpt_premium']['local_endpoint']}/v1/chat/completions",
                json=payload,
                headers={"Authorization": f"Bearer {self.config['chatgpt_premium']['api_key']}"},
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"ChatGPT returned status {response.status_code}"}
                
        except Exception as e:
            return {"error": str(e)}
    
    def query_codex(self, code_prompt: str, language: str = "python") -> Dict:
        """Query local Codex model"""
        if not self.codex_available:
            return {"error": "Codex not available"}
        
        try:
            payload = {
                "model": self.config['codex']['model'],
                "prompt": code_prompt,
                "language": language,
                "max_tokens": 2000,
                "temperature": 0.2
            }
            
            response = requests.post(
                f"{self.config['codex']['local_endpoint']}/v1/completions",
                json=payload,
                headers={"Authorization": f"Bearer {self.config['codex']['api_key']}"},
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"Codex returned status {response.status_code}"}
                
        except Exception as e:
            return {"error": str(e)}
    
    def route_task(self, task_type: str, content: str) -> Dict:
        """Route tasks to appropriate model"""
        
        if task_type in ["code", "programming", "debug", "refactor"]:
            if self.codex_available and self.config['integration_settings']['prefer_codex_for_code']:
                return self.query_codex(content)
            elif self.chatgpt_available:
                return self.query_chatgpt(f"Code task: {content}")
        
        else:
            if self.chatgpt_available and self.config['integration_settings']['prefer_chatgpt_for_text']:
                return self.query_chatgpt(content)
            elif self.codex_available:
                return self.query_codex(content)
        
        return {"error": "No suitable model available"}
    
    def create_bridge_script(self):
        """Create bridge script for OpenClaw to use ChatGPT/Codex"""
        
        bridge_code = '''#!/usr/bin/env python3
"""
ChatGPT/Codex Bridge for OpenClaw
Enables OpenClaw agents to use local ChatGPT Premium and Codex models
"""

import json
import requests
from pathlib import Path

class ChatGPTCodexBridge:
    def __init__(self):
        config_file = Path(__file__).parent / "chatgpt_codex_config.json"
        with open(config_file, 'r') as f:
            self.config = json.load(f)
        
        self.chatgpt_endpoint = self.config['chatgpt_premium']['local_endpoint']
        self.codex_endpoint = self.config['codex']['local_endpoint']
    
    def process_task(self, task_data):
        """Process task from OpenClaw"""
        task_type = task_data.get('type', 'text')
        content = task_data.get('content', '')
        
        if task_type == 'code':
            return self.query_codex(content)
        else:
            return self.query_chatgpt(content)
    
    def query_chatgpt(self, prompt):
        """Query ChatGPT Premium"""
        try:
            response = requests.post(
                f"{self.chatgpt_endpoint}/v1/chat/completions",
                json={
                    "model": "gpt-4-turbo-preview",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.7
                },
                timeout=30
            )
            return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    def query_codex(self, prompt):
        """Query Codex"""
        try:
            response = requests.post(
                f"{self.codex_endpoint}/v1/completions",
                json={
                    "model": "codex-latest",
                    "prompt": prompt,
                    "temperature": 0.2
                },
                timeout=30
            )
            return response.json()
        except Exception as e:
            return {"error": str(e)}

if __name__ == "__main__":
    import sys
    bridge = ChatGPTCodexBridge()
    
    # Read task from stdin
    task_json = sys.stdin.read()
    task_data = json.loads(task_json)
    
    result = bridge.process_task(task_data)
    print(json.dumps(result))
'''
        
        bridge_file = self.workspace / "chatgpt_codex_bridge.py"
        with open(bridge_file, 'w') as f:
            f.write(bridge_code)
        
        print(f"✅ Bridge script created: {bridge_file}")
    
    def update_dashboard(self):
        """Update unified dashboard to show ChatGPT/Codex status"""
        
        dashboard_file = self.workspace / "0CORE_Unified_Dashboard.html"
        
        if dashboard_file.exists():
            with open(dashboard_file, 'r') as f:
                content = f.read()
            
            # Add ChatGPT/Codex status to status bar
            new_status_item = '''            <div class="status-item status-online">
                <div class="status-indicator"></div>
                <span>ChatGPT Premium: Connected</span>
            </div>
            <div class="status-item status-online">
                <div class="status-indicator"></div>
                <span>Codex: Connected</span>
            </div>'''
            
            # Insert after Anti-Gravity status
            content = content.replace(
                '<span>Anti-Gravity: Connected</span>',
                f'<span>Anti-Gravity: Connected</span>\n            </div>\n{new_status_item}'
            )
            
            with open(dashboard_file, 'w') as f:
                f.write(content)
            
            print("✅ Dashboard updated with ChatGPT/Codex status")
    
    def run_setup(self):
        """Run full setup"""
        print("=" * 60)
        print("CHATGPT PREMIUM & CODEX LOCAL INTEGRATION")
        print("=" * 60)
        print()
        
        print("Configuration saved to:", self.config_file)
        print()
        
        if self.chatgpt_available or self.codex_available:
            self.create_bridge_script()
            self.update_dashboard()
            
            print()
            print("=" * 60)
            print("INTEGRATION COMPLETE!")
            print("=" * 60)
            print()
            print("Models detected:")
            if self.chatgpt_available:
                print("  - ChatGPT Premium (local)")
            if self.codex_available:
                print("  - Codex (local)")
            print()
            print("These models are now integrated with:")
            print("  - OpenClaw agents")
            print("  - 0CORE unified dashboard")
            print("  - All 0CORE skills")
            print()
            print("Agents can now route tasks to ChatGPT/Codex automatically!")
        else:
            print()
            print("=" * 60)
            print("NO LOCAL MODELS DETECTED")
            print("=" * 60)
            print()
            print("Please ensure ChatGPT Premium or Codex is running locally on:")
            print("  - ChatGPT: http://localhost:5000")
            print("  - Codex: http://localhost:5001")
            print()
            print("Or update the config file with your actual ports:")
            print(f"  {self.config_file}")

def main():
    integration = ChatGPTCodexIntegration()
    integration.run_setup()

if __name__ == "__main__":
    main()
