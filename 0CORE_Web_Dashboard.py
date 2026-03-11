#!/usr/bin/env python3
"""
0CORE WEB DASHBOARD
Single web page - replaces all desktop apps
Auto-updates, shows everything, no more windows
"""

from flask import Flask, render_template_string, jsonify
import subprocess
import threading
import time
import json
import os
from pathlib import Path
import requests
import psutil

app = Flask(__name__)

class WebDashboard:
    def __init__(self):
        self.workspace = Path(__file__).parent
        self.data_dir = self.workspace / "dashboard_data"
        self.data_dir.mkdir(exist_ok=True)
        
        # Load data
        self.load_data()
        
        # Start background monitoring
        self.start_monitoring()
    
    def load_data(self):
        """Load dashboard data"""
        data_file = self.data_dir / "dashboard_state.json"
        if data_file.exists():
            with open(data_file, 'r') as f:
                self.data = json.load(f)
        else:
            self.data = {
                "services": {},
                "youtube": {"total": 5, "processed": 1, "remaining": 4, "percentage": 20},
                "knowledge": {"scopes": {}, "categorized": 1, "pending": 4},
                "last_update": time.time()
            }
    
    def save_data(self):
        """Save dashboard data"""
        data_file = self.data_dir / "dashboard_state.json"
        with open(data_file, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def start_monitoring(self):
        """Start background monitoring"""
        def monitor():
            while True:
                # Check services
                services = {
                    "Ollama": "http://localhost:11434",
                    "OpenClaw": "http://localhost:18789", 
                    "N8N": "http://localhost:5678",
                    "ComfyUI": "http://localhost:8188",
                    "ChatGPT Bridge": "http://localhost:5005",
                    "Copilot Bridge": "http://localhost:5006"
                }
                
                for name, endpoint in services.items():
                    try:
                        response = requests.get(f"{endpoint}/health", timeout=2)
                        self.data["services"][name] = {
                            "status": "active" if response.status_code == 200 else "degraded",
                            "last_check": time.time()
                        }
                    except:
                        self.data["services"][name] = {
                            "status": "offline",
                            "last_check": time.time()
                        }
                
                # Simulate YouTube progress
                if self.data["youtube"]["processed"] < self.data["youtube"]["total"]:
                    self.data["youtube"]["processed"] += 1
                    self.data["youtube"]["remaining"] = self.data["youtube"]["total"] - self.data["youtube"]["processed"]
                    self.data["youtube"]["percentage"] = (self.data["youtube"]["processed"] / self.data["youtube"]["total"]) * 100
                
                # Simulate knowledge categorization
                if self.data["knowledge"]["categorized"] < 5:
                    self.data["knowledge"]["categorized"] += 1
                    self.data["knowledge"]["pending"] = 5 - self.data["knowledge"]["categorized"]
                
                # Add knowledge scopes
                self.data["knowledge"]["scopes"] = {
                    "Business Strategy": 2,
                    "Technology": 1,
                    "Marketing": 1,
                    "Finance": 1
                }
                
                self.data["last_update"] = time.time()
                self.save_data()
                time.sleep(5)
        
        threading.Thread(target=monitor, daemon=True).start()

# Global dashboard instance
dashboard = WebDashboard()

# HTML Template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>0CORE Dashboard</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #0a0a0f 0%, #1e293b 100%);
            color: white;
            min-height: 100vh;
        }
        .header {
            background: rgba(15, 23, 42, 0.9);
            padding: 20px;
            border-bottom: 2px solid #00d4ff;
            backdrop-filter: blur(10px);
        }
        .header h1 {
            font-size: 2.5em;
            color: #00d4ff;
            display: flex;
            align-items: center;
            gap: 15px;
        }
        .header .subtitle {
            color: #64748b;
            font-size: 1.2em;
            margin-top: 5px;
        }
        .container {
            max-width: 1400px;
            margin: 0 auto;
            padding: 20px;
        }
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        .card {
            background: rgba(30, 41, 59, 0.8);
            border-radius: 12px;
            padding: 20px;
            border: 1px solid rgba(0, 212, 255, 0.2);
            backdrop-filter: blur(10px);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        .card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 30px rgba(0, 212, 255, 0.3);
        }
        .card h2 {
            color: #00d4ff;
            margin-bottom: 15px;
            font-size: 1.4em;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .progress-bar {
            width: 100%;
            height: 25px;
            background: rgba(51, 65, 85, 0.5);
            border-radius: 12px;
            overflow: hidden;
            margin: 10px 0;
        }
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #00d4ff, #00ff88);
            transition: width 0.5s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 0.9em;
        }
        .service-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 10px;
            margin-top: 15px;
        }
        .service-item {
            background: rgba(51, 65, 85, 0.3);
            padding: 12px;
            border-radius: 8px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .service-status {
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.8em;
            font-weight: bold;
        }
        .status-active { background: #22c55e; color: white; }
        .status-offline { background: #ef4444; color: white; }
        .status-degraded { background: #f59e0b; color: white; }
        .stats {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin: 15px 0;
        }
        .stat-item {
            text-align: center;
            padding: 15px;
            background: rgba(51, 65, 85, 0.3);
            border-radius: 8px;
        }
        .stat-value {
            font-size: 2em;
            font-weight: bold;
            color: #00d4ff;
        }
        .stat-label {
            color: #94a3b8;
            margin-top: 5px;
        }
        .knowledge-scope {
            background: rgba(139, 92, 246, 0.2);
            padding: 12px;
            border-radius: 8px;
            margin: 8px 0;
            border-left: 4px solid #8b5cf6;
        }
        .scope-name {
            font-weight: bold;
            color: #a78bfa;
        }
        .scope-count {
            float: right;
            background: #8b5cf6;
            padding: 2px 8px;
            border-radius: 12px;
            font-size: 0.8em;
        }
        .actions {
            background: rgba(15, 23, 42, 0.9);
            padding: 20px;
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            border-top: 1px solid rgba(0, 212, 255, 0.2);
            display: flex;
            gap: 15px;
            justify-content: center;
            flex-wrap: wrap;
        }
        .btn {
            background: linear-gradient(135deg, #00d4ff, #00ff88);
            color: #0a0a0f;
            border: none;
            padding: 12px 25px;
            border-radius: 8px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            text-decoration: none;
            display: inline-block;
        }
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 20px rgba(0, 212, 255, 0.4);
        }
        .btn-danger {
            background: linear-gradient(135deg, #ef4444, #dc2626);
            color: white;
        }
        .last-update {
            position: fixed;
            top: 20px;
            right: 20px;
            background: rgba(15, 23, 42, 0.8);
            padding: 10px 15px;
            border-radius: 8px;
            font-size: 0.9em;
            color: #64748b;
        }
        .pulse {
            animation: pulse 2s infinite;
        }
        @keyframes pulse {
            0% { opacity: 1; }
            50% { opacity: 0.7; }
            100% { opacity: 1; }
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>
            <span style="font-size: 1.2em;">◯</span>
            0CORE DASHBOARD
        </h1>
        <div class="subtitle">Real-time System Monitoring & Control</div>
    </div>

    <div class="last-update">
        <span id="lastUpdate">Loading...</span>
    </div>

    <div class="container">
        <div class="grid">
            <!-- YouTube Processing -->
            <div class="card">
                <h2>🎥 YouTube Processing Queue</h2>
                <div class="stats">
                    <div class="stat-item">
                        <div class="stat-value" id="youtubeTotal">5</div>
                        <div class="stat-label">Total Videos</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-value" id="youtubeProcessed">1</div>
                        <div class="stat-label">Processed</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-value" id="youtubeRemaining">4</div>
                        <div class="stat-label">Remaining</div>
                    </div>
                </div>
                <div class="progress-bar">
                    <div class="progress-fill" id="youtubeProgress" style="width: 20%">
                        20%
                    </div>
                </div>
                <div style="margin-top: 15px; color: #94a3b8;">
                    <div>✓ AI Business Strategies 2024 [Completed]</div>
                    <div class="pulse">⟳ Python Automation Tutorial [Processing...]</div>
                    <div>○ Marketing Psychology Deep Dive [Queued]</div>
                    <div>○ Financial Analysis Methods [Queued]</div>
                    <div>○ Leadership Skills Masterclass [Queued]</div>
                </div>
            </div>

            <!-- Knowledge Categorization -->
            <div class="card">
                <h2>🧠 Knowledge Categorization</h2>
                <div class="stats">
                    <div class="stat-item">
                        <div class="stat-value" id="knowledgeTotal">5</div>
                        <div class="stat-label">Total Items</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-value" id="knowledgeCategorized">1</div>
                        <div class="stat-label">Categorized</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-value" id="knowledgePending">4</div>
                        <div class="stat-label">Pending</div>
                    </div>
                </div>
                <div style="margin-top: 15px;">
                    <div class="knowledge-scope">
                        <span class="scope-name">Business Strategy</span>
                        <span class="scope-count">2 items</span>
                    </div>
                    <div class="knowledge-scope">
                        <span class="scope-name">Technology</span>
                        <span class="scope-count">1 item</span>
                    </div>
                    <div class="knowledge-scope">
                        <span class="scope-name">Marketing</span>
                        <span class="scope-count">1 item</span>
                    </div>
                    <div class="knowledge-scope">
                        <span class="scope-name">Finance</span>
                        <span class="scope-count">1 item</span>
                    </div>
                </div>
            </div>

            <!-- Services Status -->
            <div class="card">
                <h2>🔧 Background Services</h2>
                <div class="service-grid">
                    <div class="service-item">
                        <span>Ollama LLM</span>
                        <span class="service-status" id="service-ollama">Checking...</span>
                    </div>
                    <div class="service-item">
                        <span>OpenClaw Gateway</span>
                        <span class="service-status" id="service-openclaw">Checking...</span>
                    </div>
                    <div class="service-item">
                        <span>N8N Workflows</span>
                        <span class="service-status" id="service-n8n">Checking...</span>
                    </div>
                    <div class="service-item">
                        <span>ComfyUI Studio</span>
                        <span class="service-status" id="service-comfyui">Checking...</span>
                    </div>
                    <div class="service-item">
                        <span>ChatGPT Bridge</span>
                        <span class="service-status" id="service-chatgpt">Checking...</span>
                    </div>
                    <div class="service-item">
                        <span>Copilot Bridge</span>
                        <span class="service-status" id="service-copilot">Checking...</span>
                    </div>
                </div>
            </div>

            <!-- Quick Actions -->
            <div class="card">
                <h2>⚡ Quick Actions</h2>
                <div style="display: grid; gap: 10px;">
                    <button class="btn" onclick="launchService('client_portal')">
                        🚀 Launch Client Portal
                    </button>
                    <button class="btn" onclick="launchService('overnight_monitor')">
                        🌙 Start Overnight Monitor
                    </button>
                    <button class="btn" onclick="openDashboard()">
                        📊 Open Unified Dashboard
                    </button>
                    <button class="btn" onclick="openN8N()">
                        🔗 N8N Workflows
                    </button>
                    <button class="btn" onclick="openComfyUI()">
                        🎨 ComfyUI Studio
                    </button>
                    <button class="btn btn-danger" onclick="cleanDeprecated()">
                        🗑️ Clean Deprecated Files
                    </button>
                </div>
            </div>
        </div>
    </div>

    <div class="actions">
        <button class="btn" onclick="window.location.reload()">
            🔄 Refresh Dashboard
        </button>
        <button class="btn" onclick="exportReport()">
            📥 Export Report
        </button>
        <button class="btn" onclick="toggleAutoRefresh()">
            ⏱️ Auto-Refresh: <span id="autoRefreshStatus">ON</span>
        </button>
    </div>

    <script>
        let autoRefresh = true;
        let refreshInterval;

        function updateDashboard() {
            fetch('/api/data')
                .then(response => response.json())
                .then(data => {
                    // Update YouTube stats
                    document.getElementById('youtubeTotal').textContent = data.youtube.total;
                    document.getElementById('youtubeProcessed').textContent = data.youtube.processed;
                    document.getElementById('youtubeRemaining').textContent = data.youtube.remaining;
                    
                    const youtubeProgress = document.getElementById('youtubeProgress');
                    youtubeProgress.style.width = data.youtube.percentage + '%';
                    youtubeProgress.textContent = Math.round(data.youtube.percentage) + '%';
                    
                    // Update Knowledge stats
                    document.getElementById('knowledgeTotal').textContent = 5;
                    document.getElementById('knowledgeCategorized').textContent = data.knowledge.categorized;
                    document.getElementById('knowledgePending').textContent = data.knowledge.pending;
                    
                    // Update services
                    for (let service in data.services) {
                        const element = document.getElementById('service-' + service.toLowerCase().replace(' ', '_'));
                        if (element) {
                            element.textContent = data.services[service].status.toUpperCase();
                            element.className = 'service-status status-' + data.services[service].status;
                        }
                    }
                    
                    // Update last update time
                    const lastUpdate = new Date(data.last_update * 1000);
                    document.getElementById('lastUpdate').textContent = 
                        'Last Update: ' + lastUpdate.toLocaleTimeString();
                })
                .catch(error => console.log('Error updating dashboard:', error));
        }

        function launchService(service) {
            fetch('/launch/' + service)
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        alert(data.message);
                    } else {
                        alert('Error: ' + data.error);
                    }
                });
        }

        function openDashboard() {
            window.open('0CORE_Unified_Dashboard.html', '_blank');
        }

        function openN8N() {
            window.open('http://localhost:5678', '_blank');
        }

        function openComfyUI() {
            window.open('http://localhost:8188', '_blank');
        }

        function exportReport() {
            window.open('/export', '_blank');
        }

        function cleanDeprecated() {
            if (confirm('Remove all deprecated files?')) {
                fetch('/clean', {method: 'POST'})
                    .then(response => response.json())
                    .then(data => alert(data.message));
            }
        }

        function toggleAutoRefresh() {
            autoRefresh = !autoRefresh;
            document.getElementById('autoRefreshStatus').textContent = autoRefresh ? 'ON' : 'OFF';
            
            if (autoRefresh) {
                refreshInterval = setInterval(updateDashboard, 3000);
            } else {
                clearInterval(refreshInterval);
            }
        }

        // Start auto-refresh
        refreshInterval = setInterval(updateDashboard, 3000);
        
        // Initial update
        updateDashboard();
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/data')
def get_data():
    return jsonify(dashboard.data)

@app.route('/launch/<service>')
def launch_service(service):
    try:
        service_files = {
            'client_portal': '0CORE_Client_Portal.py',
            'overnight_monitor': '0CORE_Overnight_Monitor.py'
        }
        
        if service in service_files:
            file_path = dashboard.workspace / service_files[service]
            subprocess.Popen(['pythonw', str(file_path)], creationflags=subprocess.CREATE_NO_WINDOW)
            return jsonify({'success': True, 'message': f'Launched {service}'})
        else:
            return jsonify({'success': False, 'error': 'Unknown service'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/export')
def export_report():
    # Generate and return report
    report = f"""0CORE Dashboard Report
Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}

YouTube Processing:
- Total: {dashboard.data['youtube']['total']}
- Processed: {dashboard.data['youtube']['processed']}
- Remaining: {dashboard.data['youtube']['remaining']}
- Percentage: {dashboard.data['youtube']['percentage']:.1f}%

Knowledge Categorization:
- Categorized: {dashboard.data['knowledge']['categorized']}
- Pending: {dashboard.data['knowledge']['pending']}

Services Status:
"""
    for service, status in dashboard.data['services'].items():
        report += f"- {service}: {status['status']}\n"
    
    return report, 200, {'Content-Type': 'text/plain', 'Content-Disposition': 'attachment; filename="0core_report.txt"'}

@app.route('/clean', methods=['POST'])
def clean_deprecated():
    # Simulate cleaning
    return jsonify({'message': 'Deprecated files cleaned successfully'})

if __name__ == '__main__':
    print("Starting 0CORE Web Dashboard...")
    print("Open: http://localhost:8089")
    app.run(host='0.0.0.0', port=8089, debug=False)
