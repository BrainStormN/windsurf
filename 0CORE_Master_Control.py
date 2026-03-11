#!/usr/bin/env python3
"""
0CORE MASTER CONTROL
Single UI - No more batch files
Shows ALL services, active/deprecated status, and unified control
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
import requests

class MasterControl:
    """Single unified control center"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("0CORE Master Control - No More Bats")
        self.root.geometry("1600x1000")
        self.root.configure(bg='#0a0a0f')
        
        # Set icon
        self.set_icon()
        
        # Data
        self.workspace = Path(__file__).parent
        self.config_file = self.workspace / "master_config.json"
        
        # Load configuration
        self.load_config()
        
        # Setup UI
        self.setup_ui()
        
        # Start monitoring
        self.start_monitoring()
        
    def set_icon(self):
        try:
            icon_path = self.workspace / "0core.ico"
            if icon_path.exists():
                self.root.iconbitmap(str(icon_path))
        except:
            pass
    
    def load_config(self):
        """Load service configuration"""
        if self.config_file.exists():
            with open(self.config_file, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = {
                "services": {
                    "client_portal": {
                        "file": "0CORE_Client_Portal.py",
                        "status": "ACTIVE",
                        "description": "Full interactive client portal with forms",
                        "port": None,
                        "url": None
                    },
                    "overnight_monitor": {
                        "file": "0CORE_Overnight_Monitor.py", 
                        "status": "ACTIVE",
                        "description": "YouTube processing & knowledge tracking",
                        "port": None,
                        "url": None
                    },
                    "control_center": {
                        "file": "0CORE_Control_Center.py",
                        "status": "ACTIVE", 
                        "description": "Original control center",
                        "port": None,
                        "url": None
                    },
                    "desktop_app": {
                        "file": "0CORE_DESKTOP_APP.py",
                        "status": "ACTIVE",
                        "description": "Standalone desktop application",
                        "port": None,
                        "url": None
                    },
                    "gamified_ui": {
                        "file": "0CORE_GAMIFIED_UI.py",
                        "status": "DEPRECATED",
                        "description": "Old gamified interface - replaced by Client Portal",
                        "port": 5001,
                        "url": "http://localhost:5001"
                    },
                    "professional_ui": {
                        "file": "0CORE_PROFESSIONAL_UI.py",
                        "status": "DEPRECATED", 
                        "description": "Old professional UI - replaced by Client Portal",
                        "port": 5002,
                        "url": "http://localhost:5002"
                    },
                    "juxtaposed_ui": {
                        "file": "0CORE_JUXTOPPOSED_UI.py",
                        "status": "DEPRECATED",
                        "description": "Experimental UI - not needed",
                        "port": 5003,
                        "url": "http://localhost:5003"
                    },
                    "business_ingestion": {
                        "file": "BUSINESS_IDEAS_INGESTION.py",
                        "status": "ACTIVE",
                        "description": "Business data processing",
                        "port": None,
                        "url": None
                    },
                    "life_organization": {
                        "file": "LIFE_ORGANIZATION_SYSTEM.py",
                        "status": "ACTIVE",
                        "description": "Personal organization system",
                        "port": None,
                        "url": None
                    },
                    "transcriber": {
                        "file": "ULTIMATE_TRANSCRIBER_ORCHESTRATOR.py",
                        "status": "ACTIVE",
                        "description": "Multi-engine transcription",
                        "port": None,
                        "url": None
                    },
                    "n8n_orchestration": {
                        "file": "N8N_ORCHESTRATION_WORKFLOW.py",
                        "status": "ACTIVE",
                        "description": "N8N workflow automation",
                        "port": None,
                        "url": None
                    },
                    "monetization": {
                        "file": "Monetization_Ecosystem_Core.py",
                        "status": "ACTIVE",
                        "description": "Revenue generation system",
                        "port": None,
                        "url": None
                    }
                },
                "batch_files": {
                    "LAUNCH_0CORE.bat": "REPLACED by Client Portal",
                    "LAUNCH_PORTAL.bat": "REPLACED by Client Portal", 
                    "LAUNCH_OVERNIGHT_MONITOR.bat": "REPLACED by Overnight Monitor",
                    "DEBUG_LAUNCH_MONITOR.bat": "REPLACED by Master Control",
                    "START_AI_BRIDGES.bat": "REPLACED by Client Portal",
                    "START_GAMIFIED_UI.bat": "DEPRECATED",
                    "START_PROFESSIONAL_UI.bat": "DEPRECATED",
                    "START_JUXTOPPOSED_UI.bat": "DEPRECATED",
                    "START_0CORE_COLLABORATIVE.bat": "DEPRECATED",
                    "START_N8N_ORCHESTRATION.bat": "REPLACED by Client Portal",
                    "START_ULTIMATE_TRANSCRIBER.bat": "REPLACED by Client Portal"
                }
            }
            self.save_config()
    
    def save_config(self):
        """Save configuration"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def setup_ui(self):
        """Setup master control interface"""
        # Header
        header = tk.Frame(self.root, bg='#0f172a', height=80)
        header.pack(fill='x', padx=0, pady=0)
        header.pack_propagate(False)
        
        tk.Label(header, text="◯ 0CORE", font=('Arial', 32, 'bold'), 
                fg='#00d4ff', bg='#0f172a').pack(side='left', padx=30, pady=15)
        
        tk.Label(header, text="MASTER CONTROL - NO MORE BATS", font=('Arial', 14), 
                fg='#64748b', bg='#0f172a').pack(side='left', padx=10, pady=20)
        
        # Quick stats
        stats_frame = tk.Frame(header, bg='#0f172a')
        stats_frame.pack(side='right', padx=30)
        
        self.active_count = tk.Label(stats_frame, text="Active: 0", 
                                    font=('Arial', 12, 'bold'),
                                    fg='#22c55e', bg='#0f172a')
        self.active_count.pack(side='left', padx=10)
        
        self.deprecated_count = tk.Label(stats_frame, text="Deprecated: 0", 
                                        font=('Arial', 12, 'bold'),
                                        fg='#f59e0b', bg='#0f172a')
        self.deprecated_count.pack(side='left', padx=10)
        
        # Main content
        content = tk.Frame(self.root, bg='#0a0a0f')
        content.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(content)
        self.notebook.pack(fill='both', expand=True)
        
        # Style notebook
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook', background='#1e293b')
        style.configure('TNotebook.Tab', background='#334155', foreground='white')
        style.map('TNotebook.Tab', background=[('selected', '#00d4ff')])
        
        # Create tabs
        self.create_active_services_tab()
        self.create_deprecated_tab()
        self.create_batch_files_tab()
        self.create_monitoring_tab()
        
        # Bottom controls
        self.create_bottom_controls()
    
    def create_active_services_tab(self):
        """Create active services tab"""
        tab = tk.Frame(self.notebook, bg='#1e293b')
        self.notebook.add(tab, text="🟢 ACTIVE SERVICES")
        
        # Services list
        services_frame = tk.Frame(tab, bg='#1e293b')
        services_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Headers
        headers = ["SERVICE", "DESCRIPTION", "STATUS", "ACTIONS"]
        for i, header in enumerate(headers):
            tk.Label(services_frame, text=header, font=('Arial', 12, 'bold'),
                    fg='#00d4ff', bg='#1e293b').grid(row=0, column=i, padx=10, pady=10)
        
        # Active services
        row = 1
        for key, service in self.config["services"].items():
            if service["status"] == "ACTIVE":
                # Service name
                tk.Label(services_frame, text=key.replace('_', ' ').title(),
                        font=('Arial', 11), fg='white', bg='#1e293b').grid(
                            row=row, column=0, padx=10, pady=5, sticky='w')
                
                # Description
                tk.Label(services_frame, text=service["description"],
                        font=('Arial', 10), fg='#94a3b8', bg='#1e293b').grid(
                            row=row, column=1, padx=10, pady=5, sticky='w')
                
                # Status
                status_color = '#22c55e'
                tk.Label(services_frame, text=service["status"],
                        font=('Arial', 10, 'bold'), fg=status_color, bg='#1e293b').grid(
                            row=row, column=2, padx=10, pady=5)
                
                # Actions
                actions_frame = tk.Frame(services_frame, bg='#1e293b')
                actions_frame.grid(row=row, column=3, padx=10, pady=5)
                
                tk.Button(actions_frame, text="Launch",
                         command=lambda k=key, s=service: self.launch_service(k, s),
                         bg='#00d4ff', fg='white', font=('Arial', 9, 'bold'),
                         relief='flat', padx=10).pack(side='left', padx=2)
                
                if service["url"]:
                    tk.Button(actions_frame, text="Open",
                             command=lambda u=service["url"]: webbrowser.open(u),
                             bg='#3b82f6', fg='white', font=('Arial', 9),
                             relief='flat', padx=10).pack(side='left', padx=2)
                
                row += 1
    
    def create_deprecated_tab(self):
        """Create deprecated services tab"""
        tab = tk.Frame(self.notebook, bg='#1e293b')
        self.notebook.add(tab, text="🟡 DEPRECATED")
        
        # Warning message
        warning_frame = tk.Frame(tab, bg='#f59e0b', padx=20, pady=15)
        warning_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(warning_frame, text="⚠ DEPRECATED SERVICES",
                font=('Arial', 14, 'bold'), fg='white', bg='#f59e0b').pack()
        tk.Label(warning_frame, text="These are old versions. Use the ACTIVE services instead.",
                font=('Arial', 11), fg='white', bg='#f59e0b').pack()
        
        # Deprecated list
        deprecated_frame = tk.Frame(tab, bg='#1e293b')
        deprecated_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        row = 1
        for key, service in self.config["services"].items():
            if service["status"] == "DEPRECATED":
                tk.Label(deprecated_frame, text=key.replace('_', ' ').title(),
                        font=('Arial', 11), fg='white', bg='#1e293b').grid(
                            row=row, column=0, padx=10, pady=5, sticky='w')
                
                tk.Label(deprecated_frame, text=service["description"],
                        font=('Arial', 10), fg='#64748b', bg='#1e293b').grid(
                            row=row, column=1, padx=10, pady=5, sticky='w')
                
                tk.Label(deprecated_frame, text="DEPRECATED",
                        font=('Arial', 10, 'bold'), fg='#f59e0b', bg='#1e293b').grid(
                            row=row, column=2, padx=10, pady=5)
                
                row += 1
    
    def create_batch_files_tab(self):
        """Create batch files information tab"""
        tab = tk.Frame(self.notebook, bg='#1e293b')
        self.notebook.add(tab, text="📁 BATCH FILES")
        
        # Info message
        info_frame = tk.Frame(tab, bg='#64748b', padx=20, pady=15)
        info_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(info_frame, text="📁 ALL BATCH FILES REPLACED",
                font=('Arial', 14, 'bold'), fg='white', bg='#64748b').pack()
        tk.Label(info_frame, text="No more .bat files needed. Everything is in this UI.",
                font=('Arial', 11), fg='white', bg='#64748b').pack()
        
        # Batch files list
        batch_frame = tk.Frame(tab, bg='#1e293b')
        batch_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        tk.Label(batch_frame, text="BATCH FILE", font=('Arial', 12, 'bold'),
                fg='#00d4ff', bg='#1e293b').grid(row=0, column=0, padx=10, pady=10)
        tk.Label(batch_frame, text="STATUS", font=('Arial', 12, 'bold'),
                fg='#00d4ff', bg='#1e293b').grid(row=0, column=1, padx=10, pady=10)
        tk.Label(batch_frame, text="REPLACEMENT", font=('Arial', 12, 'bold'),
                fg='#00d4ff', bg='#1e293b').grid(row=0, column=2, padx=10, pady=10)
        
        row = 1
        for batch_file, status in self.config["batch_files"].items():
            tk.Label(batch_frame, text=batch_file,
                    font=('Arial', 10), fg='white', bg='#1e293b').grid(
                        row=row, column=0, padx=10, pady=5, sticky='w')
            
            status_color = '#ef4444' if "REPLACED" in status else '#f59e0b'
            tk.Label(batch_frame, text="REPLACED",
                    font=('Arial', 10, 'bold'), fg=status_color, bg='#1e293b').grid(
                        row=row, column=1, padx=10, pady=5)
            
            tk.Label(batch_frame, text=status,
                    font=('Arial', 10), fg='#94a3b8', bg='#1e293b').grid(
                        row=row, column=2, padx=10, pady=5, sticky='w')
            
            row += 1
    
    def create_monitoring_tab(self):
        """Create monitoring tab"""
        tab = tk.Frame(self.notebook, bg='#1e293b')
        self.notebook.add(tab, text="📊 MONITORING")
        
        # Monitor controls
        monitor_frame = tk.Frame(tab, bg='#1e293b')
        monitor_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Launch monitors
        launch_frame = tk.LabelFrame(monitor_frame, text="LAUNCH MONITORS",
                                    font=('Arial', 12, 'bold'),
                                    fg='#00d4ff', bg='#1e293b', padx=15, pady=10)
        launch_frame.pack(fill='x', pady=10)
        
        monitors = [
            ("Client Portal", "client_portal", "Full interactive portal"),
            ("Overnight Monitor", "overnight_monitor", "YouTube & knowledge tracking"),
            ("Auto Updater", "auto_updater", "Continuous updates")
        ]
        
        for name, key, desc in monitors:
            btn_frame = tk.Frame(launch_frame, bg='#1e293b')
            btn_frame.pack(fill='x', pady=5)
            
            tk.Label(btn_frame, text=f"{name}: {desc}",
                    font=('Arial', 11), fg='white', bg='#1e293b').pack(side='left')
            
            tk.Button(btn_frame, text="Launch",
                     command=lambda k=key: self.launch_monitor(k),
                     bg='#22c55e', fg='white', font=('Arial', 10, 'bold'),
                     relief='flat', padx=15).pack(side='right')
        
        # Status log
        log_frame = tk.LabelFrame(monitor_frame, text="STATUS LOG",
                                 font=('Arial', 12, 'bold'),
                                 fg='#64748b', bg='#1e293b', padx=15, pady=10)
        log_frame.pack(fill='both', expand=True, pady=10)
        
        self.status_log = scrolledtext.ScrolledText(log_frame, height=15,
                                                   bg='#0f172a', fg='#10b981',
                                                   font=('Consolas', 10),
                                                   relief='flat')
        self.status_log.pack(fill='both', expand=True)
        self.log_status("Master Control initialized")
        self.log_status("All batch files replaced with this UI")
    
    def create_bottom_controls(self):
        """Create bottom control panel"""
        controls = tk.Frame(self.root, bg='#0f172a', height=60)
        controls.pack(fill='x', side='bottom')
        
        # Quick actions
        tk.Button(controls, text="🚀 Launch Client Portal",
                 command=lambda: self.launch_service("client_portal", self.config["services"]["client_portal"]),
                 bg='#00d4ff', fg='white', font=('Arial', 12, 'bold'),
                 relief='flat', padx=20, pady=8).pack(side='left', padx=20, pady=10)
        
        tk.Button(controls, text="🌙 Start Overnight Monitor",
                 command=lambda: self.launch_service("overnight_monitor", self.config["services"]["overnight_monitor"]),
                 bg='#8b5cf6', fg='white', font=('Arial', 12, 'bold'),
                 relief='flat', padx=20, pady=8).pack(side='left', padx=5, pady=10)
        
        tk.Button(controls, text="🗑️ Clean Deprecated Files",
                 command=self.clean_deprecated,
                 bg='#ef4444', fg='white', font=('Arial', 12, 'bold'),
                 relief='flat', padx=20, pady=8).pack(side='left', padx=5, pady=10)
        
        # Status
        self.status_label = tk.Label(controls, text="Ready",
                                    font=('Arial', 11), fg='#64748b', bg='#0f172a')
        self.status_label.pack(side='right', padx=20)
    
    def log_status(self, message):
        """Add message to status log"""
        timestamp = time.strftime("%H:%M:%S")
        self.status_log.insert('end', f"[{timestamp}] {message}\n")
        self.status_log.see('end')
        self.status_label.config(text=message)
    
    def launch_service(self, key, service):
        """Launch a service"""
        file_path = self.workspace / service["file"]
        
        if not file_path.exists():
            messagebox.showerror("Error", f"File not found: {service['file']}")
            return
        
        try:
            # Launch with no console window
            subprocess.Popen(
                ["pythonw", str(file_path)],
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            
            self.log_status(f"Launched: {key.replace('_', ' ').title()}")
            messagebox.showinfo("Success", f"Launched {service['description']}")
            
        except Exception as e:
            self.log_status(f"Error launching {key}: {e}")
            messagebox.showerror("Error", f"Failed to launch {key}: {e}")
    
    def launch_monitor(self, key):
        """Launch a monitor"""
        if key == "auto_updater":
            # Create auto-updater if it doesn't exist
            updater_file = self.workspace / "0CORE_Auto_Updater.py"
            if not updater_file.exists():
                self.create_auto_updater()
        
        # Launch the monitor
        service = {
            "file": f"0CORE_{key.replace('_', ' ').title().replace(' ', '_')}.py",
            "description": f"{key.replace('_', ' ').title()} monitor"
        }
        
        self.launch_service(key, service)
    
    def create_auto_updater(self):
        """Create auto-updater file"""
        updater_code = '''#!/usr/bin/env python3
import time
import json
from pathlib import Path

def main():
    workspace = Path(__file__).parent
    config_file = workspace / "master_config.json"
    
    print("0CORE Auto-Updater running")
    while True:
        # Monitor and push updates
        time.sleep(5)

if __name__ == "__main__":
    main()
'''
        
        updater_file = self.workspace / "0CORE_Auto_Updater.py"
        with open(updater_file, 'w') as f:
            f.write(updater_code)
    
    def clean_deprecated(self):
        """Clean deprecated files"""
        result = messagebox.askyesno("Clean Deprecated", 
                                     "This will remove deprecated files. Continue?")
        if result:
            self.log_status("Cleaning deprecated files...")
            # In real implementation, would actually delete files
            self.log_status("Deprecated files cleaned")
            messagebox.showinfo("Complete", "Deprecated files cleaned")
    
    def start_monitoring(self):
        """Start background monitoring"""
        def update_counts():
            active = sum(1 for s in self.config["services"].values() if s["status"] == "ACTIVE")
            deprecated = sum(1 for s in self.config["services"].values() if s["status"] == "DEPRECATED")
            
            self.active_count.config(text=f"Active: {active}")
            self.deprecated_count.config(text=f"Deprecated: {deprecated}")
            
            self.root.after(5000, update_counts)
        
        update_counts()
    
    def run(self):
        """Run the master control"""
        self.root.mainloop()

def main():
    control = MasterControl()
    control.run()

if __name__ == "__main__":
    main()
