#!/usr/bin/env python3
"""
N8N ORCHESTRATION WORKFLOW - ComfyUI Multi-Processing
YouTube Processing & Multi-Agent System
"""

import json
import subprocess
import time
from pathlib import Path
from datetime import datetime

class N8NOrchestrator:
    def __init__(self):
        self.workspace = Path(__file__).parent
        self.workflows_dir = self.workspace / "n8n_workflows"
        self.workflows_dir.mkdir(exist_ok=True)
        
        # Multi-processing engines
        self.processing_engines = {
            'comfyui': {'active': False, 'instances': 0, 'max_instances': 3},
            'wispr': {'active': False, 'instances': 0, 'max_instances': 2},
            'whisper': {'active': False, 'instances': 0, 'max_instances': 2},
            'azure_speech': {'active': False, 'instances': 0, 'max_instances': 1},
            'local_asr': {'active': False, 'instances': 0, 'max_instances': 4}
        }
        
        # Agent types
        self.agent_types = {
            'npl_agents': {'count': 0, 'skills': ['sentiment', 'classification', 'summarization']},
            'math_agents': {'count': 0, 'skills': ['calculus', 'statistics', 'optimization']},
            'wolfram_agents': {'count': 0, 'skills': ['computation', 'analysis', 'visualization']},
            'deepmind_agents': {'count': 0, 'skills': ['research', 'prediction', 'modeling']},
            'rag_agents': {'count': 0, 'skills': ['retrieval', 'generation', 'synthesis']},
            'mcp_agents': {'count': 0, 'skills': ['coordination', 'planning', 'execution']}
        }
        
        # YouTube processing pipeline
        self.youtube_pipeline = {
            'download': {'active': False, 'queue': 0, 'processing': 0},
            'transcode': {'active': False, 'queue': 0, 'processing': 0},
            'scrub': {'active': False, 'queue': 0, 'processing': 0},
            'analyze': {'active': False, 'queue': 0, 'processing': 0}
        }
    
    def create_n8n_workflow(self):
        """Create N8N workflow JSON"""
        
        workflow = {
            "name": "0CORE Multi-Processing Transcoding",
            "nodes": [
                {
                    "parameters": {},
                    "id": "start-node",
                    "name": "Start",
                    "type": "n8n-nodes-base.start",
                    "typeVersion": 1,
                    "position": [240, 300]
                },
                {
                    "parameters": {
                        "url": "={{$json.youtube_url}}",
                        "options": {}
                    },
                    "id": "youtube-download",
                    "name": "YouTube Download",
                    "type": "n8n-nodes-base.httpRequest",
                    "typeVersion": 4,
                    "position": [460, 300]
                },
                {
                    "parameters": {
                        "command": "yt-dlp {{ $json.url }} -o downloads/%(title)s.%(ext)s",
                        "shell": "powershell"
                    },
                    "id": "download-exec",
                    "name": "Download Execution",
                    "type": "n8n-nodes-base.executeCommand",
                    "typeVersion": 1,
                    "position": [680, 300]
                },
                {
                    "parameters": {
                        "engines": ["wispr", "whisper", "azure_speech"],
                        "parallel": True,
                        "max_instances": 3
                    },
                    "id": "transcode-orchestrator",
                    "name": "Transcode Orchestrator",
                    "type": "n8n-nodes-base.function",
                    "typeVersion": 1,
                    "position": [900, 300]
                },
                {
                    "parameters": {
                        "agents": ["npl_agents", "rag_agents", "mcp_agents"],
                        "parallel_processing": True
                    },
                    "id": "agent-coordinator",
                    "name": "Agent Coordinator",
                    "type": "n8n-nodes-base.function",
                    "typeVersion": 1,
                    "position": [1120, 300]
                },
                {
                    "parameters": {
                        "comfyui_workflow": "video_processing",
                        "instances": 3,
                        "gpu_acceleration": True
                    },
                    "id": "comfyui-processor",
                    "name": "ComfyUI Video Processor",
                    "type": "n8n-nodes-base.httpRequest",
                    "typeVersion": 4,
                    "position": [1340, 300]
                },
                {
                    "parameters": {
                        "wolfram_query": "{{ $json.analysis_data }}",
                        "math_processing": True
                    },
                    "id": "wolfram-analysis",
                    "name": "Wolfram Analysis",
                    "type": "n8n-nodes-base.httpRequest",
                    "typeVersion": 4,
                    "position": [1560, 300]
                },
                {
                    "parameters": {
                        "deepmind_research": "{{ $json.results }}",
                        "prediction_models": true
                    },
                    "id": "deepmind-research",
                    "name": "DeepMind Research",
                    "type": "n8n-nodes-base.httpRequest",
                    "typeVersion": 4,
                    "position": [1780, 300]
                }
            ],
            "connections": {
                "Start": {
                    "main": [
                        [
                            {
                                "node": "YouTube Download",
                                "type": "main",
                                "index": 0
                            }
                        ]
                    ]
                },
                "YouTube Download": {
                    "main": [
                        [
                            {
                                "node": "Download Execution",
                                "type": "main",
                                "index": 0
                            }
                        ]
                    ]
                },
                "Download Execution": {
                    "main": [
                        [
                            {
                                "node": "Transcode Orchestrator",
                                "type": "main",
                                "index": 0
                            }
                        ]
                    ]
                },
                "Transcode Orchestrator": {
                    "main": [
                        [
                            {
                                "node": "Agent Coordinator",
                                "type": "main",
                                "index": 0
                            }
                        ]
                    ]
                },
                "Agent Coordinator": {
                    "main": [
                        [
                            {
                                "node": "ComfyUI Video Processor",
                                "type": "main",
                                "index": 0
                            }
                        ]
                    ]
                },
                "ComfyUI Video Processor": {
                    "main": [
                        [
                            {
                                "node": "Wolfram Analysis",
                                "type": "main",
                                "index": 0
                            }
                        ]
                    ]
                },
                "Wolfram Analysis": {
                    "main": [
                        [
                            {
                                "node": "DeepMind Research",
                                "type": "main",
                                "index": 0
                            }
                        ]
                    ]
                }
            }
        }
        
        # Save workflow
        workflow_file = self.workflows_dir / "multi_transcoding_workflow.json"
        with open(workflow_file, 'w') as f:
            json.dump(workflow, f, indent=2)
        
        return workflow_file
    
    def install_n8n_and_dependencies(self):
        """Install N8N and all dependencies via PowerShell"""
        
        install_commands = [
            # Core N8N
            "npm install -g n8n",
            
            # Transcription engines
            "pip install openai-whisper",
            "pip install git+https://github.com/openai/whisper.git",
            "pip install azure-cognitiveservices-speech",
            "pip install google-cloud-speech",
            "pip install speechrecognition",
            
            # YouTube processing
            "pip install yt-dlp",
            "pip install moviepy",
            "pip install ffmpeg-python",
            
            # ComfyUI integration
            "pip install comfyui-api",
            "pip install torch torchvision",
            
            # Agent systems
            "pip install wolframalpha",
            "pip install openai",
            "pip install langchain",
            "pip install chromadb",
            
            # NLP processing
            "pip install transformers",
            "pip install spacy",
            "pip install nltk",
            
            # Math and analysis
            "pip install numpy",
            "pip install scipy",
            "pip install matplotlib",
            "pip install plotly"
        ]
        
        print("🚀 Installing N8N and dependencies...")
        
        for command in install_commands:
            try:
                print(f"Running: {command}")
                result = subprocess.run(['powershell', '-Command', command], 
                                      capture_output=True, text=True, timeout=300)
                if result.returncode == 0:
                    print(f"✅ Success: {command}")
                else:
                    print(f"❌ Failed: {command}")
                    print(f"Error: {result.stderr}")
            except subprocess.TimeoutExpired:
                print(f"⏰ Timeout: {command}")
            except Exception as e:
                print(f"❌ Error: {command} - {e}")
    
    def create_comfyui_integration(self):
        """Create ComfyUI integration scripts"""
        
        comfyui_script = '''
import json
import requests
from pathlib import Path

class ComfyUIProcessor:
    def __init__(self, api_url="http://127.0.0.1:8188"):
        self.api_url = api_url
        
    def process_video_workflow(self, video_path, output_path):
        """Process video through ComfyUI workflow"""
        
        workflow = {
            "1": {
                "inputs": {
                    "image": video_path,
                    "upload": "image"
                },
                "class_type": "LoadImage"
            },
            "2": {
                "inputs": {
                    "pixels": ["1", 0],
                    "vae_name": "vae.safetensors"
                },
                "class_type": "VAEEncode"
            },
            "3": {
                "inputs": {
                    "ckpt_name": "stable_diffusion.safetensors"
                },
                "class_type": "CheckpointLoaderSimple"
            },
            "4": {
                "inputs": {
                    "text": "video processing enhancement",
                    "clip": ["3", 1]
                },
                "class_type": "CLIPTextEncode"
            },
            "5": {
                "inputs": {
                    "seed": 42,
                    "steps": 20,
                    "cfg": 7,
                    "sampler_name": "euler",
                    "scheduler": "normal",
                    "denoise": 1.0,
                    "model": ["3", 0],
                    "positive": ["4", 0],
                    "negative": ["4", 1],
                    "latent_image": ["2", 0]
                },
                "class_type": "KSampler"
            },
            "6": {
                "inputs": {
                    "samples": ["5", 0],
                    "vae": ["3", 2]
                },
                "class_type": "VAEDecode"
            },
            "7": {
                "inputs": {
                    "filename_prefix": "processed_",
                    "images": ["6", 0]
                },
                "class_type": "SaveImage"
            }
        }
        
        # Submit workflow
        response = requests.post(f"{self.api_url}/prompt", json={"prompt": workflow})
        
        if response.status_code == 200:
            prompt_id = response.json()["prompt_id"]
            return self.check_completion(prompt_id)
        
        return None
    
    def check_completion(self, prompt_id):
        """Check if workflow is complete"""
        while True:
            response = requests.get(f"{self.api_url}/history/{prompt_id}")
            if response.status_code == 200:
                history = response.json()
                if prompt_id in history:
                    return history[prompt_id]["outputs"]
            time.sleep(1)

# Usage example
processor = ComfyUIProcessor()
result = processor.process_video_workflow("input.mp4", "output.png")
'''
        
        comfyui_file = self.workspace / "comfyui_integration.py"
        with open(comfyui_file, 'w') as f:
            f.write(comfyui_script)
        
        return comfyui_file
    
    def create_powershell_automation(self):
        """Create PowerShell automation scripts"""
        
        ps_script = '''
# 0CORE Multi-Processing Transcoding Automation
# Auto-start all services and begin processing

param(
    [string]$YouTubeURL = "",
    [switch]$StartAll = $false
)

# Function to start N8N
function Start-N8N {
    Write-Host "Starting N8N..." -ForegroundColor Green
    Start-Process powershell -ArgumentList "-Command n8n start" -WindowStyle Minimized
}

# Function to start ComfyUI
function Start-ComfyUI {
    Write-Host "Starting ComfyUI..." -ForegroundColor Green
    Set-Location "C:\\ComfyUI"
    Start-Process python -ArgumentList "main.py --port 8188" -WindowStyle Minimized
}

# Function to start transcoders
function Start-Transcoders {
    Write-Host "Starting transcoders..." -ForegroundColor Green
    
    $transcoders = @(
        "python wispr_server.py",
        "python whisper_server.py", 
        "python azure_speech_server.py"
    )
    
    foreach ($transcoder in $transcoders) {
        Start-Process powershell -ArgumentList "-Command $transcoder" -WindowStyle Minimized
    }
}

# Function to process YouTube video
function Process-YouTubeVideo {
    param([string]$URL)
    
    Write-Host "Processing YouTube video: $URL" -ForegroundColor Yellow
    
    # Download video
    $downloadCmd = "yt-dlp `"$URL`" -o downloads\\%(title)s.%(ext)s"
    Invoke-Expression $downloadCmd
    
    # Start transcription pipeline
    $transcribeCmd = "python multi_transcribe.py --input downloads\\ --engines wispr,whisper,azure --parallel"
    Invoke-Expression $transcribeCmd
    
    # Start analysis agents
    $analyzeCmd = "python agent_analysis.py --input transcripts\\ --agents npl,rag,wolfram,deepmind"
    Invoke-Expression $analyzeCmd
}

# Main execution
if ($StartAll) {
    Write-Host "Starting 0CORE Multi-Processing System..." -ForegroundColor Cyan
    
    # Start all services
    Start-N8N
    Start-ComfyUI
    Start-Transcoders
    
    Write-Host "All services started. System ready for processing." -ForegroundColor Green
}
elseif ($YouTubeURL) {
    Process-YouTubeVideo -URL $YouTubeURL
}
else {
    Write-Host "Usage:" -ForegroundColor White
    Write-Host "  Start all services: .\\0CORE_Automation.ps1 -StartAll" -ForegroundColor Gray
    Write-Host "  Process YouTube video: .\\0CORE_Automation.ps1 -YouTubeURL 'url'" -ForegroundColor Gray
}
'''
        
        ps_file = self.workspace / "0CORE_Automation.ps1"
        with open(ps_file, 'w') as f:
            f.write(ps_script)
        
        return ps_file
    
    def start_n8n_workflow(self):
        """Start N8N with the workflow"""
        
        print("🚀 Starting N8N Multi-Processing Workflow...")
        
        # Create workflow
        workflow_file = self.create_n8n_workflow()
        print(f"✅ Workflow created: {workflow_file}")
        
        # Create ComfyUI integration
        comfyui_file = self.create_comfyui_integration()
        print(f"✅ ComfyUI integration created: {comfyui_file}")
        
        # Create PowerShell automation
        ps_file = self.create_powershell_automation()
        print(f"✅ PowerShell automation created: {ps_file}")
        
        # Install dependencies
        self.install_n8n_and_dependencies()
        
        # Start N8N
        try:
            print("🌐 Starting N8N web interface...")
            subprocess.run(['n8n', 'start'], check=True)
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to start N8N: {e}")
            print("💡 Try running: npx n8n start")

def main():
    orchestrator = N8NOrchestrator()
    orchestrator.start_n8n_workflow()

if __name__ == "__main__":
    main()
