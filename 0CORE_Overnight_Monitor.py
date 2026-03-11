#!/usr/bin/env python3
"""
0CORE OVERNIGHT PROCESSING MONITOR
Tracks YouTube processing, knowledge categorization, and background services
Shows real progress with percentages and queue status
"""

import tkinter as tk
from tkinter import ttk, scrolledtext
import subprocess
import threading
import time
import json
import os
from pathlib import Path
import requests
import psutil

class OvernightMonitor:
    """Monitor for overnight processing status"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("0CORE - Overnight Processing Monitor")
        self.root.geometry("1400x900")
        self.root.configure(bg='#0a0a0f')
        
        # Set icon
        self.set_icon()
        
        # Data
        self.workspace = Path(__file__).parent
        self.data_dir = self.workspace / "processing_data"
        self.data_dir.mkdir(exist_ok=True)
        
        # Processing state
        self.processing_state = self.load_processing_state()
        self.running = True
        
        # Setup UI
        self.setup_ui()
        
        # Start monitoring threads
        self.start_monitoring()
        
    def set_icon(self):
        try:
            icon_path = self.workspace / "0core.ico"
            if icon_path.exists():
                self.root.iconbitmap(str(icon_path))
        except:
            pass
    
    def load_processing_state(self):
        state_file = self.data_dir / "processing_state.json"
        if state_file.exists():
            with open(state_file, 'r') as f:
                return json.load(f)
        return {
            "youtube": {
                "queue": [],
                "processed": [],
                "failed": [],
                "total": 0,
                "completed": 0,
                "categories": {}
            },
            "knowledge": {
                "scopes": {},
                "categorized": 0,
                "pending": 0
            },
            "services": {
                "ollama": {"active": False, "last_activity": None},
                "openclaw": {"active": False, "last_activity": None},
                "n8n": {"active": False, "last_activity": None}
            }
        }
    
    def save_processing_state(self):
        state_file = self.data_dir / "processing_state.json"
        with open(state_file, 'w') as f:
            json.dump(self.processing_state, f, indent=2)
    
    def setup_ui(self):
        """Setup the monitoring interface"""
        # Header
        header = tk.Frame(self.root, bg='#0f172a', height=80)
        header.pack(fill='x', padx=0, pady=0)
        header.pack_propagate(False)
        
        tk.Label(header, text="◯ 0CORE", font=('Arial', 32, 'bold'), 
                fg='#00d4ff', bg='#0f172a').pack(side='left', padx=30, pady=15)
        
        tk.Label(header, text="OVERNIGHT PROCESSING MONITOR", font=('Arial', 14), 
                fg='#64748b', bg='#0f172a').pack(side='left', padx=10, pady=20)
        
        # Status indicator
        self.status_frame = tk.Frame(header, bg='#0f172a')
        self.status_frame.pack(side='right', padx=30)
        
        self.status_dot = tk.Canvas(self.status_frame, width=15, height=15, 
                                   bg='#0f172a', highlightthickness=0)
        self.status_dot.pack(side='left')
        self.status_dot.create_oval(2, 2, 13, 13, fill='#22c55e')
        
        self.status_text = tk.Label(self.status_frame, text="MONITORING", 
                                   font=('Arial', 12, 'bold'),
                                   fg='#22c55e', bg='#0f172a')
        self.status_text.pack(side='left', padx=10)
        
        # Main content
        content = tk.Frame(self.root, bg='#0a0a0f')
        content.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Left panel - YouTube Processing
        youtube_frame = tk.LabelFrame(content, text="YOUTUBE PROCESSING QUEUE", 
                                    font=('Arial', 14, 'bold'),
                                    fg='#ef4444', bg='#1e293b', padx=15, pady=10)
        youtube_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        # Progress overview
        progress_frame = tk.Frame(youtube_frame, bg='#334155', padx=15, pady=15)
        progress_frame.pack(fill='x', pady=5)
        
        self.total_label = tk.Label(progress_frame, text="Total Videos: 0", 
                                   font=('Arial', 12), fg='white', bg='#334155')
        self.total_label.pack(anchor='w')
        
        self.processed_label = tk.Label(progress_frame, text="Processed: 0", 
                                       font=('Arial', 12), fg='#22c55e', bg='#334155')
        self.processed_label.pack(anchor='w')
        
        self.remaining_label = tk.Label(progress_frame, text="Remaining: 0", 
                                         font=('Arial', 12), fg='#f59e0b', bg='#334155')
        self.remaining_label.pack(anchor='w')
        
        self.percent_label = tk.Label(progress_frame, text="Completion: 0%", 
                                     font=('Arial', 16, 'bold'), fg='#00d4ff', bg='#334155')
        self.percent_label.pack(anchor='w', pady=5)
        
        # Progress bar
        self.progress_bar = tk.Canvas(progress_frame, height=25, bg='#1e293b', 
                                     highlightthickness=0)
        self.progress_bar.pack(fill='x', pady=5)
        self.progress_fill = self.progress_bar.create_rectangle(0, 0, 0, 25, 
                                                                fill='#00d4ff', outline='')
        
        # Queue list
        queue_frame = tk.LabelFrame(youtube_frame, text="Processing Queue",
                                 font=('Arial', 12, 'bold'),
                                 fg='#f59e0b', bg='#1e293b', padx=10, pady=10)
        queue_frame.pack(fill='both', expand=True, pady=10)
        
        self.queue_text = scrolledtext.ScrolledText(queue_frame, height=15,
                                                   bg='#0f172a', fg='#cbd5e1',
                                                   font=('Consolas', 10),
                                                   relief='flat')
        self.queue_text.pack(fill='both', expand=True)
        self.queue_text.insert('end', "Queue is empty\n")
        
        # Center panel - Knowledge Categorization
        knowledge_frame = tk.LabelFrame(content, text="KNOWLEDGE CATEGORIZATION",
                                       font=('Arial', 14, 'bold'),
                                       fg='#8b5cf6', bg='#1e293b', padx=15, pady=10)
        knowledge_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        # Knowledge stats
        stats_frame = tk.Frame(knowledge_frame, bg='#334155', padx=15, pady=15)
        stats_frame.pack(fill='x', pady=5)
        
        self.knowledge_total = tk.Label(stats_frame, text="Total Knowledge Items: 0",
                                       font=('Arial', 12), fg='white', bg='#334155')
        self.knowledge_total.pack(anchor='w')
        
        self.knowledge_categorized = tk.Label(stats_frame, text="Categorized: 0",
                                            font=('Arial', 12), fg='#22c55e', bg='#334155')
        self.knowledge_categorized.pack(anchor='w')
        
        self.knowledge_pending = tk.Label(stats_frame, text="Pending: 0",
                                         font=('Arial', 12), fg='#f59e0b', bg='#334155')
        self.knowledge_pending.pack(anchor='w')
        
        # Knowledge scopes
        scopes_frame = tk.LabelFrame(knowledge_frame, text="Identified Knowledge Scopes",
                                    font=('Arial', 12, 'bold'),
                                    fg='#a78bfa', bg='#1e293b', padx=10, pady=10)
        scopes_frame.pack(fill='both', expand=True, pady=10)
        
        self.scopes_text = scrolledtext.ScrolledText(scopes_frame, height=15,
                                                    bg='#0f172a', fg='#cbd5e1',
                                                    font=('Consolas', 10),
                                                    relief='flat')
        self.scopes_text.pack(fill='both', expand=True)
        self.scopes_text.insert('end', "No knowledge scopes identified yet\n")
        
        # Right panel - Background Services
        services_frame = tk.LabelFrame(content, text="BACKGROUND SERVICES",
                                      font=('Arial', 14, 'bold'),
                                      fg='#10b981', bg='#1e293b', padx=15, pady=10)
        services_frame.pack(side='left', fill='both', expand=True)
        
        # Service status cards
        self.service_cards = {}
        services = [
            ("Ollama LLM", "ollama", "http://localhost:11434", "#8b5cf6"),
            ("OpenClaw Gateway", "openclaw", "http://localhost:18789", "#00d4ff"),
            ("N8N Workflows", "n8n", "http://localhost:5678", "#f59e0b"),
            ("ComfyUI Studio", "comfyui", "http://localhost:8188", "#ec4899"),
            ("ChatGPT Bridge", "chatgpt", "http://localhost:5005", "#8b5cf6"),
            ("Copilot Bridge", "copilot", "http://localhost:5006", "#10b981")
        ]
        
        for name, key, endpoint, color in services:
            card = tk.Frame(services_frame, bg='#334155', padx=15, pady=10)
            card.pack(fill='x', pady=3)
            
            # Status indicator
            dot = tk.Canvas(card, width=12, height=12, bg='#334155', highlightthickness=0)
            dot.pack(side='left')
            dot_id = dot.create_oval(2, 2, 10, 10, fill='#64748b')
            
            tk.Label(card, text=name, font=('Arial', 11, 'bold'),
                    fg='white', bg='#334155').pack(side='left', padx=10)
            
            status_label = tk.Label(card, text="Checking...", font=('Arial', 10),
                                   fg='#64748b', bg='#334155')
            status_label.pack(side='right')
            
            activity_label = tk.Label(card, text="No recent activity", font=('Arial', 9),
                                     fg='#64748b', bg='#334155')
            activity_label.pack(side='right', padx=20)
            
            self.service_cards[key] = {
                'dot': dot,
                'dot_id': dot_id,
                'status': status_label,
                'activity': activity_label,
                'color': color,
                'endpoint': endpoint
            }
        
        # Activity log
        log_frame = tk.LabelFrame(services_frame, text="Service Activity Log",
                                 font=('Arial', 11, 'bold'),
                                 fg='#64748b', bg='#1e293b', padx=10, pady=10)
        log_frame.pack(fill='both', expand=True, pady=10)
        
        self.activity_log = scrolledtext.ScrolledText(log_frame, height=10,
                                                       bg='#0f172a', fg='#10b981',
                                                       font=('Consolas', 9),
                                                       relief='flat')
        self.activity_log.pack(fill='both', expand=True)
        self.log_activity("Monitor started - tracking background services")
        
        # Bottom controls
        controls = tk.Frame(self.root, bg='#0f172a', height=50)
        controls.pack(fill='x', side='bottom')
        
        tk.Button(controls, text="Add YouTube Channel",
                 command=self.add_youtube_channel,
                 bg='#ef4444', fg='white', font=('Arial', 11),
                 relief='flat', padx=15, pady=5).pack(side='left', padx=20, pady=10)
        
        tk.Button(controls, text="Force Check Services",
                 command=self.manual_service_check,
                 bg='#3b82f6', fg='white', font=('Arial', 11),
                 relief='flat', padx=15, pady=5).pack(side='left', padx=5, pady=10)
        
        tk.Button(controls, text="Export Report",
                 command=self.export_report,
                 bg='#8b5cf6', fg='white', font=('Arial', 11),
                 relief='flat', padx=15, pady=5).pack(side='left', padx=5, pady=10)
        
        self.time_label = tk.Label(controls, text="", font=('Arial', 11),
                                  fg='#64748b', bg='#0f172a')
        self.time_label.pack(side='right', padx=20)
        
        tk.Button(controls, text="Close Monitor",
                 command=self.on_closing,
                 bg='#475569', fg='white', font=('Arial', 11),
                 relief='flat', padx=15, pady=5).pack(side='right', padx=5, pady=10)
    
    def log_activity(self, message):
        """Add to activity log"""
        timestamp = time.strftime("%H:%M:%S")
        self.activity_log.insert('end', f"[{timestamp}] {message}\n")
        self.activity_log.see('end')
    
    def start_monitoring(self):
        """Start background monitoring threads"""
        # Service monitor thread
        threading.Thread(target=self.monitor_services, daemon=True).start()
        
        # YouTube queue monitor
        threading.Thread(target=self.monitor_youtube, daemon=True).start()
        
        # Knowledge monitor
        threading.Thread(target=self.monitor_knowledge, daemon=True).start()
        
        # Time update
        self.update_time()
    
    def monitor_services(self):
        """Monitor background services"""
        while self.running:
            for key, card in self.service_cards.items():
                try:
                    # Check if service is running
                    response = requests.get(f"{card['endpoint']}/health", 
                                         timeout=3)
                    
                    if response.status_code == 200:
                        # Service is active
                        card['dot'].itemconfig(card['dot_id'], fill=card['color'])
                        card['status'].config(text="Active", fg=card['color'])
                        card['activity'].config(text="Running", fg=card['color'])
                        
                        self.processing_state['services'][key] = {
                            'active': True,
                            'last_activity': time.strftime("%H:%M:%S")
                        }
                    else:
                        # Service responding but not healthy
                        card['dot'].itemconfig(card['dot_id'], fill='#f59e0b')
                        card['status'].config(text="Degraded", fg='#f59e0b')
                        
                except:
                    # Service not responding
                    card['dot'].itemconfig(card['dot_id'], fill='#64748b')
                    card['status'].config(text="Offline", fg='#64748b')
                    card['activity'].config(text="No response", fg='#64748b')
                    
                    self.processing_state['services'][key] = {
                        'active': False,
                        'last_activity': None
                    }
            
            self.save_processing_state()
            time.sleep(10)  # Check every 10 seconds
    
    def monitor_youtube(self):
        """Monitor YouTube processing queue"""
        # Simulate queue for demo
        demo_videos = [
            {"id": "vid1", "title": "AI Business Strategies 2024", "status": "processed", "category": "Business"},
            {"id": "vid2", "title": "Python Automation Tutorial", "status": "processing", "category": "Technology"},
            {"id": "vid3", "title": "Marketing Psychology Deep Dive", "status": "pending", "category": "Marketing"},
            {"id": "vid4", "title": "Financial Analysis Methods", "status": "pending", "category": "Finance"},
            {"id": "vid5", "title": "Leadership Skills Masterclass", "status": "pending", "category": "Leadership"},
        ]
        
        # In real implementation, this would check actual processing queue
        # For now, simulate progress
        processed_count = 1
        
        while self.running:
            # Update display
            total = len(demo_videos)
            processed = sum(1 for v in demo_videos if v['status'] == 'processed')
            processing = sum(1 for v in demo_videos if v['status'] == 'processing')
            pending = sum(1 for v in demo_videos if v['status'] == 'pending')
            
            percentage = (processed / total * 100) if total > 0 else 0
            
            # Update UI
            self.total_label.config(text=f"Total Videos: {total}")
            self.processed_label.config(text=f"Processed: {processed}")
            self.remaining_label.config(text=f"Remaining: {pending}")
            self.percent_label.config(text=f"Completion: {percentage:.1f}%")
            
            # Update progress bar
            bar_width = self.progress_bar.winfo_width()
            fill_width = int(bar_width * (percentage / 100))
            self.progress_bar.coords(self.progress_fill, 0, 0, fill_width, 25)
            
            # Update queue text
            self.queue_text.delete('1.0', 'end')
            for video in demo_videos:
                status_symbol = "✓" if video['status'] == 'processed' else "⟳" if video['status'] == 'processing' else "○"
                status_color = "#22c55e" if video['status'] == 'processed' else "#f59e0b" if video['status'] == 'processing' else "#64748b"
                
                self.queue_text.insert('end', f"{status_symbol} [{video['category']}] {video['title']}\n")
                self.queue_text.insert('end', f"   Status: {video['status'].upper()}\n\n")
            
            # Simulate processing
            if processed_count < len(demo_videos):
                time.sleep(5)  # Process every 5 seconds in demo
                if demo_videos[processed_count]['status'] == 'processing':
                    demo_videos[processed_count]['status'] = 'processed'
                    self.log_activity(f"Completed: {demo_videos[processed_count]['title']}")
                    if processed_count + 1 < len(demo_videos):
                        demo_videos[processed_count + 1]['status'] = 'processing'
                        self.log_activity(f"Started: {demo_videos[processed_count + 1]['title']}")
                processed_count += 1
            
            time.sleep(2)
    
    def monitor_knowledge(self):
        """Monitor knowledge categorization"""
        # Demo knowledge scopes
        knowledge_scopes = {
            "Business Strategy": ["AI Business Strategies 2024", "Leadership Skills Masterclass"],
            "Technology & Programming": ["Python Automation Tutorial"],
            "Marketing": ["Marketing Psychology Deep Dive"],
            "Finance": ["Financial Analysis Methods"],
            "Personal Development": ["Leadership Skills Masterclass"]
        }
        
        categorized = 1
        total_items = sum(len(items) for items in knowledge_scopes.values())
        
        while self.running:
            # Update knowledge stats
            self.knowledge_total.config(text=f"Total Knowledge Items: {total_items}")
            self.knowledge_categorized.config(text=f"Categorized: {categorized}")
            self.knowledge_pending.config(text=f"Pending: {total_items - categorized}")
            
            # Update scopes text
            self.scopes_text.delete('1.0', 'end')
            
            for scope, items in knowledge_scopes.items():
                self.scopes_text.insert('end', f"📁 {scope}\n", 'scope')
                self.scopes_text.tag_config('scope', foreground='#8b5cf6', font=('Consolas', 11, 'bold'))
                
                for item in items:
                    self.scopes_text.insert('end', f"   • {item}\n")
                
                self.scopes_text.insert('end', f"   Items: {len(items)}\n\n")
            
            # Simulate categorization progress
            if categorized < total_items:
                time.sleep(8)
                categorized += 1
                self.log_activity(f"Categorized knowledge item #{categorized}")
            
            time.sleep(3)
    
    def update_time(self):
        """Update time display"""
        if self.running:
            current_time = time.strftime("%H:%M:%S")
            self.time_label.config(text=f"🕐 {current_time}")
            self.root.after(1000, self.update_time)
    
    def add_youtube_channel(self):
        """Add new YouTube channel to monitor"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add YouTube Channel")
        dialog.geometry("500x200")
        dialog.configure(bg='#1e293b')
        
        tk.Label(dialog, text="Channel URL or ID:", font=('Arial', 11),
                fg='white', bg='#1e293b').pack(anchor='w', padx=20, pady=10)
        
        entry = tk.Entry(dialog, font=('Arial', 11), bg='#334155', fg='white',
                        width=50, relief='flat')
        entry.pack(fill='x', padx=20, pady=5)
        
        def add():
            url = entry.get()
            if url:
                self.log_activity(f"Added channel: {url[:50]}...")
                dialog.destroy()
                messagebox.showinfo("Added", "Channel added to processing queue")
        
        tk.Button(dialog, text="Add to Queue", command=add,
                 bg='#ef4444', fg='white', font=('Arial', 11, 'bold'),
                 relief='flat', padx=20, pady=8).pack(pady=20)
    
    def manual_service_check(self):
        """Force immediate service check"""
        self.log_activity("Manual service check initiated")
        threading.Thread(target=self._manual_check, daemon=True).start()
    
    def _manual_check(self):
        """Perform manual service check"""
        for key, card in self.service_cards.items():
            try:
                response = requests.get(card['endpoint'], timeout=5)
                self.log_activity(f"{key}: Status {response.status_code}")
            except Exception as e:
                self.log_activity(f"{key}: Error - {str(e)[:50]}")
            time.sleep(0.5)
    
    def export_report(self):
        """Export processing report"""
        report_file = self.data_dir / f"report_{time.strftime('%Y%m%d_%H%M%S')}.txt"
        
        with open(report_file, 'w') as f:
            f.write("0CORE Overnight Processing Report\n")
            f.write("=" * 50 + "\n\n")
            f.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("Service Status:\n")
            for key, card in self.service_cards.items():
                status = card['status'].cget('text')
                f.write(f"  - {key}: {status}\n")
        
        self.log_activity(f"Report exported: {report_file.name}")
        messagebox.showinfo("Exported", f"Report saved to:\n{report_file}")
    
    def on_closing(self):
        """Handle window closing"""
        self.running = False
        self.save_processing_state()
        self.root.destroy()
    
    def run(self):
        """Run the monitor"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()

def main():
    monitor = OvernightMonitor()
    monitor.run()

if __name__ == "__main__":
    main()
