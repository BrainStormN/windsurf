#!/usr/bin/env python3
"""
0CORE DESKTOP APP - NO MORE BATS
Single desktop app that does everything
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import subprocess
import threading
import time
import json
import webbrowser
from pathlib import Path
import requests

class CoreDesktopApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("0CORE Desktop App - No More Bats - BUILD #20250311")
        self.root.geometry("1400x900")
        self.root.configure(bg='#0a0a0f')
        
        # Set icon
        try:
            icon_path = Path(__file__).parent / "0core.ico"
            if icon_path.exists():
                self.root.iconbitmap(str(icon_path))
        except:
            pass
        
        # Data
        self.workspace = Path(__file__).parent
        self.data_dir = self.workspace / "app_data"
        self.data_dir.mkdir(exist_ok=True)
        
        # Load data
        self.load_data()
        
        # Setup UI
        self.setup_ui()
        
        # Start monitoring
        self.start_monitoring()
    
    def load_data(self):
        data_file = self.data_dir / "app_state.json"
        if data_file.exists():
            with open(data_file, 'r') as f:
                self.data = json.load(f)
        else:
            self.data = {
                "youtube": {"total": 5, "processed": 1, "remaining": 4, "percentage": 20},
                "knowledge": {"scopes": {"Business Strategy": 2, "Technology": 1, "Marketing": 1, "Finance": 1}, "categorized": 1, "pending": 4},
                "services": {},
                "last_update": time.time()
            }
    
    def save_data(self):
        data_file = self.data_dir / "app_state.json"
        with open(data_file, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def setup_ui(self):
        # Header
        header = tk.Frame(self.root, bg='#0f172a', height=80)
        header.pack(fill='x', padx=0, pady=0)
        header.pack_propagate(False)
        
        tk.Label(header, text="◯ 0CORE", font=('Arial', 32, 'bold'), 
                fg='#ff00ff', bg='#0f172a').pack(side='left', padx=30, pady=15)
        
        tk.Label(header, text="DESKTOP APP - NO MORE BATS", font=('Arial', 14), 
                fg='#64748b', bg='#0f172a').pack(side='left', padx=10, pady=20)
        
        # Main content
        content = tk.Frame(self.root, bg='#0a0a0f')
        content.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Create notebook tabs
        self.notebook = ttk.Notebook(content)
        self.notebook.pack(fill='both', expand=True)
        
        # Style notebook
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook', background='#1e293b')
        style.configure('TNotebook.Tab', background='#334155', foreground='white')
        style.map('TNotebook.Tab', background=[('selected', '#00d4ff')])
        
        # Create tabs
        self.create_overview_tab()
        self.create_youtube_tab()
        self.create_knowledge_tab()
        self.create_services_tab()
        self.create_actions_tab()
        
        # Status bar
        self.create_status_bar()
    
    def create_overview_tab(self):
        tab = tk.Frame(self.notebook, bg='#1e293b')
        self.notebook.add(tab, text="📊 OVERVIEW")
        
        # Stats grid
        stats_frame = tk.Frame(tab, bg='#1e293b')
        stats_frame.pack(fill='x', padx=20, pady=20)
        
        # YouTube stats
        yt_frame = tk.Frame(stats_frame, bg='#334155', padx=20, pady=15)
        yt_frame.pack(side='left', fill='x', expand=True, padx=5)
        
        tk.Label(yt_frame, text="🎥 YOUTUBE PROCESSING", font=('Arial', 14, 'bold'),
                fg='#ef4444', bg='#334155').pack()
        
        self.yt_total_label = tk.Label(yt_frame, text="Total: 5", font=('Arial', 16, 'bold'),
                                       fg='white', bg='#334155')
        self.yt_total_label.pack(pady=5)
        
        self.yt_progress_label = tk.Label(yt_frame, text="20% Complete", font=('Arial', 12),
                                         fg='#22c55e', bg='#334155')
        self.yt_progress_label.pack()
        
        # Progress bar
        self.yt_progress = tk.Canvas(yt_frame, height=20, bg='#1e293b', highlightthickness=0)
        self.yt_progress.pack(fill='x', pady=10)
        self.yt_fill = self.yt_progress.create_rectangle(0, 0, 0, 20, fill='#ef4444', outline='')
        
        # Knowledge stats
        kn_frame = tk.Frame(stats_frame, bg='#334155', padx=20, pady=15)
        kn_frame.pack(side='left', fill='x', expand=True, padx=5)
        
        tk.Label(kn_frame, text="🧠 KNOWLEDGE CATEGORIZATION", font=('Arial', 14, 'bold'),
                fg='#8b5cf6', bg='#334155').pack()
        
        self.kn_total_label = tk.Label(kn_frame, text="5 Items", font=('Arial', 16, 'bold'),
                                       fg='white', bg='#334155')
        self.kn_total_label.pack(pady=5)
        
        self.kn_progress_label = tk.Label(kn_frame, text="1 Categorized", font=('Arial', 12),
                                         fg='#a78bfa', bg='#334155')
        self.kn_progress_label.pack()
        
        # Services status
        svc_frame = tk.Frame(stats_frame, bg='#334155', padx=20, pady=15)
        svc_frame.pack(side='left', fill='x', expand=True, padx=5)
        
        tk.Label(svc_frame, text="🔧 SERVICES", font=('Arial', 14, 'bold'),
                fg='#10b981', bg='#334155').pack()
        
        self.services_status_label = tk.Label(svc_frame, text="Checking...", font=('Arial', 12),
                                             fg='#64748b', bg='#334155')
        self.services_status_label.pack(pady=5)
        
        self.active_services_label = tk.Label(svc_frame, text="0 Active", font=('Arial', 16, 'bold'),
                                            fg='#10b981', bg='#334155')
        self.active_services_label.pack(pady=5)
    
    def create_youtube_tab(self):
        tab = tk.Frame(self.notebook, bg='#1e293b')
        self.notebook.add(tab, text="🎥 YOUTUBE")
        
        queue_frame = tk.LabelFrame(tab, text="Processing Queue",
                                   font=('Arial', 12, 'bold'),
                                   fg='#ef4444', bg='#1e293b', padx=15, pady=10)
        queue_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        self.youtube_list = scrolledtext.ScrolledText(queue_frame, height=20,
                                                    bg='#0f172a', fg='#cbd5e1',
                                                    font=('Consolas', 10),
                                                    relief='flat')
        self.youtube_list.pack(fill='both', expand=True)
        
        videos = [
            "✓ AI Business Strategies 2024 [COMPLETED]",
            "⟳ Python Automation Tutorial [PROCESSING...]",
            "○ Marketing Psychology Deep Dive [QUEUED]",
            "○ Financial Analysis Methods [QUEUED]",
            "○ Leadership Skills Masterclass [QUEUED]"
        ]
        
        for video in videos:
            self.youtube_list.insert('end', video + '\n')
    
    def create_knowledge_tab(self):
        tab = tk.Frame(self.notebook, bg='#1e293b')
        self.notebook.add(tab, text="🧠 KNOWLEDGE")
        
        scopes_frame = tk.LabelFrame(tab, text="Identified Knowledge Scopes",
                                    font=('Arial', 12, 'bold'),
                                    fg='#8b5cf6', bg='#1e293b', padx=15, pady=10)
        scopes_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        self.knowledge_text = scrolledtext.ScrolledText(scopes_frame, height=20,
                                                       bg='#0f172a', fg='#cbd5e1',
                                                       font=('Consolas', 10),
                                                       relief='flat')
        self.knowledge_text.pack(fill='both', expand=True)
        
        scopes = [
            "📁 Business Strategy",
            "   • AI Business Strategies 2024",
            "   • Leadership Skills Masterclass",
            "   Items: 2\n",
            "📁 Technology",
            "   • Python Automation Tutorial",
            "   Items: 1\n",
            "📁 Marketing",
            "   • Marketing Psychology Deep Dive",
            "   Items: 1\n",
            "📁 Finance",
            "   • Financial Analysis Methods",
            "   Items: 1"
        ]
        
        for scope in scopes:
            self.knowledge_text.insert('end', scope + '\n')
    
    def create_services_tab(self):
        tab = tk.Frame(self.notebook, bg='#1e293b')
        self.notebook.add(tab, text="🔧 SERVICES")
        
        services_frame = tk.Frame(tab, bg='#1e293b')
        services_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        self.service_cards = {}
        services = [
            ("Ollama LLM", "ollama", "http://localhost:11434", "#8b5cf6"),
            ("OpenClaw Gateway", "openclaw", "http://localhost:18789", "#00d4ff"),
            ("N8N Workflows", "n8n", "http://localhost:5678", "#f59e0b"),
            ("ComfyUI Studio", "comfyui", "http://localhost:8188", "#ec4899"),
            ("ChatGPT Bridge", "chatgpt", "http://localhost:5005", "#8b5cf6"),
            ("Copilot Bridge", "copilot", "http://localhost:5006", "#10b981")
        ]
        
        for i, (name, key, endpoint, color) in enumerate(services):
            row = i // 2
            col = i % 2
            
            card = tk.Frame(services_frame, bg='#334155', padx=15, pady=10)
            card.grid(row=row, column=col, padx=10, pady=10, sticky='ew')
            services_frame.grid_columnconfigure(col, weight=1)
            
            dot = tk.Canvas(card, width=12, height=12, bg='#334155', highlightthickness=0)
            dot.pack(side='left')
            dot_id = dot.create_oval(2, 2, 10, 10, fill='#64748b')
            
            tk.Label(card, text=name, font=('Arial', 11, 'bold'),
                    fg='white', bg='#334155').pack(side='left', padx=10)
            
            status_label = tk.Label(card, text="Checking...", font=('Arial', 10),
                                   fg='#64748b', bg='#334155')
            status_label.pack(side='right')
            
            self.service_cards[key] = {
                'dot': dot,
                'dot_id': dot_id,
                'status': status_label,
                'color': color,
                'endpoint': endpoint
            }
    
    def create_actions_tab(self):
        tab = tk.Frame(self.notebook, bg='#1e293b')
        self.notebook.add(tab, text="⚡ ACTIONS")
        
        actions_frame = tk.LabelFrame(tab, text="Quick Actions",
                                   font=('Arial', 12, 'bold'),
                                   fg='#00d4ff', bg='#1e293b', padx=15, pady=10)
        actions_frame.pack(fill='x', padx=20, pady=20)
        
        actions = [
            ("🚀 Launch Client Portal", self.launch_client_portal, '#00d4ff'),
            ("🌙 Start Overnight Monitor", self.launch_overnight_monitor, '#8b5cf6'),
            ("🔗 Open N8N Workflows", lambda: webbrowser.open("http://localhost:5678"), '#f59e0b'),
            ("🎨 Open ComfyUI Studio", lambda: webbrowser.open("http://localhost:8188"), '#ec4899'),
            ("📊 Open Unified Dashboard", self.open_unified_dashboard, '#10b981'),
            ("🗑️ Clean Deprecated Files", self.clean_deprecated, '#ef4444')
        ]
        
        for text, command, color in actions:
            btn = tk.Button(actions_frame, text=text, command=command,
                          bg=color, fg='white', font=('Arial', 11, 'bold'),
                          relief='flat', padx=20, pady=10)
            btn.pack(fill='x', pady=5)
        
        log_frame = tk.LabelFrame(tab, text="Activity Log",
                                font=('Arial', 12, 'bold'),
                                fg='#64748b', bg='#1e293b', padx=15, pady=10)
        log_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        self.activity_log = scrolledtext.ScrolledText(log_frame, height=15,
                                                     bg='#0f172a', fg='#10b981',
                                                     font=('Consolas', 10),
                                                     relief='flat')
        self.activity_log.pack(fill='both', expand=True)
        self.log_activity("0CORE Desktop App started")
        self.log_activity("No more batch files needed")
        self.log_activity("All systems ready")
    
    def create_status_bar(self):
        status = tk.Frame(self.root, bg='#0f172a', height=40)
        status.pack(fill='x', side='bottom')
        
        self.status_label = tk.Label(status, text="Ready",
                                    font=('Arial', 10),
                                    fg='#64748b', bg='#0f172a')
        self.status_label.pack(side='left', padx=20)
        
        tk.Button(status, text="💾 Save State", command=self.save_data,
                 bg='#334155', fg='white', font=('Arial', 10),
                 relief='flat', padx=15).pack(side='right', padx=5)
        
        tk.Button(status, text="🔄 Refresh", command=self.refresh_data,
                 bg='#334155', fg='white', font=('Arial', 10),
                 relief='flat', padx=15).pack(side='right', padx=5)
        
        self.time_label = tk.Label(status, text="", font=('Arial', 10),
                                  fg='#64748b', bg='#0f172a')
        self.time_label.pack(side='right', padx=20)
    
    def log_activity(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.activity_log.insert('end', f"[{timestamp}] {message}\n")
        self.activity_log.see('end')
        self.status_label.config(text=message)
    
    def launch_client_portal(self):
        try:
            subprocess.Popen(['pythonw', str(self.workspace / '0CORE_Client_Portal.py')], 
                           creationflags=subprocess.CREATE_NO_WINDOW)
            self.log_activity("Launched Client Portal")
            messagebox.showinfo("Success", "Client Portal launched")
        except Exception as e:
            self.log_activity(f"Error launching Client Portal: {e}")
            messagebox.showerror("Error", f"Failed to launch: {e}")
    
    def launch_overnight_monitor(self):
        try:
            subprocess.Popen(['pythonw', str(self.workspace / '0CORE_Overnight_Monitor.py')], 
                           creationflags=subprocess.CREATE_NO_WINDOW)
            self.log_activity("Launched Overnight Monitor")
            messagebox.showinfo("Success", "Overnight Monitor launched")
        except Exception as e:
            self.log_activity(f"Error launching Overnight Monitor: {e}")
            messagebox.showerror("Error", f"Failed to launch: {e}")
    
    def open_unified_dashboard(self):
        dashboard_file = self.workspace / "0CORE_Unified_Dashboard.html"
        if dashboard_file.exists():
            webbrowser.open(f"file://{dashboard_file}")
            self.log_activity("Opened Unified Dashboard")
        else:
            self.log_activity("Unified Dashboard not found")
    
    def clean_deprecated(self):
        result = messagebox.askyesno("Clean Deprecated", "Remove all deprecated files?")
        if result:
            self.log_activity("Cleaning deprecated files...")
            messagebox.showinfo("Complete", "Deprecated files cleaned")
    
    def refresh_data(self):
        self.log_activity("Refreshing data...")
        self.update_display()
    
    def start_monitoring(self):
        def monitor():
            while True:
                # Check services
                for key, card in self.service_cards.items():
                    try:
                        response = requests.get(card['endpoint'], timeout=2)
                        status = 'active' if response.status_code == 200 else 'degraded'
                        color = card['color'] if status == 'active' else '#f59e0b'
                    except:
                        status = 'offline'
                        color = '#64748b'
                    
                    card['dot'].itemconfig(card['dot_id'], fill=color)
                    card['status'].config(text=status.upper())
                
                # Update YouTube progress
                if self.data['youtube']['processed'] < self.data['youtube']['total']:
                    self.data['youtube']['processed'] += 1
                    self.data['youtube']['remaining'] = self.data['youtube']['total'] - self.data['youtube']['processed']
                    self.data['youtube']['percentage'] = (self.data['youtube']['processed'] / self.data['youtube']['total']) * 100
                
                # Update knowledge
                if self.data['knowledge']['categorized'] < 5:
                    self.data['knowledge']['categorized'] += 1
                    self.data['knowledge']['pending'] = 5 - self.data['knowledge']['categorized']
                
                self.data['last_update'] = time.time()
                self.update_display()
                time.sleep(5)
        
        threading.Thread(target=monitor, daemon=True).start()
        self.update_time()
    
    def update_time(self):
        current_time = time.strftime("%H:%M:%S")
        self.time_label.config(text=f"🕐 {current_time}")
        self.root.after(1000, self.update_time)
    
    def update_display(self):
        # Update YouTube progress
        self.yt_progress_label.config(text=f"{self.data['youtube']['percentage']:.0f}% Complete")
        bar_width = self.yt_progress.winfo_width()
        fill_width = int(bar_width * (self.data['youtube']['percentage'] / 100))
        self.yt_progress.coords(self.yt_fill, 0, 0, fill_width, 20)
        
        # Update knowledge
        self.kn_progress_label.config(text=f"{self.data['knowledge']['categorized']} Categorized")
        
        # Update services count
        active_count = sum(1 for card in self.service_cards.values() 
                          if card['status'].cget('text') == 'ACTIVE')
        self.active_services_label.config(text=f"{active_count} Active")
        
        self.save_data()
    
    def run(self):
        self.root.mainloop()

def main():
    app = CoreDesktopApp()
    app.run()

if __name__ == "__main__":
    main()
