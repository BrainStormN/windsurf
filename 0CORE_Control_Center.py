#!/usr/bin/env python3
"""
0CORE UNIFIED CONTROL CENTER
Single Desktop Application - No Command Prompts
Executable-style Program with Proper Icon
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import subprocess
import threading
import time
import json
import os
from pathlib import Path
import webbrowser

class CoreControlCenter:
    """Main 0CORE Desktop Application"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("0CORE Control Center")
        self.root.geometry("1400x900")
        self.root.configure(bg='#0f0f0f')
        
        # Set window icon
        self.set_window_icon()
        
        # Prevent command prompt window on Windows
        self.root.option_add('*Dialog.msg.font', 'Arial 10')
        
        # Data
        self.workspace = Path(__file__).parent
        self.running_services = {}
        self.goals_data = self.load_goals()
        
        self.setup_ui()
        
    def set_window_icon(self):
        """Set proper window icon"""
        try:
            # Try to use existing icon
            icon_path = self.workspace / "0core.ico"
            if icon_path.exists():
                self.root.iconbitmap(str(icon_path))
        except:
            pass
    
    def load_goals(self):
        """Load goals and hierarchy data"""
        return {
            "primary": "Build 0CORE Ecosystem - AI Automation Platform",
            "categories": {
                "Core Infrastructure": [
                    "OpenClaw Gateway (port 18789)",
                    "Ollama AI Backend (port 11434)",
                    "Authentication & Security",
                    "System Health Monitoring"
                ],
                "AI Services": [
                    "ChatGPT Desktop Integration (port 5005)",
                    "GitHub Copilot Bridge (port 5006)",
                    "Unified AI Router (port 5007)",
                    "NLP Analysis Agent",
                    "Transcription Master Agent"
                ],
                "Workflow Automation": [
                    "N8N Workflow Engine (port 5678)",
                    "YouTube Content Pipeline",
                    "Multi-Engine Transcription",
                    "Data Processing Orchestration"
                ],
                "Media & Art": [
                    "ComfyUI Studio (port 8188)",
                    "AI Art Generation",
                    "Video Processing",
                    "Media Asset Creation"
                ],
                "Knowledge Systems": [
                    "RAG Knowledge Retrieval",
                    "Research Scholar Agent",
                    "Document Analysis",
                    "Data Architect Skills"
                ],
                "Business & Revenue": [
                    "Ecosystem Monetization Engine",
                    "Business Data Integration",
                    "Revenue Generation Systems",
                    "Life Organization Platform"
                ]
            }
        }
    
    def setup_ui(self):
        """Setup the main user interface"""
        
        # Header
        header = tk.Frame(self.root, bg='#0f0f0f', height=80)
        header.pack(fill='x', padx=20, pady=10)
        
        tk.Label(header, text="0CORE", font=('Arial', 36, 'bold'), 
                fg='#00d4ff', bg='#0f0f0f').pack(side='left')
        
        tk.Label(header, text="Control Center", font=('Arial', 14), 
                fg='#888888', bg='#0f0f0f').pack(side='left', padx=20)
        
        # Status bar
        self.status_frame = tk.Frame(self.root, bg='#1a1a1a', height=60)
        self.status_frame.pack(fill='x', padx=20, pady=5)
        
        self.status_labels = {}
        services = [
            ('openclaw', 'OpenClaw', '#10b981'),
            ('ollama', 'Ollama', '#10b981'),
            ('chatgpt', 'ChatGPT', '#8b5cf6'),
            ('copilot', 'Copilot', '#10b981'),
            ('n8n', 'N8N', '#f59e0b'),
            ('comfyui', 'ComfyUI', '#ec4899')
        ]
        
        for i, (key, name, color) in enumerate(services):
            frame = tk.Frame(self.status_frame, bg='#1a1a1a')
            frame.pack(side='left', padx=20)
            
            dot = tk.Canvas(frame, width=12, height=12, bg='#1a1a1a', 
                           highlightthickness=0)
            dot.pack(side='left')
            dot.create_oval(2, 2, 10, 10, fill=color, outline='')
            
            lbl = tk.Label(frame, text=f"{name}: Ready", font=('Arial', 10),
                          fg='white', bg='#1a1a1a')
            lbl.pack(side='left', padx=5)
            self.status_labels[key] = lbl
        
        # Main content area
        content = tk.Frame(self.root, bg='#0f0f0f')
        content.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Left panel - Quick Launch
        left_panel = tk.Frame(content, bg='#1a1a1a', width=300)
        left_panel.pack(side='left', fill='y', padx=(0, 10))
        left_panel.pack_propagate(False)
        
        tk.Label(left_panel, text="QUICK LAUNCH", font=('Arial', 14, 'bold'),
                fg='#00d4ff', bg='#1a1a1a').pack(pady=20)
        
        launch_buttons = [
            ("Start ALL Services", self.start_all_services, '#00d4ff'),
            ("OpenClaw Dashboard", self.open_openclaw, '#10b981'),
            ("ChatGPT Bridge", self.start_chatgpt_bridge, '#8b5cf6'),
            ("Copilot Bridge", self.start_copilot_bridge, '#10b981'),
            ("N8N Workflows", self.open_n8n, '#f59e0b'),
            ("ComfyUI Studio", self.open_comfyui, '#ec4899'),
            ("Unified Dashboard", self.open_dashboard, '#00d4ff'),
        ]
        
        for text, command, color in launch_buttons:
            btn = tk.Button(left_panel, text=text, command=command,
                          bg=color, fg='white', font=('Arial', 11, 'bold'),
                          relief='flat', padx=20, pady=10, cursor='hand2')
            btn.pack(fill='x', padx=20, pady=5)
            btn.bind('<Enter>', lambda e, b=btn: b.configure(bg=self.lighten_color(color)))
            btn.bind('<Leave>', lambda e, b=btn, c=color: b.configure(bg=c))
        
        # Center panel - Goals & Hierarchy
        center_panel = tk.Frame(content, bg='#1a1a1a')
        center_panel.pack(side='left', fill='both', expand=True)
        
        tk.Label(center_panel, text="GOALS & HIERARCHY", font=('Arial', 14, 'bold'),
                fg='#00d4ff', bg='#1a1a1a').pack(pady=20)
        
        # Primary goal
        goal_frame = tk.Frame(center_panel, bg='#2a2a2a', padx=15, pady=15)
        goal_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(goal_frame, text="PRIMARY GOAL", font=('Arial', 10),
                fg='#888888', bg='#2a2a2a').pack(anchor='w')
        tk.Label(goal_frame, text=self.goals_data['primary'], 
                font=('Arial', 12, 'bold'), fg='#ffffff', bg='#2a2a2a',
                wraplength=500).pack(anchor='w', pady=5)
        
        # Categories
        for category, items in self.goals_data['categories'].items():
            cat_frame = tk.LabelFrame(center_panel, text=category, 
                                     font=('Arial', 11, 'bold'),
                                     fg='#00d4ff', bg='#1a1a1a', 
                                     padx=10, pady=10)
            cat_frame.pack(fill='x', padx=20, pady=5)
            
            for item in items:
                item_frame = tk.Frame(cat_frame, bg='#1a1a1a')
                item_frame.pack(fill='x', pady=2)
                
                tk.Label(item_frame, text="  •", fg='#10b981', bg='#1a1a1a').pack(side='left')
                tk.Label(item_frame, text=item, fg='#cccccc', bg='#1a1a1a',
                        font=('Arial', 10)).pack(side='left', padx=5)
        
        # Right panel - Tools & Logs
        right_panel = tk.Frame(content, bg='#1a1a1a', width=350)
        right_panel.pack(side='right', fill='y', padx=(10, 0))
        right_panel.pack_propagate(False)
        
        tk.Label(right_panel, text="TOOLS", font=('Arial', 14, 'bold'),
                fg='#00d4ff', bg='#1a1a1a').pack(pady=20)
        
        tools = [
            ("Business Ingestion", self.start_business_ingestion),
            ("Life Organization", self.start_life_org),
            ("Transcription Orchestrator", self.start_transcriber),
            ("Gamified UI", self.start_gamified_ui),
            ("Professional UI", self.start_professional_ui),
            ("Desktop App", self.start_desktop_app),
        ]
        
        for text, command in tools:
            btn = tk.Button(right_panel, text=text, command=command,
                          bg='#2a2a2a', fg='white', font=('Arial', 10),
                          relief='flat', padx=15, pady=8, cursor='hand2')
            btn.pack(fill='x', padx=20, pady=3)
        
        # Log area
        tk.Label(right_panel, text="SYSTEM LOG", font=('Arial', 12, 'bold'),
                fg='#888888', bg='#1a1a1a').pack(pady=(30, 10))
        
        self.log_area = scrolledtext.ScrolledText(right_panel, height=15,
                                                  bg='#0f0f0f', fg='#10b981',
                                                  font=('Consolas', 9),
                                                  relief='flat')
        self.log_area.pack(fill='both', expand=True, padx=20, pady=10)
        self.log_area.insert('end', "0CORE Control Center initialized\n")
        self.log_area.insert('end', "All systems ready to launch\n")
        
        # Bottom bar
        bottom = tk.Frame(self.root, bg='#0f0f0f', height=40)
        bottom.pack(fill='x', padx=20, pady=10)
        
        tk.Label(bottom, text="Double-click any button to launch", 
                font=('Arial', 10), fg='#666666', bg='#0f0f0f').pack(side='left')
        
        tk.Button(bottom, text="Create Desktop Shortcut", 
                 command=self.create_desktop_shortcut,
                 bg='#10b981', fg='white', font=('Arial', 10, 'bold'),
                 relief='flat', padx=20).pack(side='right')
        
        tk.Button(bottom, text="Exit", command=self.root.quit,
                 bg='#ef4444', fg='white', font=('Arial', 10, 'bold'),
                 relief='flat', padx=20).pack(side='right', padx=10)
    
    def lighten_color(self, hex_color):
        """Lighten a hex color"""
        # Simple lightening - just return a lighter variant
        color_map = {
            '#00d4ff': '#33ddff',
            '#10b981': '#34d399',
            '#8b5cf6': '#a78bfa',
            '#f59e0b': '#fbbf24',
            '#ec4899': '#f472b6'
        }
        return color_map.get(hex_color, hex_color)
    
    def log(self, message):
        """Add message to log"""
        timestamp = time.strftime("%H:%M:%S")
        self.log_area.insert('end', f"[{timestamp}] {message}\n")
        self.log_area.see('end')
    
    # Service launch methods
    def start_all_services(self):
        """Start all backend services"""
        self.log("Starting all services...")
        threading.Thread(target=self._start_all, daemon=True).start()
    
    def _start_all(self):
        services = [
            ("ChatGPT Bridge", "chatgpt_desktop_bridge.py", 5005),
            ("Copilot Bridge", "github_copilot_bridge.py", 5006),
            ("Unified Bridge", "unified_ai_bridge.py", 5007),
        ]
        
        for name, script, port in services:
            try:
                self.log(f"Starting {name} on port {port}...")
                subprocess.Popen(
                    ["python", str(self.workspace / script)],
                    creationflags=subprocess.CREATE_NO_WINDOW
                )
                time.sleep(1)
                self.log(f"{name} started successfully")
            except Exception as e:
                self.log(f"Error starting {name}: {e}")
        
        self.log("All services launched!")
    
    def open_openclaw(self):
        webbrowser.open("http://localhost:18789")
        self.log("Opened OpenClaw Dashboard")
    
    def start_chatgpt_bridge(self):
        try:
            subprocess.Popen(
                ["python", str(self.workspace / "chatgpt_desktop_bridge.py")],
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            self.log("ChatGPT Bridge started on port 5005")
        except Exception as e:
            self.log(f"Error: {e}")
    
    def start_copilot_bridge(self):
        try:
            subprocess.Popen(
                ["python", str(self.workspace / "github_copilot_bridge.py")],
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            self.log("Copilot Bridge started on port 5006")
        except Exception as e:
            self.log(f"Error: {e}")
    
    def open_n8n(self):
        webbrowser.open("http://localhost:5678")
        self.log("Opened N8N Workflows")
    
    def open_comfyui(self):
        webbrowser.open("http://localhost:8188")
        self.log("Opened ComfyUI Studio")
    
    def open_dashboard(self):
        dashboard_path = self.workspace / "0CORE_Unified_Dashboard.html"
        webbrowser.open(f"file://{dashboard_path}")
        self.log("Opened Unified Dashboard")
    
    def start_business_ingestion(self):
        try:
            subprocess.Popen(
                ["python", str(self.workspace / "BUSINESS_IDEAS_INGESTION.py")],
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            self.log("Started Business Ingestion System")
        except Exception as e:
            self.log(f"Error: {e}")
    
    def start_life_org(self):
        try:
            subprocess.Popen(
                ["python", str(self.workspace / "LIFE_ORGANIZATION_SYSTEM.py")],
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            self.log("Started Life Organization System")
        except Exception as e:
            self.log(f"Error: {e}")
    
    def start_transcriber(self):
        try:
            subprocess.Popen(
                ["python", str(self.workspace / "ULTIMATE_TRANSCRIBER_ORCHESTRATOR.py")],
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            self.log("Started Transcription Orchestrator")
        except Exception as e:
            self.log(f"Error: {e}")
    
    def start_gamified_ui(self):
        try:
            subprocess.Popen(
                ["python", str(self.workspace / "0CORE_GAMIFIED_UI.py")],
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            webbrowser.open("http://localhost:5001")
            self.log("Started Gamified UI on port 5001")
        except Exception as e:
            self.log(f"Error: {e}")
    
    def start_professional_ui(self):
        try:
            subprocess.Popen(
                ["python", str(self.workspace / "0CORE_PROFESSIONAL_UI.py")],
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            webbrowser.open("http://localhost:5002")
            self.log("Started Professional UI on port 5002")
        except Exception as e:
            self.log(f"Error: {e}")
    
    def start_desktop_app(self):
        try:
            subprocess.Popen(
                ["python", str(self.workspace / "0CORE_DESKTOP_APP.py")],
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            self.log("Started Desktop Application")
        except Exception as e:
            self.log(f"Error: {e}")
    
    def create_desktop_shortcut(self):
        """Create desktop shortcut for this application"""
        try:
            import winshell
            from win32com.client import Dispatch
            
            desktop = winshell.desktop()
            shortcut_path = os.path.join(desktop, "0CORE Control Center.lnk")
            
            shell = Dispatch('WScript.Shell')
            shortcut = shell.CreateShortCut(shortcut_path)
            shortcut.Targetpath = str(self.workspace / "0CORE_Control_Center.py")
            shortcut.WorkingDirectory = str(self.workspace)
            shortcut.IconLocation = str(self.workspace / "0core.ico")
            shortcut.Description = "0CORE Unified Control Center"
            shortcut.save()
            
            self.log("Desktop shortcut created successfully!")
            messagebox.showinfo("Success", "Desktop shortcut created!\n\nYou can now launch 0CORE from your desktop.")
        except Exception as e:
            self.log(f"Error creating shortcut: {e}")
            messagebox.showerror("Error", f"Could not create shortcut:\n{e}")
    
    def run(self):
        """Start the application"""
        self.root.mainloop()

def main():
    app = CoreControlCenter()
    app.run()

if __name__ == "__main__":
    main()
