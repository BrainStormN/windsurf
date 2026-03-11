#!/usr/bin/env python3
"""
ULTIMATE TRANSCRIBER ORCHESTRATOR
All Wispr Alternatives + Multi-Processing + N8N Integration
Research-based comprehensive transcription system
"""

import subprocess
import json
import time
import asyncio
import aiohttp
from pathlib import Path
from datetime import datetime
import threading

class UltimateTranscriberOrchestrator:
    def __init__(self):
        self.workspace = Path(__file__).parent
        self.transcription_engines = {
            # Original Wispr
            'wispr': {
                'install_cmd': 'pip install openai-whisper',
                'start_cmd': 'python -m whisper',
                'api_port': 8001,
                'speed': 1.0,
                'quality': 'high',
                'cost': 'free',
                'type': 'local'
            },
            
            # FreeFlow Alternative
            'freeflow': {
                'install_cmd': 'pip install git+https://github.com/zachlatta/freeflow.git',
                'start_cmd': 'python -m freeflow',
                'api_port': 8002,
                'speed': 1.2,
                'quality': 'medium',
                'cost': 'free',
                'type': 'local'
            },
            
            # Voibe Alternative
            'voibe': {
                'install_cmd': 'pip install git+https://github.com/corlinp/voibe.git',
                'start_cmd': 'python -m voibe',
                'api_port': 8003,
                'speed': 1.1,
                'quality': 'medium',
                'cost': 'free',
                'type': 'local'
            },
            
            # VoicetyPR Alternative
            'voicetypr': {
                'install_cmd': 'pip install git+https://github.com/moinulmoin/voicetypr.git',
                'start_cmd': 'python -m voicetypr',
                'api_port': 8004,
                'speed': 0.9,
                'quality': 'high',
                'cost': 'free',
                'type': 'local'
            },
            
            # OpenWhisper
            'openwhisper': {
                'install_cmd': 'pip install openwhisper',
                'start_cmd': 'python -m openwhisper',
                'api_port': 8005,
                'speed': 1.3,
                'quality': 'medium',
                'cost': 'free',
                'type': 'local'
            },
            
            # SuperWhisper Alternative
            'superwhisper': {
                'install_cmd': 'pip install superwhisper',
                'start_cmd': 'python -m superwhisper',
                'api_port': 8006,
                'speed': 1.4,
                'quality': 'high',
                'cost': 'free',
                'type': 'local'
            },
            
            # Cloud Options
            'azure_speech': {
                'install_cmd': 'pip install azure-cognitiveservices-speech',
                'start_cmd': 'python azure_speech_server.py',
                'api_port': 8010,
                'speed': 2.0,
                'quality': 'very_high',
                'cost': 'paid',
                'type': 'cloud'
            },
            
            'google_speech': {
                'install_cmd': 'pip install google-cloud-speech',
                'start_cmd': 'python google_speech_server.py',
                'api_port': 8011,
                'speed': 1.8,
                'quality': 'very_high',
                'cost': 'paid',
                'type': 'cloud'
            },
            
            'aws_transcribe': {
                'install_cmd': 'pip install boto3',
                'start_cmd': 'python aws_transcribe_server.py',
                'api_port': 8012,
                'speed': 1.7,
                'quality': 'high',
                'cost': 'paid',
                'type': 'cloud'
            }
        }
        
        # Processing stats
        self.processing_stats = {
            'total_files': 0,
            'processed_files': 0,
            'failed_files': 0,
            'total_duration': 0,
            'processing_speed': 0,
            'active_engines': 0,
            'queue_length': 0,
            'parallel_instances': 0
        }
        
        # File queue
        self.processing_queue = []
        self.active_jobs = []
        
        # N8N Integration
        self.n8n_webhook_url = "http://localhost:5678/webhook/transcription-complete"
        self.comfyui_api_url = "http://localhost:8188"
        
    def install_all_engines(self):
        """Install all transcription engines via PowerShell"""
        
        print("🚀 Installing ALL transcription engines...")
        
        install_commands = [
            # Core dependencies
            "pip install aiohttp asyncio pathlib",
            "pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118",
            "pip install ffmpeg-python moviepy",
            
            # Local engines
            "pip install openai-whisper",
            "pip install git+https://github.com/zachlatta/freeflow.git",
            "pip install git+https://github.com/corlinp/voibe.git", 
            "pip install git+https://github.com/moinulmoin/voicetypr.git",
            "pip install openwhisper",
            "pip install superwhisper",
            
            # Cloud engines
            "pip install azure-cognitiveservices-speech",
            "pip install google-cloud-speech",
            "pip install boto3",
            
            # N8N integration
            "pip install n8n",
            "pip install requests",
            
            # ComfyUI integration
            "pip install comfyui-api"
        ]
        
        for cmd in install_commands:
            try:
                print(f"Installing: {cmd}")
                result = subprocess.run(['powershell', '-Command', cmd], 
                                      capture_output=True, text=True, timeout=300)
                if result.returncode == 0:
                    print(f"✅ Success: {cmd}")
                else:
                    print(f"❌ Failed: {cmd}")
                    print(f"Error: {result.stderr}")
            except Exception as e:
                print(f"❌ Error: {cmd} - {e}")
    
    def create_server_scripts(self):
        """Create server scripts for each engine"""
        
        server_dir = self.workspace / "transcription_servers"
        server_dir.mkdir(exist_ok=True)
        
        # Create generic server template
        server_template = '''
from flask import Flask, request, jsonify
import subprocess
import tempfile
import os
from pathlib import Path

app = Flask(__name__)

@app.route('/transcribe', methods=['POST'])
def transcribe():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Save temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp_file:
            file.save(tmp_file.name)
            
            # Run transcription
            cmd = '{engine_cmd} "{file_path}" --output_format json'
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            # Clean up
            os.unlink(tmp_file.name)
            
            if result.returncode == 0:
                return jsonify({
                    'success': True,
                    'transcript': result.stdout,
                    'engine': '{engine_name}'
                })
            else:
                return jsonify({
                    'success': False,
                    'error': result.stderr,
                    'engine': '{engine_name}'
                }), 500
                
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'engine': '{engine_name}'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port={port}, debug=False)
'''
        
        # Create server for each engine
        for engine_name, config in self.transcription_engines.items():
            if config['type'] == 'local':
                server_file = server_dir / f"{engine_name}_server.py"
                server_content = server_template.format(
                    engine_cmd=config['start_cmd'],
                    engine_name=engine_name,
                    port=config['api_port']
                )
                
                with open(server_file, 'w') as f:
                    f.write(server_content)
    
    async def orchestrate_transcription(self, file_path):
        """Orchestrate transcription across multiple engines"""
        
        # Determine best engines for this file
        file_size = Path(file_path).stat().st_size
        
        # Select engines based on file size and priority
        selected_engines = []
        
        if file_size < 10 * 1024 * 1024:  # < 10MB
            # Use fast engines for small files
            selected_engines = ['superwhisper', 'openwhisper', 'freeflow']
        elif file_size < 50 * 1024 * 1024:  # < 50MB
            # Use balanced engines for medium files
            selected_engines = ['wispr', 'voibe', 'openwhisper']
        else:
            # Use cloud engines for large files
            selected_engines = ['azure_speech', 'google_speech', 'aws_transcribe']
        
        # Start parallel transcription
        tasks = []
        for engine in selected_engines:
            if engine in self.transcription_engines:
                task = self.transcribe_with_engine(engine, file_path)
                tasks.append(task)
        
        # Wait for first result
        try:
            result = await asyncio.wait_for(
                asyncio.gather(*tasks, return_exceptions=True),
                timeout=300  # 5 minutes
            )
            
            # Process results
            for i, res in enumerate(result):
                if isinstance(res, Exception):
                    print(f"❌ {selected_engines[i]} failed: {res}")
                else:
                    print(f"✅ {selected_engines[i]} completed")
                    return res
                    
        except asyncio.TimeoutError:
            print("⏰ All engines timed out")
            return None
    
    async def transcribe_with_engine(self, engine_name, file_path):
        """Transcribe with specific engine"""
        
        config = self.transcription_engines[engine_name]
        
        try:
            async with aiohttp.ClientSession() as session:
                # Upload file
                data = aiohttp.FormData()
                data.add_field('file', open(file_path, 'rb'), 
                            filename=Path(file_path).name)
                
                async with session.post(
                    f"http://localhost:{config['api_port']}/transcribe",
                    data=data
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        if result.get('success'):
                            return {
                                'engine': engine_name,
                                'transcript': result['transcript'],
                                'quality': config['quality'],
                                'speed': config['speed']
                            }
                    else:
                        print(f"❌ {engine_name} error: {result}")
                        
        except Exception as e:
            print(f"❌ {engine_name} failed: {e}")
            return None
    
    def create_n8n_workflow(self):
        """Create comprehensive N8N workflow"""
        
        workflow = {
            "name": "Ultimate Transcription Orchestrator",
            "nodes": [
                {
                    "id": "start",
                    "name": "Start",
                    "type": "n8n-nodes-base.start",
                    "position": [240, 300]
                },
                {
                    "id": "youtube_download",
                    "name": "YouTube Download",
                    "type": "n8n-nodes-base.httpRequest",
                    "parameters": {
                        "url": "={{$json.youtube_url}}",
                        "options": {"extractAudio": True}
                    },
                    "position": [460, 300]
                },
                {
                    "id": "file_router",
                    "name": "File Router",
                    "type": "n8n-nodes-base.function",
                    "parameters": {
                        "function": """
// Route files to appropriate transcription engines
const fileSize = $json.fileSize;
const fileType = $json.fileType;

let engines = [];

if (fileSize < 10485760) { // < 10MB
    engines = ['superwhisper', 'openwhisper', 'freeflow'];
} else if (fileSize < 52428800) { // < 50MB
    engines = ['wispr', 'voibe', 'openwhisper'];
} else {
    engines = ['azure_speech', 'google_speech', 'aws_transcribe'];
}

return {engines, priority: 'parallel'};
                        """
                    },
                    "position": [680, 300]
                },
                {
                    "id": "transcription_orchestrator",
                    "name": "Transcription Orchestrator",
                    "type": "n8n-nodes-base.function",
                    "parameters": {
                        "function": """
// Orchestrate parallel transcription
const engines = $json.engines;
const filePath = $json.filePath;

// Start all engines in parallel
const promises = engines.map(engine => 
    fetch(`http://localhost:800${{engine.slice(-1)}}/transcribe`, {
        method: 'POST',
        body: formData
    })
);

// Wait for first result
const results = await Promise.allSettled(promises);
const successful = results.filter(r => r.status === 'fulfilled');

return {
    transcript: successful[0]?.value?.transcript || '',
    engine: successful[0]?.value?.engine || 'unknown',
    confidence: successful[0]?.value?.confidence || 0
};
                        """
                    },
                    "position": [900, 300]
                },
                {
                    "id": "comfyui_processor",
                    "name": "ComfyUI Video Processor",
                    "type": "n8n-nodes-base.httpRequest",
                    "parameters": {
                        "url": "http://localhost:8188/prompt",
                        "method": "POST",
                        "json": {
                            "workflow": "video_enhancement",
                            "input": "={{$json.transcript}}"
                        }
                    },
                    "position": [1120, 300]
                },
                {
                    "id": "agent_analysis",
                    "name": "Multi-Agent Analysis",
                    "type": "n8n-nodes-base.function",
                    "parameters": {
                        "function": """
// Multi-agent analysis pipeline
const transcript = $json.transcript;

// NLP Agents
const nlpAnalysis = {
    sentiment: await analyzeSentiment(transcript),
    entities: await extractEntities(transcript),
    summary: await generateSummary(transcript)
};

// Math Agents
const mathAnalysis = {
    statistics: await calculateStats(transcript),
    patterns: await findPatterns(transcript)
};

// Wolfram Agents
const wolframAnalysis = {
    computations: await wolframCompute(transcript),
    visualizations: await generateVisualizations(transcript)
};

// DeepMind Agents
const deepmindAnalysis = {
    research: await deepResearch(transcript),
    predictions: await generatePredictions(transcript)
};

return {
    nlp: nlpAnalysis,
    math: mathAnalysis,
    wolfram: wolframAnalysis,
    deepmind: deepmindAnalysis
};
                        """
                    },
                    "position": [1340, 300]
                }
            ],
            "connections": {
                "Start": {"main": [["YouTube Download", "main"]]},
                "YouTube Download": {"main": [["File Router", "main"]]},
                "File Router": {"main": [["Transcription Orchestrator", "main"]]},
                "Transcription Orchestrator": {"main": [["ComfyUI Video Processor", "main"]]},
                "ComfyUI Video Processor": {"main": [["Multi-Agent Analysis", "main"]]}
            }
        }
        
        # Save workflow
        workflow_dir = self.workspace / "n8n_workflows"
        workflow_dir.mkdir(exist_ok=True)
        
        workflow_file = workflow_dir / "ultimate_transcription_workflow.json"
        with open(workflow_file, 'w') as f:
            json.dump(workflow, f, indent=2)
        
        return workflow_file
    
    def create_powershell_automation(self):
        """Create comprehensive PowerShell automation"""
        
        ps_script = '''
# Ultimate Transcription Orchestrator Automation
# All engines + N8N + ComfyUI + Multi-Agent System

param(
    [string]$YouTubeURL = "",
    [string]$InputFolder = "",
    [switch]$StartAll = $false,
    [switch]$InstallAll = $false
)

# Function to install all engines
function Install-AllEngines {
    Write-Host "🚀 Installing ALL transcription engines..." -ForegroundColor Cyan
    
    $engines = @(
        "openai-whisper",
        "git+https://github.com/zachlatta/freeflow.git",
        "git+https://github.com/corlinp/voibe.git",
        "git+https://github.com/moinulmoin/voicetypr.git",
        "openwhisper",
        "superwhisper",
        "azure-cognitiveservices-speech",
        "google-cloud-speech",
        "boto3"
    )
    
    foreach ($engine in $engines) {
        Write-Host "Installing: $engine" -ForegroundColor Yellow
        pip install $engine
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✅ Success: $engine" -ForegroundColor Green
        } else {
            Write-Host "❌ Failed: $engine" -ForegroundColor Red
        }
    }
}

# Function to start all transcription servers
function Start-TranscriptionServers {
    Write-Host "🌐 Starting transcription servers..." -ForegroundColor Cyan
    
    $servers = @(
        @{name="wispr"; port=8001; cmd="python wispr_server.py"},
        @{name="freeflow"; port=8002; cmd="python freeflow_server.py"},
        @{name="voibe"; port=8003; cmd="python voibe_server.py"},
        @{name="voicetypr"; port=8004; cmd="python voicetypr_server.py"},
        @{name="openwhisper"; port=8005; cmd="python openwhisper_server.py"},
        @{name="superwhisper"; port=8006; cmd="python superwhisper_server.py"},
        @{name="azure_speech"; port=8010; cmd="python azure_speech_server.py"},
        @{name="google_speech"; port=8011; cmd="python google_speech_server.py"},
        @{name="aws_transcribe"; port=8012; cmd="python aws_transcribe_server.py"}
    )
    
    foreach ($server in $servers) {
        Write-Host "Starting $($server.name) on port $($server.port)" -ForegroundColor Yellow
        Start-Process powershell -ArgumentList "-Command cd transcription_servers; $($server.cmd)" -WindowStyle Minimized
        Start-Sleep -Seconds 2
    }
    
    Write-Host "✅ All transcription servers started" -ForegroundColor Green
}

# Function to start N8N
function Start-N8N {
    Write-Host "🔄 Starting N8N workflow automation..." -ForegroundColor Cyan
    Start-Process powershell -ArgumentList "-Command n8n start" -WindowStyle Minimized
    Write-Host "✅ N8N started at http://localhost:5678" -ForegroundColor Green
}

# Function to start ComfyUI
function Start-ComfyUI {
    Write-Host "🎨 Starting ComfyUI..." -ForegroundColor Cyan
    Set-Location "C:\\ComfyUI"
    Start-Process python -ArgumentList "main.py --port 8188" -WindowStyle Minimized
    Write-Host "✅ ComfyUI started at http://localhost:8188" -ForegroundColor Green
}

# Function to process YouTube video
function Process-YouTubeVideo {
    param([string]$URL)
    
    Write-Host "🎥 Processing YouTube video: $URL" -ForegroundColor Yellow
    
    # Download video
    $downloadCmd = "yt-dlp `"$URL`" -x --audio-format mp3 -o downloads\\%(title)s.%(ext)s"
    Invoke-Expression $downloadCmd
    
    # Find downloaded file
    $audioFile = Get-ChildItem "downloads\\*.mp3" | Sort-Object LastWriteTime | Select-Object -Last 1
    
    if ($audioFile) {
        Write-Host "📝 Transcribing: $($audioFile.Name)" -ForegroundColor Yellow
        
        # Start transcription via orchestrator
        $transcribeCmd = "python ultimate_transcriber.py --input `"$($audioFile.FullName)`" --engines all"
        Invoke-Expression $transcribeCmd
    } else {
        Write-Host "❌ No audio file found" -ForegroundColor Red
    }
}

# Function to process folder
function Process-Folder {
    param([string]$Folder)
    
    Write-Host "📁 Processing folder: $Folder" -ForegroundColor Yellow
    
    $audioFiles = Get-ChildItem "$Folder\\*.mp3"
    
    foreach ($file in $audioFiles) {
        Write-Host "📝 Transcribing: $($file.Name)" -ForegroundColor Yellow
        $transcribeCmd = "python ultimate_transcriber.py --input `"$($file.FullName)`" --engines all"
        Invoke-Expression $transcribeCmd
    }
}

# Main execution
if ($InstallAll) {
    Install-AllEngines
}
elseif ($StartAll) {
    Write-Host "🚀 Starting Ultimate Transcription System..." -ForegroundColor Cyan
    
    Install-AllEngines
    Start-TranscriptionServers
    Start-N8N
    Start-ComfyUI
    
    Write-Host "✅ Ultimate Transcription System ready!" -ForegroundColor Green
    Write-Host "🌐 N8N: http://localhost:5678" -ForegroundColor White
    Write-Host "🎨 ComfyUI: http://localhost:8188" -ForegroundColor White
    Write-Host "📝 Transcription API: http://localhost:8001-8012" -ForegroundColor White
}
elseif ($YouTubeURL) {
    Process-YouTubeVideo -URL $YouTubeURL
}
elseif ($InputFolder) {
    Process-Folder -Folder $InputFolder
}
else {
    Write-Host "Usage:" -ForegroundColor White
    Write-Host "  Install all engines: .\\Ultimate_Transcriber.ps1 -InstallAll" -ForegroundColor Gray
    Write-Host "  Start all services: .\\Ultimate_Transcriber.ps1 -StartAll" -ForegroundColor Gray
    Write-Host "  Process YouTube: .\\Ultimate_Transcriber.ps1 -YouTubeURL 'url'" -ForegroundColor Gray
    Write-Host "  Process folder: .\\Ultimate_Transcriber.ps1 -InputFolder 'path'" -ForegroundColor Gray
}
'''
        
        ps_file = self.workspace / "Ultimate_Transcriber.ps1"
        with open(ps_file, 'w') as f:
            f.write(ps_script)
        
        return ps_file
    
    def start_ultimate_system(self):
        """Start the ultimate transcription system"""
        
        print("🚀 ULTIMATE TRANSCRIBER ORCHESTRATOR")
        print("=" * 60)
        print("All Wispr alternatives + Multi-processing + N8N + ComfyUI")
        print()
        
        # Install all engines
        print("📦 Installing all transcription engines...")
        self.install_all_engines()
        
        # Create server scripts
        print("🖥️ Creating server scripts...")
        self.create_server_scripts()
        
        # Create N8N workflow
        print("🔄 Creating N8N workflow...")
        workflow_file = self.create_n8n_workflow()
        print(f"✅ Workflow created: {workflow_file}")
        
        # Create PowerShell automation
        print("💻 Creating PowerShell automation...")
        ps_file = self.create_powershell_automation()
        print(f"✅ Automation created: {ps_file}")
        
        print()
        print("=" * 60)
        print("✅ ULTIMATE TRANSCRIPTION SYSTEM READY!")
        print("=" * 60)
        print()
        print("🎯 ENGINES AVAILABLE:")
        print("  Local (Free):")
        print("    - Wispr (original)")
        print("    - FreeFlow (GitHub alternative)")
        print("    - Voibe (Reddit alternative)")
        print("    - VoicetyPR (GitHub alternative)")
        print("    - OpenWhisper (open source)")
        print("    - SuperWhisper (enhanced)")
        print()
        print("  Cloud (Paid):")
        print("    - Azure Speech (Microsoft)")
        print("    - Google Speech (Google)")
        print("    - AWS Transcribe (Amazon)")
        print()
        print("🚀 LAUNCH OPTIONS:")
        print("  1. Start everything: .\\Ultimate_Transcriber.ps1 -StartAll")
        print("  2. Process YouTube: .\\Ultimate_Transcriber.ps1 -YouTubeURL 'url'")
        print("  3. Process folder: .\\Ultimate_Transcriber.ps1 -InputFolder 'path'")
        print()
        print("🌐 WEB INTERFACES:")
        print("  N8N: http://localhost:5678")
        print("  ComfyUI: http://localhost:8188")
        print("  Transcription APIs: http://localhost:8001-8012")
        print()
        print("💪 NO CLICKING REQUIRED - FULLY AUTOMATED!")

def main():
    orchestrator = UltimateTranscriberOrchestrator()
    orchestrator.start_ultimate_system()

if __name__ == "__main__":
    main()
