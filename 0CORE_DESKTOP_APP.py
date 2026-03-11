#!/usr/bin/env python3
"""
0CORE DESKTOP APP - Standalone Application
Custom Icons + Art Agent Integration
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import time
import threading
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import requests
import os

class DesktopApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("0CORE - Professional Dashboard")
        self.root.geometry("1200x800")
        self.root.configure(bg='#09090b')
        
        # Set window icon
        self.create_app_icon()
        
        # Skills data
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
        
        # Art agent integration
        self.art_agent_active = False
        self.current_art_project = None
        
        self.setup_ui()
        self.start_updates()
    
    def create_app_icon(self):
        """Create custom app icon using art agent skills"""
        
        # Create icon directory
        icon_dir = Path(__file__).parent / "icons"
        icon_dir.mkdir(exist_ok=True)
        
        # Generate multiple icon sizes
        icon_sizes = [16, 32, 48, 64, 128, 256]
        
        for size in icon_sizes:
            # Create canvas
            img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)
            
            # Draw 0CORE logo
            center = size // 2
            radius = int(size * 0.3)
            
            # Outer circle
            draw.ellipse([center-radius, center-radius, center+radius, center+radius], 
                        fill=(0, 212, 255, 255), outline=(0, 0, 0, 255), width=max(1, size//32))
            
            # Inner design
            inner_radius = int(radius * 0.6)
            draw.ellipse([center-inner_radius, center-inner_radius, center+inner_radius, center+inner_radius],
                        fill=(9, 9, 11, 255))
            
            # 0CORE text
            try:
                font_size = max(8, size // 8)
                font = ImageFont.truetype("arial.ttf", font_size)
                text = "0CORE"
                bbox = draw.textbbox((0, 0), text, font=font)
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[1]
                text_x = center - text_width // 2
                text_y = center - text_height // 2
                
                draw.text((text_x, text_y), text, fill=(0, 212, 255, 255), font=font)
            except:
                # Fallback if font not available
                draw.text((center-2, center-2), "0", fill=(0, 212, 255, 255))
            
            # Save icon
            icon_path = icon_dir / f"app_icon_{size}x{size}.png"
            img.save(icon_path)
        
        # Set window icon
        try:
            icon_path = icon_dir / "app_icon_32x32.png"
            if icon_path.exists():
                self.root.iconbitmap(str(icon_path))
        except:
            pass  # Fallback if icon setting fails
    
    def setup_ui(self):
        """Setup the desktop UI"""
        
        # Main container
        main_frame = tk.Frame(self.root, bg='#09090b')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        header_frame = tk.Frame(main_frame, bg='#09090b')
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(header_frame, text="◯ 0CORE", 
                              font=('Arial', 24, 'bold'),
                              fg='#00d4ff', bg='#09090b')
        title_label.pack(side=tk.LEFT)
        
        subtitle_label = tk.Label(header_frame, text="Professional Desktop Dashboard",
                                 font=('Arial', 12),
                                 fg='#666666', bg='#09090b')
        subtitle_label.pack(side=tk.LEFT, padx=(20, 0))
        
        # System Metrics Frame
        metrics_frame = tk.Frame(main_frame, bg='#1a1a1a', relief=tk.RIDGE, bd=2)
        metrics_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(metrics_frame, text="SYSTEM METRICS", 
                font=('Arial', 14, 'bold'),
                fg='#00d4ff', bg='#1a1a1a').pack(pady=10)
        
        # Metrics Grid
        metrics_grid = tk.Frame(metrics_frame, bg='#1a1a1a')
        metrics_grid.pack(fill=tk.X, padx=20, pady=10)
        
        self.metric_labels = {}
        metrics = [
            ('total_processed', 'Total Processed', '#4ECDC4'),
            ('active_transcoders', 'Active Transcoders', '#10B981'),
            ('queue_length', 'Queue Length', '#F59E0B'),
            ('processing_speed', 'Processing Speed', '#8B5CF6'),
            ('uptime', 'Uptime', '#06B6D4'),
            ('system_health', 'System Health', '#10B981')
        ]
        
        for i, (key, label, color) in enumerate(metrics):
            frame = tk.Frame(metrics_grid, bg='#1a1a1a')
            frame.grid(row=0, column=i, padx=10, sticky='ew')
            
            tk.Label(frame, text=label, font=('Arial', 10),
                    fg='#999999', bg='#1a1a1a').pack()
            
            value_label = tk.Label(frame, text=str(self.system_metrics[key]),
                                  font=('Arial', 16, 'bold'),
                                  fg=color, bg='#1a1a1a')
            value_label.pack()
            self.metric_labels[key] = value_label
        
        # Skills Frame
        skills_frame = tk.Frame(main_frame, bg='#1a1a1a', relief=tk.RIDGE, bd=2)
        skills_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        tk.Label(skills_frame, text="SKILLS STATUS", 
                font=('Arial', 14, 'bold'),
                fg='#00d4ff', bg='#1a1a1a').pack(pady=10)
        
        # Skills Canvas with Scrollbar
        skills_canvas = tk.Canvas(skills_frame, bg='#1a1a1a', highlightthickness=0)
        scrollbar = ttk.Scrollbar(skills_frame, orient="vertical", command=skills_canvas.yview)
        scrollable_frame = tk.Frame(skills_canvas, bg='#1a1a1a')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: skills_canvas.configure(scrollregion=skills_canvas.bbox("all"))
        )
        
        skills_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        skills_canvas.configure(yscrollcommand=scrollbar.set)
        
        # Skills Grid
        self.skill_widgets = {}
        skills_info = {
            'transcription_master': ('🎙️ Transcription Master', 'Orchestrate multiple transcription engines'),
            'nlp_analyst': ('🧠 NLP Analyst', 'Analyze text with natural language processing'),
            'workflow_orchestrator': ('🔄 Workflow Orchestrator', 'Create and manage N8N workflows'),
            'comfyui_artist': ('🎨 ComfyUI Artist', 'Create AI-generated art and video'),
            'data_architect': ('🏗️ Data Architect', 'Design and build data systems'),
            'agent_coordinator': ('🤖 Agent Coordinator', 'Coordinate multiple AI agents'),
            'youtube_processor': ('📥 YouTube Processor', 'Process YouTube content automatically'),
            'math_wizard': ('🔢 Math Wizard', 'Advanced mathematical computations'),
            'research_scholar': ('📚 Research Scholar', 'Deep research and analysis'),
            'automation_expert': ('⚡ Automation Expert', 'Master automation systems')
        }
        
        for i, (skill_id, (title, desc)) in enumerate(skills_info.items()):
            row = i // 2
            col = i % 2
            
            skill_frame = tk.Frame(scrollable_frame, bg='#2a2a2a', relief=tk.RIDGE, bd=1)
            skill_frame.grid(row=row, column=col, padx=10, pady=10, sticky='ew')
            
            # Header
            header_frame = tk.Frame(skill_frame, bg='#2a2a2a')
            header_frame.pack(fill=tk.X, padx=15, pady=10)
            
            # Title and Toggle
            title_frame = tk.Frame(header_frame, bg='#2a2a2a')
            title_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            tk.Label(title_frame, text=title, font=('Arial', 12, 'bold'),
                    fg='#ffffff', bg='#2a2a2a').pack(anchor='w')
            
            tk.Label(title_frame, text=desc, font=('Arial', 9),
                    fg='#999999', bg='#2a2a2a').pack(anchor='w')
            
            # Toggle Switch
            toggle_var = tk.BooleanVar(value=self.skills_status[skill_id]['active'])
            toggle_switch = tk.Checkbutton(header_frame, variable=toggle_var,
                                         command=lambda s=skill_id, v=toggle_var: self.toggle_skill(s, v),
                                         bg='#2a2a2a', fg='#00d4ff',
                                         selectcolor='#00d4ff',
                                         activebackground='#2a2a2a',
                                         activeforeground='#00d4ff')
            toggle_switch.pack(side=tk.RIGHT)
            
            # Proficiency Bar
            prof_frame = tk.Frame(skill_frame, bg='#2a2a2a')
            prof_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
            
            prof_label = tk.Label(prof_frame, text=f"Proficiency: {self.skills_status[skill_id]['proficiency']}%",
                                font=('Arial', 9), fg='#999999', bg='#2a2a2a')
            prof_label.pack(anchor='w')
            
            # Progress bar
            progress_frame = tk.Frame(prof_frame, bg='#333333', height=8)
            progress_frame.pack(fill=tk.X, pady=(5, 0))
            progress_frame.pack_propagate(False)
            
            fill_width = int(300 * (self.skills_status[skill_id]['proficiency'] / 100))
            fill_frame = tk.Frame(progress_frame, bg='#00d4ff', height=8)
            fill_frame.place(x=0, y=0, width=fill_width, height=8)
            
            # Last used
            last_used = self.get_time_ago(self.skills_status[skill_id]['last_used'])
            last_label = tk.Label(prof_frame, text=f"Last used: {last_used}",
                                font=('Arial', 8), fg='#666666', bg='#2a2a2a')
            last_label.pack(anchor='w', pady=(2, 0))
            
            self.skill_widgets[skill_id] = {
                'toggle': toggle_var,
                'progress_fill': fill_frame,
                'progress_frame': progress_frame,
                'last_used': last_label
            }
        
        # Configure grid weights
        for i in range(2):
            scrollable_frame.grid_columnconfigure(i, weight=1)
        
        skills_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Art Agent Integration Frame
        art_frame = tk.Frame(main_frame, bg='#1a1a1a', relief=tk.RIDGE, bd=2)
        art_frame.pack(fill=tk.X)
        
        tk.Label(art_frame, text="ART AGENT INTEGRATION", 
                font=('Arial', 14, 'bold'),
                fg='#00d4ff', bg='#1a1a1a').pack(pady=10)
        
        art_controls = tk.Frame(art_frame, bg='#1a1a1a')
        art_controls.pack(fill=tk.X, padx=20, pady=10)
        
        self.art_status_label = tk.Label(art_controls, text="Art Agent: Inactive",
                                        font=('Arial', 12),
                                        fg='#999999', bg='#1a1a1a')
        self.art_status_label.pack(side=tk.LEFT)
        
        art_button = tk.Button(art_controls, text="Start Art Agent",
                               command=self.toggle_art_agent,
                               bg='#00d4ff', fg='#09090b',
                               font=('Arial', 10, 'bold'),
                               relief=tk.RAISED, bd=2)
        art_button.pack(side=tk.RIGHT, padx=10)
        
        # Status Bar
        self.status_bar = tk.Label(main_frame, text="0CORE Desktop App - Ready",
                                  font=('Arial', 9),
                                  fg='#666666', bg='#09090b',
                                  relief=tk.SUNKEN, anchor='w')
        self.status_bar.pack(fill=tk.X, pady=(10, 0))
    
    def toggle_skill(self, skill_id, toggle_var):
        """Toggle skill on/off"""
        is_active = toggle_var.get()
        self.skills_status[skill_id]['active'] = is_active
        self.skills_status[skill_id]['last_used'] = time.time()
        
        # Update UI
        if is_active:
            self.update_status(f"Activated: {skill_id.replace('_', ' ').title()}")
        else:
            self.update_status(f"Deactivated: {skill_id.replace('_', ' ').title()}")
    
    def toggle_art_agent(self):
        """Toggle art agent integration"""
        self.art_agent_active = not self.art_agent_active
        
        if self.art_agent_active:
            self.art_status_label.config(text="Art Agent: Active", fg='#10B981')
            self.update_status("Art Agent started - Ready for media content processing")
            self.start_art_agent_demo()
        else:
            self.art_status_label.config(text="Art Agent: Inactive", fg='#999999')
            self.update_status("Art Agent stopped")
    
    def start_art_agent_demo(self):
        """Demonstrate art agent capabilities"""
        def art_demo():
            if not self.art_agent_active:
                return
            
            art_projects = [
                "Generating AI artwork...",
                "Processing video content...",
                "Creating media assets...",
                "Designing visual elements...",
                "Optimizing graphics..."
            ]
            
            for project in art_projects:
                if self.art_agent_active:
                    self.update_status(f"Art Agent: {project}")
                    time.sleep(3)
            
            if self.art_agent_active:
                self.update_status("Art Agent: Demo completed - Ready for projects")
        
        thread = threading.Thread(target=art_demo, daemon=True)
        thread.start()
    
    def get_time_ago(self, timestamp):
        """Get human readable time ago"""
        seconds_ago = time.time() - timestamp
        
        if seconds_ago < 60:
            return "Just now"
        elif seconds_ago < 3600:
            minutes = int(seconds_ago / 60)
            return f"{minutes} minute{'s' if minutes != 1 else ''} ago"
        elif seconds_ago < 86400:
            hours = int(seconds_ago / 3600)
            return f"{hours} hour{'s' if hours != 1 else ''} ago"
        else:
            days = int(seconds_ago / 86400)
            return f"{days} day{'s' if days != 1 else ''} ago"
    
    def update_status(self, message):
        """Update status bar"""
        self.status_bar.config(text=message)
    
    def update_metrics(self):
        """Update system metrics"""
        # Simulate metric changes
        self.system_metrics['total_processed'] += 1
        self.system_metrics['queue_length'] = max(0, self.system_metrics['queue_length'] + (1 if time.time() % 10 < 5 else -1))
        self.system_metrics['processing_speed'] = round(2.0 + (time.time() % 2), 1)
        
        # Update UI
        self.metric_labels['total_processed'].config(text=str(self.system_metrics['total_processed']))
        self.metric_labels['queue_length'].config(text=str(self.system_metrics['queue_length']))
        self.metric_labels['processing_speed'].config(text=f"{self.system_metrics['processing_speed']}x")
    
    def start_updates(self):
        """Start background updates"""
        def update_loop():
            while True:
                self.update_metrics()
                time.sleep(5)
        
        thread = threading.Thread(target=update_loop, daemon=True)
        thread.start()
    
    def run(self):
        """Run the desktop app"""
        self.update_status("0CORE Desktop App - Ready")
        self.root.mainloop()

def main():
    app = DesktopApp()
    app.run()

if __name__ == "__main__":
    main()
