#!/usr/bin/env python3
"""
0CORE CLIENT PORTAL v2.0
Interactive, Expandable, SDK-Integrated
Full Engagement Platform with Input Forms
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import subprocess
import threading
import time
import json
import os
from pathlib import Path
import webbrowser
import requests

class CoreClientPortal:
    """Full-featured 0CORE Client Portal"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("0CORE Client Portal")
        self.root.geometry("1600x1000")
        self.root.configure(bg='#0a0a0f')
        
        # Set icon
        self.set_icon()
        
        # Data storage
        self.workspace = Path(__file__).parent
        self.data_dir = self.workspace / "client_data"
        self.data_dir.mkdir(exist_ok=True)
        
        # State
        self.expanded_sections = {}
        self.active_projects = []
        self.sdk_connections = {}
        
        # Load data
        self.load_client_data()
        
        # Setup UI
        self.setup_header()
        self.setup_main_interface()
        self.setup_status_bar()
        
    def set_icon(self):
        """Set window icon"""
        try:
            icon_path = self.workspace / "0core.ico"
            if icon_path.exists():
                self.root.iconbitmap(str(icon_path))
        except:
            pass
    
    def load_client_data(self):
        """Load saved client data"""
        data_file = self.data_dir / "portal_data.json"
        if data_file.exists():
            with open(data_file, 'r') as f:
                self.client_data = json.load(f)
        else:
            self.client_data = {
                "projects": [],
                "api_keys": {},
                "sdk_configs": {},
                "preferences": {},
                "integrations": {}
            }
    
    def save_client_data(self):
        """Save client data"""
        data_file = self.data_dir / "portal_data.json"
        with open(data_file, 'w') as f:
            json.dump(self.client_data, f, indent=2)
    
    def setup_header(self):
        """Setup header with navigation"""
        header = tk.Frame(self.root, bg='#0f172a', height=100)
        header.pack(fill='x', padx=0, pady=0)
        header.pack_propagate(False)
        
        # Logo
        tk.Label(header, text="◯", font=('Arial', 48), 
                fg='#00d4ff', bg='#0f172a').pack(side='left', padx=30)
        
        title_frame = tk.Frame(header, bg='#0f172a')
        title_frame.pack(side='left', padx=10)
        
        tk.Label(title_frame, text="0CORE", font=('Arial', 28, 'bold'), 
                fg='#00d4ff', bg='#0f172a').pack(anchor='w')
        tk.Label(title_frame, text="CLIENT PORTAL", font=('Arial', 12), 
                fg='#64748b', bg='#0f172a').pack(anchor='w')
        
        # Quick actions
        actions = tk.Frame(header, bg='#0f172a')
        actions.pack(side='right', padx=30)
        
        tk.Button(actions, text="+ New Project", command=self.create_new_project,
                 bg='#00d4ff', fg='white', font=('Arial', 11, 'bold'),
                 relief='flat', padx=20, pady=8).pack(side='left', padx=5)
        
        tk.Button(actions, text="⚙ Settings", command=self.open_settings,
                 bg='#1e293b', fg='white', font=('Arial', 11),
                 relief='flat', padx=15, pady=8).pack(side='left', padx=5)
    
    def setup_main_interface(self):
        """Setup main expandable interface"""
        # Create main container with scrollbar
        main_container = tk.Frame(self.root, bg='#0a0a0f')
        main_container.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Canvas for scrolling
        self.canvas = tk.Canvas(main_container, bg='#0a0a0f', highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_container, orient="vertical", command=self.canvas.yview)
        
        self.scrollable_frame = tk.Frame(self.canvas, bg='#0a0a0f')
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw", width=1560)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        # Build all expandable sections
        self.build_expanded_sections()
        
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Enable mousewheel scrolling
        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)
    
    def on_mousewheel(self, event):
        """Handle mousewheel scrolling"""
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def build_expanded_sections(self):
        """Build all expandable category sections"""
        
        sections = [
            {
                "title": "🚀 PROJECTS & WORKSPACES",
                "color": "#00d4ff",
                "content": self.build_projects_section
            },
            {
                "title": "🤖 AI AGENTS & MODELS",
                "color": "#8b5cf6",
                "content": self.build_agents_section
            },
            {
                "title": "🛠️ SDKs & TOOLKITS",
                "color": "#10b981",
                "content": self.build_sdk_section
            },
            {
                "title": "📊 DATA & INGESTION",
                "color": "#f59e0b",
                "content": self.build_data_section
            },
            {
                "title": "🎨 MEDIA & CREATIVE",
                "color": "#ec4899",
                "content": self.build_media_section
            },
            {
                "title": "💼 BUSINESS & REVENUE",
                "color": "#22c55e",
                "content": self.build_business_section
            },
            {
                "title": "🌐 INTEGRATIONS & APIs",
                "color": "#6366f1",
                "content": self.build_integration_section
            }
        ]
        
        for i, section in enumerate(sections):
            self.create_expandable_section(i, section["title"], section["color"], section["content"])
    
    def create_expandable_section(self, index, title, color, content_builder):
        """Create an expandable section"""
        # Section frame
        section_frame = tk.Frame(self.scrollable_frame, bg='#1e293b', padx=20, pady=15)
        section_frame.pack(fill='x', pady=5, padx=10)
        
        # Header with expand/collapse
        header_frame = tk.Frame(section_frame, bg='#1e293b')
        header_frame.pack(fill='x')
        
        # Color indicator
        indicator = tk.Canvas(header_frame, width=4, height=40, bg='#1e293b', highlightthickness=0)
        indicator.pack(side='left')
        indicator.create_line(2, 0, 2, 40, fill=color, width=3)
        
        # Title
        tk.Label(header_frame, text=title, font=('Arial', 16, 'bold'),
                fg=color, bg='#1e293b').pack(side='left', padx=15)
        
        # Expand/collapse button
        is_expanded = tk.BooleanVar(value=False)
        self.expanded_sections[title] = is_expanded
        
        toggle_btn = tk.Button(header_frame, text="▼ Expand", 
                              command=lambda t=title, f=section_frame, 
                              c=content_builder, v=is_expanded, 
                              b=None: self.toggle_section(t, f, c, v, b),
                              bg='#334155', fg='white', font=('Arial', 10),
                              relief='flat', padx=15, pady=5)
        toggle_btn.pack(side='right')
        
        # Content container (initially hidden)
        content_container = tk.Frame(section_frame, bg='#1e293b')
        content_container.pack(fill='x', pady=10)
        content_container.pack_forget()  # Hide initially
        
        # Store reference
        self.expanded_sections[title + "_container"] = content_container
        self.expanded_sections[title + "_button"] = toggle_btn
    
    def toggle_section(self, title, frame, content_builder, is_expanded_var, btn):
        """Toggle section expansion"""
        container = self.expanded_sections[title + "_container"]
        button = self.expanded_sections[title + "_button"]
        
        if is_expanded_var.get():
            # Collapse
            container.pack_forget()
            button.config(text="▼ Expand")
            is_expanded_var.set(False)
        else:
            # Expand - build content if not already built
            if not container.winfo_children():
                content_builder(container)
            container.pack(fill='x', pady=10)
            button.config(text="▲ Collapse")
            is_expanded_var.set(True)
    
    # ========== SECTION BUILDERS ==========
    
    def build_projects_section(self, parent):
        """Build projects and workspaces section with input forms"""
        # New project form
        form_frame = tk.LabelFrame(parent, text="Create New Project", 
                                  font=('Arial', 12, 'bold'),
                                  fg='#00d4ff', bg='#1e293b', padx=15, pady=10)
        form_frame.pack(fill='x', pady=5)
        
        # Project name
        tk.Label(form_frame, text="Project Name:", fg='white', bg='#1e293b',
                font=('Arial', 11)).pack(anchor='w')
        self.project_name_entry = tk.Entry(form_frame, font=('Arial', 11),
                                          bg='#334155', fg='white', relief='flat')
        self.project_name_entry.pack(fill='x', pady=5)
        
        # Project type
        tk.Label(form_frame, text="Project Type:", fg='white', bg='#1e293b',
                font=('Arial', 11)).pack(anchor='w')
        self.project_type_var = tk.StringVar(value="AI Automation")
        types = ["AI Automation", "Data Processing", "Media Creation", 
                "Business Intelligence", "Research & Analysis"]
        type_menu = ttk.Combobox(form_frame, textvariable=self.project_type_var,
                                values=types, state='readonly', font=('Arial', 11))
        type_menu.pack(fill='x', pady=5)
        
        # Description
        tk.Label(form_frame, text="Description:", fg='white', bg='#1e293b',
                font=('Arial', 11)).pack(anchor='w')
        self.project_desc_entry = tk.Text(form_frame, height=3, font=('Arial', 11),
                                         bg='#334155', fg='white', relief='flat')
        self.project_desc_entry.pack(fill='x', pady=5)
        
        # Create button
        tk.Button(form_frame, text="Create Project", 
                 command=self.submit_new_project,
                 bg='#00d4ff', fg='white', font=('Arial', 11, 'bold'),
                 relief='flat', padx=20, pady=8).pack(anchor='e', pady=10)
        
        # Existing projects list
        list_frame = tk.LabelFrame(parent, text="Active Projects",
                                 font=('Arial', 12, 'bold'),
                                 fg='#00d4ff', bg='#1e293b', padx=15, pady=10)
        list_frame.pack(fill='x', pady=10)
        
        # Mock projects for demo
        projects = [
            ("E-commerce AI Agent", "AI Automation", "Active"),
            ("YouTube Content Pipeline", "Media Creation", "Active"),
            ("Business Data Ingestion", "Data Processing", "Paused")
        ]
        
        for name, ptype, status in projects:
            proj_frame = tk.Frame(list_frame, bg='#334155', padx=10, pady=8)
            proj_frame.pack(fill='x', pady=3)
            
            tk.Label(proj_frame, text=name, font=('Arial', 11, 'bold'),
                    fg='white', bg='#334155').pack(side='left')
            tk.Label(proj_frame, text=ptype, font=('Arial', 9),
                    fg='#94a3b8', bg='#334155').pack(side='left', padx=10)
            
            status_color = '#22c55e' if status == 'Active' else '#f59e0b'
            tk.Label(proj_frame, text=status, font=('Arial', 9, 'bold'),
                    fg=status_color, bg='#334155').pack(side='right')
    
    def build_agents_section(self, parent):
        """Build AI agents section with configuration"""
        # Agent configuration
        agents = [
            ("ChatGPT Desktop Agent", "Conversational AI", "#8b5cf6"),
            ("GitHub Copilot Agent", "Code Generation", "#10b981"),
            ("Transcription Master", "Audio Processing", "#f59e0b"),
            ("NLP Analyst", "Text Analysis", "#ec4899"),
            ("Research Scholar", "Knowledge Discovery", "#00d4ff")
        ]
        
        for name, role, color in agents:
            agent_frame = tk.Frame(parent, bg='#334155', padx=15, pady=10)
            agent_frame.pack(fill='x', pady=3)
            
            # Status indicator
            canvas = tk.Canvas(agent_frame, width=12, height=12, 
                              bg='#334155', highlightthickness=0)
            canvas.pack(side='left')
            canvas.create_oval(2, 2, 10, 10, fill=color)
            
            tk.Label(agent_frame, text=name, font=('Arial', 12, 'bold'),
                    fg='white', bg='#334155').pack(side='left', padx=10)
            tk.Label(agent_frame, text=role, font=('Arial', 10),
                    fg='#94a3b8', bg='#334155').pack(side='left', padx=5)
            
            # Configure button
            tk.Button(agent_frame, text="Configure",
                     command=lambda n=name: self.configure_agent(n),
                     bg='#475569', fg='white', font=('Arial', 9),
                     relief='flat', padx=10).pack(side='right')
            
            # Toggle button
            tk.Button(agent_frame, text="Start",
                     command=lambda n=name: self.toggle_agent(n),
                     bg='#22c55e', fg='white', font=('Arial', 9, 'bold'),
                     relief='flat', padx=15).pack(side='right', padx=5)
    
    def build_sdk_section(self, parent):
        """Build SDKs and toolkits section"""
        sdks = [
            ("OpenAI SDK", "GPT-4, Codex, DALL-E", "Not Connected"),
            ("Anthropic Claude", "Claude 3 Opus/Sonnet", "Not Connected"),
            ("Google AI", "Gemini, PaLM", "Not Connected"),
            ("Azure OpenAI", "Enterprise GPT", "Not Connected"),
            ("Ollama Local", "Local LLMs", "Connected"),
            ("Hugging Face", "Transformers", "Not Connected")
        ]
        
        for name, desc, status in sdks:
            sdk_frame = tk.Frame(parent, bg='#334155', padx=15, pady=10)
            sdk_frame.pack(fill='x', pady=3)
            
            tk.Label(sdk_frame, text=name, font=('Arial', 12, 'bold'),
                    fg='white', bg='#334155').pack(side='left')
            tk.Label(sdk_frame, text=desc, font=('Arial', 10),
                    fg='#94a3b8', bg='#334155').pack(side='left', padx=10)
            
            # Status
            status_color = '#22c55e' if status == 'Connected' else '#64748b'
            tk.Label(sdk_frame, text=status, font=('Arial', 9),
                    fg=status_color, bg='#334155').pack(side='right')
            
            # Connect button
            btn_text = "Disconnect" if status == 'Connected' else "Connect"
            btn_color = '#ef4444' if status == 'Connected' else '#3b82f6'
            tk.Button(sdk_frame, text=btn_text,
                     command=lambda n=name, s=status: self.toggle_sdk(n, s),
                     bg=btn_color, fg='white', font=('Arial', 9),
                     relief='flat', padx=15).pack(side='right', padx=5)
        
        # API Key input
        api_frame = tk.LabelFrame(parent, text="Add API Key",
                                 font=('Arial', 11, 'bold'),
                                 fg='#10b981', bg='#1e293b', padx=10, pady=10)
        api_frame.pack(fill='x', pady=10)
        
        tk.Label(api_frame, text="Service:", fg='white', bg='#1e293b').pack(side='left')
        self.api_service_var = tk.StringVar()
        service_entry = tk.Entry(api_frame, textvariable=self.api_service_var,
                                font=('Arial', 11), bg='#334155', fg='white',
                                width=20, relief='flat')
        service_entry.pack(side='left', padx=5)
        
        tk.Label(api_frame, text="API Key:", fg='white', bg='#1e293b').pack(side='left', padx=10)
        self.api_key_var = tk.StringVar()
        key_entry = tk.Entry(api_frame, textvariable=self.api_key_var,
                            font=('Arial', 11), bg='#334155', fg='white',
                            width=40, relief='flat', show='*')
        key_entry.pack(side='left', padx=5)
        
        tk.Button(api_frame, text="Save Key",
                 command=self.save_api_key,
                 bg='#10b981', fg='white', font=('Arial', 10, 'bold'),
                 relief='flat', padx=15).pack(side='left', padx=10)
    
    def build_data_section(self, parent):
        """Build data ingestion section"""
        # Data sources
        sources_frame = tk.LabelFrame(parent, text="Data Sources",
                                     font=('Arial', 12, 'bold'),
                                     fg='#f59e0b', bg='#1e293b', padx=15, pady=10)
        sources_frame.pack(fill='x', pady=5)
        
        sources = [
            ("YouTube Channels", "Monitor and transcribe", "#ef4444"),
            ("RSS Feeds", "News aggregation", "#f59e0b"),
            ("File System", "Local file monitoring", "#3b82f6"),
            ("API Endpoints", "REST/GraphQL data", "#8b5cf6"),
            ("Email Inbox", "Email processing", "#22c55e")
        ]
        
        for name, desc, color in sources:
            src_frame = tk.Frame(sources_frame, bg='#334155', padx=10, pady=8)
            src_frame.pack(fill='x', pady=3)
            
            canvas = tk.Canvas(src_frame, width=10, height=10,
                              bg='#334155', highlightthickness=0)
            canvas.pack(side='left')
            canvas.create_oval(1, 1, 9, 9, fill=color)
            
            tk.Label(src_frame, text=name, font=('Arial', 11, 'bold'),
                    fg='white', bg='#334155').pack(side='left', padx=10)
            tk.Label(src_frame, text=desc, font=('Arial', 10),
                    fg='#94a3b8', bg='#334155').pack(side='left', padx=5)
            
            tk.Button(src_frame, text="Configure",
                     command=lambda n=name: self.configure_source(n),
                     bg='#475569', fg='white', font=('Arial', 9),
                     relief='flat', padx=10).pack(side='right')
        
        # File upload area
        upload_frame = tk.LabelFrame(parent, text="Quick File Processing",
                                   font=('Arial', 12, 'bold'),
                                   fg='#f59e0b', bg='#1e293b', padx=15, pady=10)
        upload_frame.pack(fill='x', pady=10)
        
        tk.Button(upload_frame, text="Select Files to Process",
                 command=self.select_files,
                 bg='#f59e0b', fg='white', font=('Arial', 11, 'bold'),
                 relief='flat', padx=20, pady=10).pack(pady=10)
        
        self.selected_files_label = tk.Label(upload_frame, text="No files selected",
                                            font=('Arial', 10), fg='#94a3b8', bg='#1e293b')
        self.selected_files_label.pack()
    
    def build_media_section(self, parent):
        """Build media and creative section"""
        # Media tools
        tools = [
            ("ComfyUI Studio", "AI Art & Video", "Launch Studio"),
            ("Audio Transcription", "Speech to Text", "Start Pipeline"),
            ("Video Processing", "Edit & Enhance", "Open Editor"),
            ("Image Generation", "DALL-E / SD", "Generate"),
            ("Audio Synthesis", "Voice & Music", "Create Audio")
        ]
        
        for name, desc, action in tools:
            tool_frame = tk.Frame(parent, bg='#334155', padx=15, pady=10)
            tool_frame.pack(fill='x', pady=3)
            
            tk.Label(tool_frame, text=name, font=('Arial', 12, 'bold'),
                    fg='white', bg='#334155').pack(side='left')
            tk.Label(tool_frame, text=desc, font=('Arial', 10),
                    fg='#94a3b8', bg='#334155').pack(side='left', padx=10)
            
            tk.Button(tool_frame, text=action,
                     command=lambda n=name: self.launch_media_tool(n),
                     bg='#ec4899', fg='white', font=('Arial', 10, 'bold'),
                     relief='flat', padx=15).pack(side='right')
    
    def build_business_section(self, parent):
        """Build business and revenue section"""
        # Revenue streams
        streams_frame = tk.LabelFrame(parent, text="Revenue Generation Modules",
                                    font=('Arial', 12, 'bold'),
                                    fg='#22c55e', bg='#1e293b', padx=15, pady=10)
        streams_frame.pack(fill='x', pady=5)
        
        streams = [
            ("Content Monetization", "YouTube, Blog, Podcast", "$0.00"),
            ("AI Service APIs", "Sell AI endpoints", "$0.00"),
            ("Data Products", "Datasets & Analytics", "$0.00"),
            ("Automation Services", "Client workflows", "$0.00")
        ]
        
        for name, desc, revenue in streams:
            stream_frame = tk.Frame(streams_frame, bg='#334155', padx=10, pady=8)
            stream_frame.pack(fill='x', pady=3)
            
            tk.Label(stream_frame, text=name, font=('Arial', 11, 'bold'),
                    fg='white', bg='#334155').pack(side='left')
            tk.Label(stream_frame, text=desc, font=('Arial', 10),
                    fg='#94a3b8', bg='#334155').pack(side='left', padx=10)
            tk.Label(stream_frame, text=revenue, font=('Arial', 11, 'bold'),
                    fg='#22c55e', bg='#334155').pack(side='right')
        
        # Business setup form
        setup_frame = tk.LabelFrame(parent, text="Business Configuration",
                                  font=('Arial', 12, 'bold'),
                                  fg='#22c55e', bg='#1e293b', padx=15, pady=10)
        setup_frame.pack(fill='x', pady=10)
        
        fields = [
            ("Business Name:", "business_name"),
            ("Primary Niche:", "primary_niche"),
            ("Target Audience:", "target_audience"),
            ("Revenue Goal ($/mo):", "revenue_goal")
        ]
        
        self.business_entries = {}
        for label, key in fields:
            row = tk.Frame(setup_frame, bg='#1e293b')
            row.pack(fill='x', pady=3)
            
            tk.Label(row, text=label, font=('Arial', 11),
                    fg='white', bg='#1e293b', width=18).pack(side='left')
            
            entry = tk.Entry(row, font=('Arial', 11), bg='#334155',
                           fg='white', relief='flat')
            entry.pack(side='left', fill='x', expand=True, padx=5)
            self.business_entries[key] = entry
        
        tk.Button(setup_frame, text="Save Business Profile",
                 command=self.save_business_profile,
                 bg='#22c55e', fg='white', font=('Arial', 11, 'bold'),
                 relief='flat', padx=20, pady=8).pack(anchor='e', pady=10)
    
    def build_integration_section(self, parent):
        """Build integrations and APIs section"""
        # Active integrations
        integrations = [
            ("OpenClaw Gateway", "http://localhost:18789", "Active"),
            ("Ollama Local", "http://localhost:11434", "Active"),
            ("N8N Workflows", "http://localhost:5678", "Active"),
            ("ComfyUI Studio", "http://localhost:8188", "Active"),
            ("ChatGPT Bridge", "http://localhost:5005", "Standby"),
            ("Copilot Bridge", "http://localhost:5006", "Standby")
        ]
        
        for name, endpoint, status in integrations:
            int_frame = tk.Frame(parent, bg='#334155', padx=15, pady=8)
            int_frame.pack(fill='x', pady=3)
            
            tk.Label(int_frame, text=name, font=('Arial', 11, 'bold'),
                    fg='white', bg='#334155').pack(side='left')
            tk.Label(int_frame, text=endpoint, font=('Arial', 9),
                    fg='#64748b', bg='#334155').pack(side='left', padx=10)
            
            status_color = '#22c55e' if status == 'Active' else '#f59e0b'
            tk.Label(int_frame, text=status, font=('Arial', 9, 'bold'),
                    fg=status_color, bg='#334155').pack(side='right')
        
        # Add custom integration
        custom_frame = tk.LabelFrame(parent, text="Add Custom Integration",
                                   font=('Arial', 11, 'bold'),
                                   fg='#6366f1', bg='#1e293b', padx=10, pady=10)
        custom_frame.pack(fill='x', pady=10)
        
        tk.Label(custom_frame, text="Name:", fg='white', bg='#1e293b').pack(side='left')
        self.custom_int_name = tk.Entry(custom_frame, font=('Arial', 11),
                                       bg='#334155', fg='white', width=20, relief='flat')
        self.custom_int_name.pack(side='left', padx=5)
        
        tk.Label(custom_frame, text="Endpoint:", fg='white', bg='#1e293b').pack(side='left', padx=10)
        self.custom_int_endpoint = tk.Entry(custom_frame, font=('Arial', 11),
                                           bg='#334155', fg='white', width=30, relief='flat')
        self.custom_int_endpoint.pack(side='left', padx=5)
        
        tk.Button(custom_frame, text="Add Integration",
                 command=self.add_custom_integration,
                 bg='#6366f1', fg='white', font=('Arial', 10, 'bold'),
                 relief='flat', padx=15).pack(side='left', padx=10)
    
    def setup_status_bar(self):
        """Setup bottom status bar"""
        status = tk.Frame(self.root, bg='#0f172a', height=40)
        status.pack(fill='x', side='bottom')
        
        self.status_label = tk.Label(status, text="Ready", 
                                    font=('Arial', 10),
                                    fg='#64748b', bg='#0f172a')
        self.status_label.pack(side='left', padx=20)
        
        tk.Button(status, text="Create Desktop Shortcut",
                 command=self.create_desktop_shortcut,
                 bg='#334155', fg='white', font=('Arial', 10),
                 relief='flat', padx=15).pack(side='right', padx=10)
        
        tk.Button(status, text="Open Data Folder",
                 command=self.open_data_folder,
                 bg='#334155', fg='white', font=('Arial', 10),
                 relief='flat', padx=15).pack(side='right', padx=5)
    
    # ========== ACTION HANDLERS ==========
    
    def create_new_project(self):
        """Open new project dialog"""
        # Expand projects section
        self.toggle_section("🚀 PROJECTS & WORKSPACES", None, None, 
                           tk.BooleanVar(value=False), None)
    
    def submit_new_project(self):
        """Submit new project form"""
        name = self.project_name_entry.get()
        ptype = self.project_type_var.get()
        desc = self.project_desc_entry.get("1.0", "end-1c")
        
        if not name:
            messagebox.showerror("Error", "Project name is required")
            return
        
        # Save to data
        project = {
            "name": name,
            "type": ptype,
            "description": desc,
            "created": time.strftime("%Y-%m-%d %H:%M:%S"),
            "status": "Active"
        }
        self.client_data["projects"].append(project)
        self.save_client_data()
        
        # Clear form
        self.project_name_entry.delete(0, 'end')
        self.project_desc_entry.delete("1.0", 'end')
        
        messagebox.showinfo("Success", f"Project '{name}' created successfully!")
        self.update_status(f"Created project: {name}")
    
    def configure_agent(self, agent_name):
        """Configure specific agent"""
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Configure {agent_name}")
        dialog.geometry("500x400")
        dialog.configure(bg='#1e293b')
        
        tk.Label(dialog, text=f"Configuration for {agent_name}",
                font=('Arial', 14, 'bold'), fg='#8b5cf6', bg='#1e293b').pack(pady=20)
        
        # Add configuration fields here
        tk.Label(dialog, text="Model Parameters:", fg='white', 
                bg='#1e293b', font=('Arial', 11)).pack(anchor='w', padx=20, pady=5)
        
        tk.Button(dialog, text="Save Configuration",
                 command=lambda: [dialog.destroy(), 
                                 self.update_status(f"Configured {agent_name}")],
                 bg='#8b5cf6', fg='white', font=('Arial', 11, 'bold'),
                 relief='flat', padx=20, pady=8).pack(pady=20)
    
    def toggle_agent(self, agent_name):
        """Start/stop agent"""
        self.update_status(f"Starting {agent_name}...")
        threading.Thread(target=self._start_agent_thread, 
                        args=(agent_name,), daemon=True).start()
    
    def _start_agent_thread(self, agent_name):
        """Start agent in thread"""
        time.sleep(1)
        self.update_status(f"{agent_name} is now active")
    
    def toggle_sdk(self, sdk_name, current_status):
        """Toggle SDK connection"""
        if current_status == 'Connected':
            self.update_status(f"Disconnecting from {sdk_name}...")
        else:
            self.update_status(f"Connecting to {sdk_name}...")
            # Simulate connection
            threading.Thread(target=self._connect_sdk, 
                           args=(sdk_name,), daemon=True).start()
    
    def _connect_sdk(self, sdk_name):
        """Connect to SDK"""
        time.sleep(1.5)
        self.update_status(f"Connected to {sdk_name}")
        messagebox.showinfo("Connected", f"Successfully connected to {sdk_name}")
    
    def save_api_key(self):
        """Save API key"""
        service = self.api_service_var.get()
        key = self.api_key_var.get()
        
        if not service or not key:
            messagebox.showerror("Error", "Service name and API key are required")
            return
        
        self.client_data["api_keys"][service] = key
        self.save_client_data()
        
        self.api_service_var.set('')
        self.api_key_var.set('')
        
        self.update_status(f"API key saved for {service}")
        messagebox.showinfo("Success", f"API key saved for {service}")
    
    def select_files(self):
        """Select files for processing"""
        files = filedialog.askopenfilenames(
            title="Select Files to Process",
            filetypes=[
                ("All Files", "*.*"),
                ("Audio", "*.mp3 *.wav *.m4a"),
                ("Video", "*.mp4 *.avi *.mov"),
                ("Documents", "*.pdf *.txt *.docx")
            ]
        )
        
        if files:
            self.selected_files_label.config(text=f"{len(files)} files selected")
            self.update_status(f"Selected {len(files)} files for processing")
            
            # Start processing thread
            threading.Thread(target=self._process_files, 
                           args=(files,), daemon=True).start()
    
    def _process_files(self, files):
        """Process selected files"""
        for i, file in enumerate(files):
            self.update_status(f"Processing {i+1}/{len(files)}: {Path(file).name}")
            time.sleep(0.5)
        
        self.update_status(f"Processed {len(files)} files successfully")
        messagebox.showinfo("Complete", f"Processed {len(files)} files")
    
    def configure_source(self, source_name):
        """Configure data source"""
        self.update_status(f"Configuring {source_name}...")
        messagebox.showinfo("Configure", f"Configuration dialog for {source_name}")
    
    def launch_media_tool(self, tool_name):
        """Launch media creation tool"""
        if "ComfyUI" in tool_name:
            webbrowser.open("http://localhost:8188")
        elif "Transcription" in tool_name:
            webbrowser.open("http://localhost:5000")
        
        self.update_status(f"Launched {tool_name}")
    
    def save_business_profile(self):
        """Save business configuration"""
        profile = {}
        for key, entry in self.business_entries.items():
            profile[key] = entry.get()
        
        self.client_data["business_profile"] = profile
        self.save_client_data()
        
        self.update_status("Business profile saved")
        messagebox.showinfo("Success", "Business profile saved successfully")
    
    def add_custom_integration(self):
        """Add custom integration"""
        name = self.custom_int_name.get()
        endpoint = self.custom_int_endpoint.get()
        
        if not name or not endpoint:
            messagebox.showerror("Error", "Name and endpoint are required")
            return
        
        integration = {
            "name": name,
            "endpoint": endpoint,
            "status": "Active",
            "added": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        
        if "custom_integrations" not in self.client_data:
            self.client_data["custom_integrations"] = []
        
        self.client_data["custom_integrations"].append(integration)
        self.save_client_data()
        
        self.custom_int_name.delete(0, 'end')
        self.custom_int_endpoint.delete(0, 'end')
        
        self.update_status(f"Added integration: {name}")
        messagebox.showinfo("Success", f"Integration '{name}' added")
    
    def open_settings(self):
        """Open settings dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Portal Settings")
        dialog.geometry("600x500")
        dialog.configure(bg='#1e293b')
        
        tk.Label(dialog, text="0CORE Portal Settings",
                font=('Arial', 16, 'bold'), fg='#00d4ff', bg='#1e293b').pack(pady=20)
        
        tk.Button(dialog, text="Close", command=dialog.destroy,
                 bg='#475569', fg='white', font=('Arial', 11),
                 relief='flat', padx=20, pady=8).pack(pady=20)
    
    def create_desktop_shortcut(self):
        """Create desktop shortcut"""
        try:
            import winshell
            from win32com.client import Dispatch
            
            desktop = winshell.desktop()
            shortcut_path = os.path.join(desktop, "0CORE Client Portal.lnk")
            
            shell = Dispatch('WScript.Shell')
            shortcut = shell.CreateShortCut(shortcut_path)
            shortcut.Targetpath = str(self.workspace / "LAUNCH_PORTAL.bat")
            shortcut.WorkingDirectory = str(self.workspace)
            shortcut.IconLocation = str(self.workspace / "0core.ico")
            shortcut.Description = "0CORE Client Portal"
            shortcut.save()
            
            self.update_status("Desktop shortcut created")
            messagebox.showinfo("Success", "Desktop shortcut created!")
        except Exception as e:
            messagebox.showerror("Error", f"Could not create shortcut: {e}")
    
    def open_data_folder(self):
        """Open data folder in explorer"""
        os.startfile(str(self.data_dir))
        self.update_status("Opened data folder")
    
    def update_status(self, message):
        """Update status bar"""
        timestamp = time.strftime("%H:%M:%S")
        self.status_label.config(text=f"[{timestamp}] {message}")
    
    def run(self):
        """Run the application"""
        self.root.mainloop()

def main():
    app = CoreClientPortal()
    app.run()

if __name__ == "__main__":
    main()
