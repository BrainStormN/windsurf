#!/usr/bin/env python3
"""
0CORE PROFESSIONAL UI - Clean Skills Dashboard
No gaming, just professional skill tracking
"""

import json
import time
from pathlib import Path
from flask import Flask, render_template_string, jsonify

class ProfessionalUISystem:
    def __init__(self):
        self.app = Flask(__name__)
        self.workspace = Path(__file__).parent
        
        # Professional skills tracking
        self.skills_status = {
            'transcription_master': {'active': True, 'proficiency': 85, 'last_used': time.time()},
            'nlp_analyst': {'active': True, 'proficiency': 72, 'last_used': time.time() - 3600},
            'workflow_orchestrator': {'active': False, 'proficiency': 45, 'last_used': time.time() - 7200},
            'comfyui_artist': {'active': True, 'proficiency': 90, 'last_used': time.time() - 1800},
            'data_architect': {'active': True, 'proficiency': 78, 'last_used': time.time() - 900},
            'agent_coordinator': {'active': False, 'proficiency': 60, 'last_used': time.time() - 14400},
            'youtube_processor': {'active': True, 'proficiency': 95, 'last_used': time.time()},
            'math_wizard': {'active': False, 'proficiency': 55, 'last_used': time.time() - 10800},
            'research_scholar': {'active': True, 'proficiency': 68, 'last_used': time.time() - 5400},
            'automation_expert': {'active': True, 'proficiency': 88, 'last_used': time.time() - 2700}
        }
        
        # System metrics
        self.system_metrics = {
            'total_processed': 1247,
            'active_transcoders': 3,
            'queue_length': 12,
            'processing_speed': 2.4,
            'uptime': '2h 34m',
            'system_health': 94
        }
        
        self.setup_routes()
    
    def setup_routes(self):
        @self.app.route('/')
        def main_ui():
            return render_template_string(self.get_professional_html())
        
        @self.app.route('/api/skills')
        def get_skills():
            return jsonify(self.skills_status)
        
        @self.app.route('/api/metrics')
        def get_metrics():
            return jsonify(self.system_metrics)
        
        @self.app.route('/api/toggle_skill/<skill_name>')
        def toggle_skill(skill_name):
            if skill_name in self.skills_status:
                self.skills_status[skill_name]['active'] = not self.skills_status[skill_name]['active']
                self.skills_status[skill_name]['last_used'] = time.time()
                return jsonify({'success': True, 'active': self.skills_status[skill_name]['active']})
            return jsonify({'success': False})
    
    def get_professional_html(self):
        return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>◯ 0CORE - Professional Dashboard</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        :root {
            --primary: #09090b;
            --accent: #00d4ff;
            --success: #10B981;
            --warning: #F59E0B;
            --white: #ffffff;
        }
        
        body {
            background: linear-gradient(135deg, var(--primary) 0%, #1a1a1a 100%);
            font-family: 'Inter', system-ui, sans-serif;
        }
        
        .skill-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            transition: all 0.3s ease;
        }
        
        .skill-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 30px rgba(0, 212, 255, 0.2);
        }
        
        .skill-active {
            border-color: var(--accent);
            background: rgba(0, 212, 255, 0.1);
        }
        
        .proficiency-bar {
            background: rgba(255, 255, 255, 0.1);
            height: 6px;
            border-radius: 3px;
            overflow: hidden;
        }
        
        .proficiency-fill {
            height: 100%;
            background: linear-gradient(90deg, var(--accent), var(--success));
            transition: width 0.5s ease;
        }
        
        .metric-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .toggle-switch {
            position: relative;
            width: 48px;
            height: 24px;
            background: rgba(255, 255, 255, 0.2);
            border-radius: 12px;
            cursor: pointer;
            transition: background 0.3s ease;
        }
        
        .toggle-switch.active {
            background: var(--accent);
        }
        
        .toggle-switch::after {
            content: '';
            position: absolute;
            top: 2px;
            left: 2px;
            width: 20px;
            height: 20px;
            background: white;
            border-radius: 50%;
            transition: transform 0.3s ease;
        }
        
        .toggle-switch.active::after {
            transform: translateX(24px);
        }
    </style>
</head>
<body class="text-white min-h-screen">
    <div class="container mx-auto px-6 py-8">
        <!-- Header -->
        <header class="mb-8">
            <h1 class="text-4xl font-bold text-center mb-2" style="color: var(--accent);">◯ 0CORE</h1>
            <p class="text-center text-gray-400">Professional Skills Dashboard</p>
        </header>
        
        <!-- System Metrics -->
        <div class="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-6 gap-4 mb-8">
            <div class="metric-card p-4 rounded-lg">
                <div class="text-2xl font-bold text-blue-400" id="total-processed">1247</div>
                <div class="text-sm text-gray-400">Total Processed</div>
            </div>
            <div class="metric-card p-4 rounded-lg">
                <div class="text-2xl font-bold text-green-400" id="active-transcoders">3</div>
                <div class="text-sm text-gray-400">Active Transcoders</div>
            </div>
            <div class="metric-card p-4 rounded-lg">
                <div class="text-2xl font-bold text-yellow-400" id="queue-length">12</div>
                <div class="text-sm text-gray-400">Queue Length</div>
            </div>
            <div class="metric-card p-4 rounded-lg">
                <div class="text-2xl font-bold text-purple-400" id="processing-speed">2.4x</div>
                <div class="text-sm text-gray-400">Processing Speed</div>
            </div>
            <div class="metric-card p-4 rounded-lg">
                <div class="text-2xl font-bold text-cyan-400" id="uptime">2h 34m</div>
                <div class="text-sm text-gray-400">Uptime</div>
            </div>
            <div class="metric-card p-4 rounded-lg">
                <div class="text-2xl font-bold text-emerald-400" id="system-health">94%</div>
                <div class="text-sm text-gray-400">System Health</div>
            </div>
        </div>
        
        <!-- Skills Grid -->
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            <div class="skill-card p-6 rounded-lg" data-skill="transcription_master">
                <div class="flex justify-between items-start mb-4">
                    <div>
                        <h3 class="text-xl font-semibold mb-1">🎙️ Transcription Master</h3>
                        <p class="text-sm text-gray-400">Orchestrate multiple transcription engines</p>
                    </div>
                    <div class="toggle-switch active" onclick="toggleSkill('transcription_master')"></div>
                </div>
                <div class="mb-2">
                    <div class="flex justify-between text-sm mb-1">
                        <span>Proficiency</span>
                        <span class="proficiency-text">85%</span>
                    </div>
                    <div class="proficiency-bar">
                        <div class="proficiency-fill" style="width: 85%"></div>
                    </div>
                </div>
                <div class="text-xs text-gray-500">Last used: 2 minutes ago</div>
            </div>
            
            <div class="skill-card p-6 rounded-lg" data-skill="nlp_analyst">
                <div class="flex justify-between items-start mb-4">
                    <div>
                        <h3 class="text-xl font-semibold mb-1">🧠 NLP Analyst</h3>
                        <p class="text-sm text-gray-400">Analyze text with natural language processing</p>
                    </div>
                    <div class="toggle-switch active" onclick="toggleSkill('nlp_analyst')"></div>
                </div>
                <div class="mb-2">
                    <div class="flex justify-between text-sm mb-1">
                        <span>Proficiency</span>
                        <span class="proficiency-text">72%</span>
                    </div>
                    <div class="proficiency-bar">
                        <div class="proficiency-fill" style="width: 72%"></div>
                    </div>
                </div>
                <div class="text-xs text-gray-500">Last used: 1 hour ago</div>
            </div>
            
            <div class="skill-card p-6 rounded-lg" data-skill="workflow_orchestrator">
                <div class="flex justify-between items-start mb-4">
                    <div>
                        <h3 class="text-xl font-semibold mb-1">🔄 Workflow Orchestrator</h3>
                        <p class="text-sm text-gray-400">Create and manage N8N workflows</p>
                    </div>
                    <div class="toggle-switch" onclick="toggleSkill('workflow_orchestrator')"></div>
                </div>
                <div class="mb-2">
                    <div class="flex justify-between text-sm mb-1">
                        <span>Proficiency</span>
                        <span class="proficiency-text">45%</span>
                    </div>
                    <div class="proficiency-bar">
                        <div class="proficiency-fill" style="width: 45%"></div>
                    </div>
                </div>
                <div class="text-xs text-gray-500">Last used: 2 hours ago</div>
            </div>
            
            <div class="skill-card p-6 rounded-lg" data-skill="comfyui_artist">
                <div class="flex justify-between items-start mb-4">
                    <div>
                        <h3 class="text-xl font-semibold mb-1">🎨 ComfyUI Artist</h3>
                        <p class="text-sm text-gray-400">Create AI-generated art and video</p>
                    </div>
                    <div class="toggle-switch active" onclick="toggleSkill('comfyui_artist')"></div>
                </div>
                <div class="mb-2">
                    <div class="flex justify-between text-sm mb-1">
                        <span>Proficiency</span>
                        <span class="proficiency-text">90%</span>
                    </div>
                    <div class="proficiency-bar">
                        <div class="proficiency-fill" style="width: 90%"></div>
                    </div>
                </div>
                <div class="text-xs text-gray-500">Last used: 30 minutes ago</div>
            </div>
            
            <div class="skill-card p-6 rounded-lg" data-skill="data_architect">
                <div class="flex justify-between items-start mb-4">
                    <div>
                        <h3 class="text-xl font-semibold mb-1">🏗️ Data Architect</h3>
                        <p class="text-sm text-gray-400">Design and build data systems</p>
                    </div>
                    <div class="toggle-switch active" onclick="toggleSkill('data_architect')"></div>
                </div>
                <div class="mb-2">
                    <div class="flex justify-between text-sm mb-1">
                        <span>Proficiency</span>
                        <span class="proficiency-text">78%</span>
                    </div>
                    <div class="proficiency-bar">
                        <div class="proficiency-fill" style="width: 78%"></div>
                    </div>
                </div>
                <div class="text-xs text-gray-500">Last used: 15 minutes ago</div>
            </div>
            
            <div class="skill-card p-6 rounded-lg" data-skill="agent_coordinator">
                <div class="flex justify-between items-start mb-4">
                    <div>
                        <h3 class="text-xl font-semibold mb-1">🤖 Agent Coordinator</h3>
                        <p class="text-sm text-gray-400">Coordinate multiple AI agents</p>
                    </div>
                    <div class="toggle-switch" onclick="toggleSkill('agent_coordinator')"></div>
                </div>
                <div class="mb-2">
                    <div class="flex justify-between text-sm mb-1">
                        <span>Proficiency</span>
                        <span class="proficiency-text">60%</span>
                    </div>
                    <div class="proficiency-bar">
                        <div class="proficiency-fill" style="width: 60%"></div>
                    </div>
                </div>
                <div class="text-xs text-gray-500">Last used: 4 hours ago</div>
            </div>
            
            <div class="skill-card p-6 rounded-lg" data-skill="youtube_processor">
                <div class="flex justify-between items-start mb-4">
                    <div>
                        <h3 class="text-xl font-semibold mb-1">📥 YouTube Processor</h3>
                        <p class="text-sm text-gray-400">Process YouTube content automatically</p>
                    </div>
                    <div class="toggle-switch active" onclick="toggleSkill('youtube_processor')"></div>
                </div>
                <div class="mb-2">
                    <div class="flex justify-between text-sm mb-1">
                        <span>Proficiency</span>
                        <span class="proficiency-text">95%</span>
                    </div>
                    <div class="proficiency-bar">
                        <div class="proficiency-fill" style="width: 95%"></div>
                    </div>
                </div>
                <div class="text-xs text-gray-500">Last used: Just now</div>
            </div>
            
            <div class="skill-card p-6 rounded-lg" data-skill="math_wizard">
                <div class="flex justify-between items-start mb-4">
                    <div>
                        <h3 class="text-xl font-semibold mb-1">🔢 Math Wizard</h3>
                        <p class="text-sm text-gray-400">Advanced mathematical computations</p>
                    </div>
                    <div class="toggle-switch" onclick="toggleSkill('math_wizard')"></div>
                </div>
                <div class="mb-2">
                    <div class="flex justify-between text-sm mb-1">
                        <span>Proficiency</span>
                        <span class="proficiency-text">55%</span>
                    </div>
                    <div class="proficiency-bar">
                        <div class="proficiency-fill" style="width: 55%"></div>
                    </div>
                </div>
                <div class="text-xs text-gray-500">Last used: 3 hours ago</div>
            </div>
            
            <div class="skill-card p-6 rounded-lg" data-skill="research_scholar">
                <div class="flex justify-between items-start mb-4">
                    <div>
                        <h3 class="text-xl font-semibold mb-1">📚 Research Scholar</h3>
                        <p class="text-sm text-gray-400">Deep research and analysis</p>
                    </div>
                    <div class="toggle-switch active" onclick="toggleSkill('research_scholar')"></div>
                </div>
                <div class="mb-2">
                    <div class="flex justify-between text-sm mb-1">
                        <span>Proficiency</span>
                        <span class="proficiency-text">68%</span>
                    </div>
                    <div class="proficiency-bar">
                        <div class="proficiency-fill" style="width: 68%"></div>
                    </div>
                </div>
                <div class="text-xs text-gray-500">Last used: 90 minutes ago</div>
            </div>
            
            <div class="skill-card p-6 rounded-lg" data-skill="automation_expert">
                <div class="flex justify-between items-start mb-4">
                    <div>
                        <h3 class="text-xl font-semibold mb-1">⚡ Automation Expert</h3>
                        <p class="text-sm text-gray-400">Master automation systems</p>
                    </div>
                    <div class="toggle-switch active" onclick="toggleSkill('automation_expert')"></div>
                </div>
                <div class="mb-2">
                    <div class="flex justify-between text-sm mb-1">
                        <span>Proficiency</span>
                        <span class="proficiency-text">88%</span>
                    </div>
                    <div class="proficiency-bar">
                        <div class="proficiency-fill" style="width: 88%"></div>
                    </div>
                </div>
                <div class="text-xs text-gray-500">Last used: 45 minutes ago</div>
            </div>
        </div>
    </div>
    
    <script>
        async function toggleSkill(skillName) {
            try {
                const response = await fetch(`/api/toggle_skill/${skillName}`);
                const result = await response.json();
                
                if (result.success) {
                    updateSkillStatus(skillName, result.active);
                }
            } catch (error) {
                console.error('Failed to toggle skill:', error);
            }
        }
        
        function updateSkillStatus(skillName, isActive) {
            const skillCard = document.querySelector(`[data-skill="${skillName}"]`);
            const toggleSwitch = skillCard.querySelector('.toggle-switch');
            
            if (isActive) {
                skillCard.classList.add('skill-active');
                toggleSwitch.classList.add('active');
            } else {
                skillCard.classList.remove('skill-active');
                toggleSwitch.classList.remove('active');
            }
        }
        
        // Update metrics periodically
        setInterval(async () => {
            try {
                const response = await fetch('/api/metrics');
                const metrics = await response.json();
                
                document.getElementById('total-processed').textContent = metrics.total_processed;
                document.getElementById('active-transcoders').textContent = metrics.active_transcoders;
                document.getElementById('queue-length').textContent = metrics.queue_length;
                document.getElementById('processing-speed').textContent = metrics.processing_speed + 'x';
                document.getElementById('uptime').textContent = metrics.uptime;
                document.getElementById('system-health').textContent = metrics.system_health + '%';
            } catch (error) {
                console.error('Failed to update metrics:', error);
            }
        }, 5000);
        
        // Initialize skill states
        document.addEventListener('DOMContentLoaded', () => {
            fetch('/api/skills')
                .then(response => response.json())
                .then(skills => {
                    Object.entries(skills).forEach(([skillName, skillData]) => {
                        updateSkillStatus(skillName, skillData.active);
                    });
                });
        });
    </script>
</body>
</html>
        '''
    
    def start_professional_ui(self):
        print("🎯 STARTING 0CORE PROFESSIONAL UI")
        print("=" * 40)
        print("Clean skills dashboard - no gaming")
        print("🌐 Opening at: http://localhost:5002")
        self.app.run(host='0.0.0.0', port=5002, debug=False)

def main():
    ui = ProfessionalUISystem()
    ui.start_professional_ui()

if __name__ == "__main__":
    main()
