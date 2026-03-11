#!/usr/bin/env python3
"""
📁 2026 BUSINESS IDEAS FOLDER INGESTION SYSTEM
Monitors and processes your entire business ideas folder structure

Core Features:
- Full folder structure monitoring
- Real-time file detection and processing
- Business intelligence extraction
- Revenue opportunity identification
- Cross-project relationship mapping
"""

import os
import json
import time
import hashlib
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Set
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import threading
import subprocess

class BusinessIdeasIngestionSystem:
    def __init__(self):
        self.workspace = Path(__file__).parent
        self.business_ideas_root = Path("f:/2026 BUSINESS IDEAS")
        self.ingestion_dir = self.workspace / "business_ideas_ingestion"
        self.processed_dir = self.ingestion_dir / "processed"
        self.catalog_dir = self.ingestion_dir / "catalog"
        self.relationships_dir = self.ingestion_dir / "relationships"
        self.notifications_dir = self.ingestion_dir / "notifications"
        
        # Create directories
        for dir_path in [self.ingestion_dir, self.processed_dir, self.catalog_dir, self.relationships_dir, self.notifications_dir]:
            dir_path.mkdir(exist_ok=True)
        
        # Folder structure to monitor
        self.monitored_folders = {
            "00_CORE": {
                "path": self.business_ideas_root / "00 CORE",
                "description": "Core business systems and infrastructure",
                "priority": "high",
                "business_units": ["softdev", "ai_orchestration", "data_intelligence"]
            },
            "01_BUSINESS_IDEAS": {
                "path": self.business_ideas_root / "01 BUSINESS IDEAS",
                "description": "Primary business concepts and opportunities",
                "priority": "high",
                "business_units": ["all"]
            },
            "02_PROJECTS": {
                "path": self.business_ideas_root / "02 PROJECTS",
                "description": "Active project implementations",
                "priority": "medium",
                "business_units": ["softdev", "photography"]
            },
            "03_COMPANIES": {
                "path": self.business_ideas_root / "03 COMPANIES",
                "description": "Company structures and entities",
                "priority": "high",
                "business_units": ["all"]
            },
            "04_MARKET_RESEARCH": {
                "path": self.business_ideas_root / "04 MARKET RESEARCH",
                "description": "Market analysis and research data",
                "priority": "medium",
                "business_units": ["all"]
            },
            "05_TECHNOLOGY": {
                "path": self.business_ideas_root / "05 TECHNOLOGY",
                "description": "Technology stack and implementations",
                "priority": "high",
                "business_units": ["softdev", "ai_orchestration"]
            },
            "06_FINANCE": {
                "path": self.business_ideas_root / "06 FINANCE",
                "description": "Financial models and projections",
                "priority": "high",
                "business_units": ["all"]
            },
            "07_MARKETING": {
                "path": self.business_ideas_root / "07 MARKETING",
                "description": "Marketing strategies and materials",
                "priority": "medium",
                "business_units": ["all"]
            },
            "08_LEGAL": {
                "path": self.business_ideas_root / "08 LEGAL",
                "description": "Legal documents and compliance",
                "priority": "medium",
                "business_units": ["all"]
            },
            "09_PARTNERSHIPS": {
                "path": self.business_ideas_root / "09 PARTNERSHIPS",
                "description": "Partnership opportunities and agreements",
                "priority": "medium",
                "business_units": ["all"]
            },
            "10_RESOURCES": {
                "path": self.business_ideas_root / "10 RESOURCES",
                "description": "Resources and assets",
                "priority": "low",
                "business_units": ["all"]
            }
        }
        
        # File processing queue
        self.processing_queue = []
        self.processing_lock = threading.Lock()
        
        # Catalog database
        self.catalog_file = self.catalog_dir / "business_ideas_catalog.json"
        self.catalog = self.load_catalog()
        
        # Notification system
        self.notification_file = self.notifications_dir / "latest_notification.json"
        
        # Relationship mapping
        self.relationships_file = self.relationships_dir / "project_relationships.json"
        self.relationships = self.load_relationships()
    
    def load_catalog(self) -> Dict[str, Any]:
        """Load existing catalog or create new one"""
        if self.catalog_file.exists():
            try:
                with open(self.catalog_file, 'r') as f:
                    return json.load(f)
            except:
                pass
        
        return {
            "created": datetime.now().isoformat(),
            "last_updated": datetime.now().isoformat(),
            "total_files": 0,
            "folders_monitored": len(self.monitored_folders),
            "categories": {},
            "business_units": {},
            "revenue_opportunities": [],
            "project_relationships": [],
            "files_processed": [],
            "folder_statistics": {}
        }
    
    def load_relationships(self) -> Dict[str, Any]:
        """Load existing relationships or create new one"""
        if self.relationships_file.exists():
            try:
                with open(self.relationships_file, 'r') as f:
                    return json.load(f)
            except:
                pass
        
        return {
            "created": datetime.now().isoformat(),
            "last_updated": datetime.now().isoformat(),
            "dependencies": {},
            "synergies": {},
            "conflicts": {},
            "integrations": {},
            "project_hierarchy": {}
        }
    
    def save_catalog(self):
        """Save catalog to file"""
        self.catalog["last_updated"] = datetime.now().isoformat()
        with open(self.catalog_file, 'w') as f:
            json.dump(self.catalog, f, indent=2)
    
    def save_relationships(self):
        """Save relationships to file"""
        self.relationships["last_updated"] = datetime.now().isoformat()
        with open(self.relationships_file, 'w') as f:
            json.dump(self.relationships, f, indent=2)
    
    def send_notification(self, notification_type: str, message: str, details: Dict[str, Any] = None):
        """Send notification about ingestion activity"""
        
        notification = {
            "timestamp": datetime.now().isoformat(),
            "type": notification_type,
            "message": message,
            "details": details or {},
            "system_status": self.get_system_status()
        }
        
        # Save notification
        with open(self.notification_file, 'w') as f:
            json.dump(notification, f, indent=2)
        
        # Also add to notification log
        notification_log = self.notifications_dir / "notification_log.json"
        log_entries = []
        
        if notification_log.exists():
            try:
                with open(notification_log, 'r') as f:
                    log_entries = json.load(f)
            except:
                log_entries = []
        
        log_entries.append(notification)
        
        # Keep last 100 notifications
        log_entries = log_entries[-100:]
        
        with open(notification_log, 'w') as f:
            json.dump(log_entries, f, indent=2)
        
        # Print notification
        print(f"🔔 [{notification_type.upper()}] {message}")
        if details:
            for key, value in details.items():
                print(f"   {key}: {value}")
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get current system status"""
        return {
            "folders_monitored": len(self.monitored_folders),
            "files_in_queue": len(self.processing_queue),
            "files_processed": self.catalog["total_files"],
            "categories_identified": len(self.catalog["categories"]),
            "relationships_mapped": len(self.relationships["dependencies"]),
            "last_activity": datetime.now().isoformat()
        }
    
    def scan_existing_structure(self):
        """Scan existing folder structure and catalog files"""
        print("🔍 Scanning existing 2026 BUSINESS IDEAS structure...")
        
        total_files = 0
        folder_stats = {}
        
        for folder_name, folder_info in self.monitored_folders.items():
            folder_path = folder_info["path"]
            
            if not folder_path.exists():
                print(f"  ⚠️  Folder not found: {folder_path}")
                continue
            
            files = list(folder_path.rglob("*"))
            files = [f for f in files if f.is_file()]
            
            folder_stats[folder_name] = {
                "total_files": len(files),
                "file_types": {},
                "size_mb": sum(f.stat().st_size for f in files) / (1024*1024),
                "last_modified": max(f.stat().st_mtime for f in files) if files else 0
            }
            
            # Count file types
            for file_path in files:
                ext = file_path.suffix.lower()
                folder_stats[folder_name]["file_types"][ext] = folder_stats[folder_name]["file_types"].get(ext, 0) + 1
            
            total_files += len(files)
            print(f"  📁 {folder_name}: {len(files)} files, {folder_stats[folder_name]['size_mb']:.1f} MB")
        
        self.catalog["folder_statistics"] = folder_stats
        self.catalog["total_files"] = total_files
        self.save_catalog()
        
        self.send_notification("structure_scan_complete", 
                              f"Scanned {len(self.monitored_folders)} folders with {total_files} files",
                              {
                                  "total_folders": len(self.monitored_folders),
                                  "total_files": total_files,
                                  "folders_found": list(folder_stats.keys())
                              })
        
        return folder_stats
    
    def analyze_business_idea_file(self, file_path: Path, folder_name: str) -> Dict[str, Any]:
        """Analyze a business idea file for intelligence"""
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            return {"error": f"Failed to read file: {e}"}
        
        # Basic analysis
        word_count = len(content.split())
        char_count = len(content)
        
        # Business concept detection
        business_concepts = self.extract_business_concepts(content)
        
        # Revenue opportunity detection
        revenue_opportunities = self.extract_revenue_opportunities(content)
        
        # Technology requirements
        tech_requirements = self.extract_technology_requirements(content)
        
        # Market analysis
        market_analysis = self.extract_market_analysis(content)
        
        # Business unit mapping
        business_units = self.map_to_business_units(content, folder_name)
        
        # Project complexity
        complexity = self.assess_project_complexity(content, business_concepts, tech_requirements)
        
        # Implementation timeline
        timeline = self.estimate_implementation_timeline(complexity, business_concepts)
        
        # Investment requirements
        investment = self.estimate_investment_requirements(complexity, tech_requirements, revenue_opportunities)
        
        return {
            "file_info": {
                "name": file_path.name,
                "folder": folder_name,
                "size": file_path.stat().st_size,
                "modified": datetime.fromtimestamp(file_path.stat().st_mtime).isoformat()
            },
            "content_stats": {
                "word_count": word_count,
                "char_count": char_count
            },
            "business_analysis": {
                "concepts": business_concepts,
                "revenue_opportunities": revenue_opportunities,
                "tech_requirements": tech_requirements,
                "market_analysis": market_analysis
            },
            "implementation": {
                "business_units": business_units,
                "complexity": complexity,
                "timeline": timeline,
                "investment": investment
            },
            "processing_date": datetime.now().isoformat()
        }
    
    def extract_business_concepts(self, content: str) -> List[str]:
        """Extract business concepts from content"""
        concepts = []
        content_lower = content.lower()
        
        # Business concept keywords
        concept_keywords = {
            "saas": "Software as a Service",
            "marketplace": "Marketplace Platform",
            "subscription": "Subscription Model",
            "freemium": "Freemium Model",
            "b2b": "B2B Business",
            "b2c": "B2C Business",
            "platform": "Platform Business",
            "ecosystem": "Business Ecosystem",
            "franchise": "Franchise Model",
            "licensing": "Licensing Model",
            "consulting": "Consulting Services",
            "agency": "Agency Model",
            "product": "Product Business",
            "service": "Service Business"
        }
        
        for keyword, concept in concept_keywords.items():
            if keyword in content_lower:
                concepts.append(concept)
        
        return list(set(concepts))
    
    def extract_revenue_opportunities(self, content: str) -> List[Dict[str, Any]]:
        """Extract revenue opportunities from content"""
        opportunities = []
        content_lower = content.lower()
        
        # Revenue indicators
        revenue_keywords = {
            "subscription": {"type": "recurring", "potential": "high"},
            "licensing": {"type": "scalable", "potential": "high"},
            "consulting": {"type": "services", "potential": "medium"},
            "advertising": {"type": "scale", "potential": "medium"},
            "commission": {"type": "transaction", "potential": "medium"},
            "freemium": {"type": "hybrid", "potential": "high"},
            "marketplace": {"type": "commission", "potential": "high"},
            "product": {"type": "one_time", "potential": "medium"},
            "service": {"type": "recurring", "potential": "medium"}
        }
        
        for keyword, opp_info in revenue_keywords.items():
            if keyword in content_lower:
                opportunities.append({
                    "type": opp_info["type"],
                    "potential": opp_info["potential"],
                    "keyword": keyword
                })
        
        return opportunities
    
    def extract_technology_requirements(self, content: str) -> List[str]:
        """Extract technology requirements from content"""
        tech_stack = []
        content_lower = content.lower()
        
        # Technology keywords
        tech_keywords = [
            "python", "javascript", "react", "vue", "angular", "node", "django", "flask",
            "docker", "kubernetes", "aws", "azure", "gcp", "database", "sql", "nosql",
            "api", "microservices", "blockchain", "ai", "ml", "mobile", "web", "cloud",
            "serverless", "devops", "ci/cd", "git", "linux", "windows", "macos"
        ]
        
        for tech in tech_keywords:
            if tech in content_lower:
                tech_stack.append(tech)
        
        return list(set(tech_stack))
    
    def extract_market_analysis(self, content: str) -> Dict[str, Any]:
        """Extract market analysis from content"""
        content_lower = content.lower()
        
        market_indicators = {
            "market_size": 0,
            "competition": "unknown",
            "growth_potential": "unknown",
            "target_audience": [],
            "geographic_focus": []
        }
        
        # Market size indicators
        size_keywords = ["billion", "million", "market size", "tam", "sam", "som"]
        for keyword in size_keywords:
            if keyword in content_lower:
                market_indicators["market_size"] += 1
        
        # Competition indicators
        if "competition" in content_lower or "competitor" in content_lower:
            market_indicators["competition"] = "analyzed"
        
        # Growth indicators
        growth_keywords = ["growth", "expanding", "emerging", "growing"]
        for keyword in growth_keywords:
            if keyword in content_lower:
                market_indicators["growth_potential"] = "high"
                break
        
        return market_indicators
    
    def map_to_business_units(self, content: str, folder_name: str) -> List[str]:
        """Map content to business units"""
        units = []
        content_lower = content.lower()
        
        # Base units from folder
        folder_info = self.monitored_folders.get(folder_name, {})
        base_units = folder_info.get("business_units", [])
        
        if "all" in base_units:
            units = ["farm_biofuel", "softdev", "photography", "nonprofit", "container_kingdom", "ai_orchestration", "data_intelligence"]
        else:
            units = base_units.copy()
        
        # Content-specific mapping
        if "farm" in content_lower or "agriculture" in content_lower or "biofuel" in content_lower:
            units.append("farm_biofuel")
        
        if "software" in content_lower or "development" in content_lower or "code" in content_lower:
            units.append("softdev")
        
        if "photo" in content_lower or "camera" in content_lower or "image" in content_lower:
            units.append("photography")
        
        if "nonprofit" in content_lower or "charity" in content_lower or "donation" in content_lower:
            units.append("nonprofit")
        
        if "container" in content_lower or "orchestration" in content_lower:
            units.extend(["container_kingdom", "softdev"])
        
        if "ai" in content_lower or "machine learning" in content_lower or "intelligence" in content_lower:
            units.extend(["ai_orchestration", "data_intelligence"])
        
        return list(set(units))
    
    def assess_project_complexity(self, content: str, concepts: List[str], tech_requirements: List[str]) -> str:
        """Assess project complexity"""
        complexity_score = 0
        
        # Concept complexity
        high_complexity_concepts = ["platform", "ecosystem", "marketplace", "franchise"]
        for concept in concepts:
            if concept.lower() in high_complexity_concepts:
                complexity_score += 3
        
        # Technology complexity
        complexity_score += len(tech_requirements)
        
        # Content length as complexity indicator
        word_count = len(content.split())
        if word_count > 1000:
            complexity_score += 2
        elif word_count > 500:
            complexity_score += 1
        
        if complexity_score > 8:
            return "high"
        elif complexity_score > 4:
            return "medium"
        else:
            return "low"
    
    def estimate_implementation_timeline(self, complexity: str, concepts: List[str]) -> str:
        """Estimate implementation timeline"""
        base_timelines = {
            "low": "1-3 months",
            "medium": "3-6 months",
            "high": "6-12 months"
        }
        
        base_timeline = base_timelines[complexity]
        
        # Adjust for concept complexity
        if "platform" in concepts or "ecosystem" in concepts:
            if complexity == "medium":
                return "6-9 months"
            elif complexity == "high":
                return "9-18 months"
        
        return base_timeline
    
    def estimate_investment_requirements(self, complexity: str, tech_requirements: List[str], revenue_opportunities: List[Dict]) -> Dict[str, Any]:
        """Estimate investment requirements"""
        
        base_investments = {
            "low": {"min": 5000, "max": 25000},
            "medium": {"min": 25000, "max": 100000},
            "high": {"min": 100000, "max": 500000}
        }
        
        base_range = base_investments[complexity]
        
        # Adjust for technology requirements
        tech_multiplier = 1.0 + (len(tech_requirements) * 0.1)
        
        # Adjust for revenue opportunities
        revenue_multiplier = 1.0
        high_potential_count = sum(1 for opp in revenue_opportunities if opp.get("potential") == "high")
        if high_potential_count > 2:
            revenue_multiplier = 1.5
        elif high_potential_count > 0:
            revenue_multiplier = 1.2
        
        adjusted_min = int(base_range["min"] * tech_multiplier * revenue_multiplier)
        adjusted_max = int(base_range["max"] * tech_multiplier * revenue_multiplier)
        
        return {
            "estimated_range": {"min": adjusted_min, "max": adjusted_max},
            "complexity_factor": complexity,
            "tech_factor": tech_multiplier,
            "revenue_factor": revenue_multiplier
        }
    
    def map_project_relationships(self, file_analysis: Dict[str, Any], file_path: Path):
        """Map relationships between projects"""
        
        project_name = file_path.stem
        business_units = file_analysis.get("implementation", {}).get("business_units", [])
        tech_requirements = file_analysis.get("business_analysis", {}).get("tech_requirements", [])
        concepts = file_analysis.get("business_analysis", {}).get("concepts", [])
        
        # Find dependencies
        for existing_project in self.catalog.get("files_processed", []):
            existing_units = existing_project.get("business_units", [])
            existing_tech = existing_project.get("tech_requirements", [])
            
            # Check for shared business units
            shared_units = set(business_units) & set(existing_units)
            if shared_units:
                if project_name not in self.relationships["synergies"]:
                    self.relationships["synergies"][project_name] = []
                self.relationships["synergies"][project_name].append({
                    "related_project": existing_project.get("filename", "unknown"),
                    "relationship_type": "shared_business_units",
                    "shared_elements": list(shared_units)
                })
            
            # Check for shared technology
            shared_tech = set(tech_requirements) & set(existing_tech)
            if shared_tech:
                if project_name not in self.relationships["dependencies"]:
                    self.relationships["dependencies"][project_name] = []
                self.relationships["dependencies"][project_name].append({
                    "related_project": existing_project.get("filename", "unknown"),
                    "relationship_type": "shared_technology",
                    "shared_elements": list(shared_tech)
                })
    
    def process_file(self, file_path: Path, folder_name: str) -> Dict[str, Any]:
        """Process a single file from business ideas folder"""
        
        # Check if already processed
        file_hash = self.calculate_file_hash(file_path)
        
        # Check if file exists in catalog
        for processed_file in self.catalog["files_processed"]:
            if processed_file.get("file_hash") == file_hash:
                return {"status": "already_processed", "file_id": processed_file["id"]}
        
        # Analyze the file
        analysis = self.analyze_business_idea_file(file_path, folder_name)
        
        if "error" in analysis:
            self.send_notification("processing_error", f"Failed to analyze {file_path.name}", 
                                {"error": analysis["error"], "folder": folder_name})
            return analysis
        
        # Add metadata
        analysis["file_hash"] = file_hash
        analysis["file_id"] = hashlib.md5(f"{file_path}_{time.time()}".encode()).hexdigest()[:8]
        
        # Map relationships
        self.map_project_relationships(analysis, file_path)
        
        # Update catalog
        catalog_entry = {
            "id": analysis["file_id"],
            "filename": file_path.name,
            "folder": folder_name,
            "processed_date": datetime.now().isoformat(),
            "business_concepts": analysis["business_analysis"]["concepts"],
            "business_units": analysis["implementation"]["business_units"],
            "revenue_opportunities": analysis["business_analysis"]["revenue_opportunities"],
            "complexity": analysis["implementation"]["complexity"],
            "investment": analysis["implementation"]["investment"],
            "file_hash": file_hash
        }
        
        self.catalog["files_processed"].append(catalog_entry)
        self.catalog["total_files"] += 1
        
        # Update categories
        for concept in analysis["business_analysis"]["concepts"]:
            if concept not in self.catalog["categories"]:
                self.catalog["categories"][concept] = 0
            self.catalog["categories"][concept] += 1
        
        # Update business units
        for unit in analysis["implementation"]["business_units"]:
            if unit not in self.catalog["business_units"]:
                self.catalog["business_units"][unit] = 0
            self.catalog["business_units"][unit] += 1
        
        # Add revenue opportunities
        if analysis["business_analysis"]["revenue_opportunities"]:
            self.catalog["revenue_opportunities"].append({
                "file_id": analysis["file_id"],
                "opportunities": analysis["business_analysis"]["revenue_opportunities"],
                "filename": file_path.name,
                "folder": folder_name
            })
        
        # Save catalog and relationships
        self.save_catalog()
        self.save_relationships()
        
        # Send notification
        self.send_notification("business_idea_processed", 
                              f"Successfully analyzed business idea: {file_path.name}",
                              {
                                  "folder": folder_name,
                                  "concepts": analysis["business_analysis"]["concepts"],
                                  "business_units": analysis["implementation"]["business_units"],
                                  "complexity": analysis["implementation"]["complexity"],
                                  "investment_range": analysis["implementation"]["investment"]["estimated_range"]
                              })
        
        return analysis
    
    def calculate_file_hash(self, file_path: Path) -> str:
        """Calculate MD5 hash of file"""
        hash_md5 = hashlib.md5()
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    
    def start_monitoring(self):
        """Start monitoring all business ideas folders"""
        
        class BusinessIdeasHandler(FileSystemEventHandler):
            def __init__(self, ingestion_system):
                self.ingestion_system = ingestion_system
                self.debounce_times = {}
            
            def on_created(self, event):
                if event.is_directory:
                    return
                
                file_path = Path(event.src_path)
                
                # Debounce rapid file creations
                current_time = time.time()
                file_key = str(file_path)
                
                if file_key in self.debounce_times:
                    if current_time - self.debounce_times[file_key] < 1.0:
                        return
                
                self.debounce_times[file_key] = current_time
                
                # Find which folder
                folder_name = None
                for name, folder_info in self.ingestion_system.monitored_folders.items():
                    if folder_info["path"] in file_path.parents:
                        folder_name = name
                        break
                
                if folder_name:
                    # Add to processing queue
                    with self.ingestion_system.processing_lock:
                        self.ingestion_system.processing_queue.append((file_path, folder_name))
                    
                    self.ingestion_system.send_notification("business_idea_detected", 
                                                          f"New business idea detected: {file_path.name}",
                                                          {
                                                              "folder": folder_name,
                                                              "size": file_path.stat().st_size,
                                                              "queue_position": len(self.ingestion_system.processing_queue)
                                                          })
        
        # Create and start observers
        observers = []
        
        for folder_name, folder_info in self.monitored_folders.items():
            folder_path = folder_info["path"]
            
            if not folder_path.exists():
                print(f"  ⚠️  Folder not found: {folder_path}")
                continue
            
            event_handler = BusinessIdeasHandler(self)
            observer = Observer()
            observer.schedule(event_handler, str(folder_path), recursive=True)
            observer.start()
            observers.append(observer)
            
            print(f"🔍 Started monitoring: {folder_name} -> {folder_path}")
        
        # Processing thread
        def process_queue():
            while True:
                with self.processing_lock:
                    if self.processing_queue:
                        file_path, folder_name = self.processing_queue.pop(0)
                        
                        # Process file
                        self.process_file(file_path, folder_name)
                        
                        # Brief pause to prevent overwhelming
                        time.sleep(1)
                
                time.sleep(2)
        
        processing_thread = threading.Thread(target=process_queue, daemon=True)
        processing_thread.start()
        
        self.send_notification("business_ideas_monitoring_started", 
                              "Business Ideas Ingestion System is now monitoring folders",
                              {
                                  "folders_monitored": len([f for f in self.monitored_folders.values() if f["path"].exists()]),
                                  "processed_files": self.catalog["total_files"]
                              })
        
        return observers
    
    def get_ingestion_status(self) -> Dict[str, Any]:
        """Get current ingestion status"""
        return {
            "system_active": True,
            "folders_monitored": {name: str(info["path"]) for name, info in self.monitored_folders.items()},
            "files_processed": self.catalog["total_files"],
            "categories_found": list(self.catalog["categories"].keys()),
            "business_units_found": list(self.catalog["business_units"].keys()),
            "revenue_opportunities": len(self.catalog["revenue_opportunities"]),
            "relationships_mapped": len(self.relationships["dependencies"]) + len(self.relationships["synergies"]),
            "queue_length": len(self.processing_queue),
            "last_notification": self.get_latest_notification()
        }
    
    def get_latest_notification(self) -> Dict[str, Any]:
        """Get latest notification"""
        try:
            with open(self.notification_file, 'r') as f:
                return json.load(f)
        except:
            return {"message": "No notifications yet"}
    
    def create_business_summary(self) -> Dict[str, Any]:
        """Create comprehensive business ideas summary"""
        
        # Calculate statistics
        total_investment_min = 0
        total_investment_max = 0
        high_complexity_projects = 0
        revenue_opportunity_count = 0
        
        for file_data in self.catalog["files_processed"]:
            if "investment" in file_data:
                investment = file_data["investment"]["estimated_range"]
                total_investment_min += investment["min"]
                total_investment_max += investment["max"]
            
            if file_data.get("complexity") == "high":
                high_complexity_projects += 1
            
            if file_data.get("revenue_opportunities"):
                revenue_opportunity_count += len(file_data["revenue_opportunities"])
        
        summary = {
            "generated": datetime.now().isoformat(),
            "ingestion_stats": {
                "total_files": self.catalog["total_files"],
                "folders_monitored": len(self.monitored_folders),
                "categories": len(self.catalog["categories"]),
                "business_units": len(self.catalog["business_units"]),
                "revenue_opportunities": revenue_opportunity_count
            },
            "financial_analysis": {
                "total_investment_range": {
                    "min": total_investment_min,
                    "max": total_investment_max
                },
                "high_complexity_projects": high_complexity_projects
            },
            "business_intelligence": {
                "top_concepts": sorted(self.catalog["categories"].items(), 
                                   key=lambda x: x[1], reverse=True)[:10],
                "top_business_units": sorted(self.catalog["business_units"].items(), 
                                          key=lambda x: x[1], reverse=True)[:5],
                "project_relationships": {
                    "dependencies": len(self.relationships["dependencies"]),
                    "synergies": len(self.relationships["synergies"])
                }
            },
            "recent_projects": self.catalog["files_processed"][-10:],
            "high_value_opportunities": sorted(self.catalog["revenue_opportunities"], 
                                            key=lambda x: len(x["opportunities"]), 
                                            reverse=True)[:5]
        }
        
        return summary

def main():
    print("📁 BUSINESS IDEAS FOLDER INGESTION SYSTEM")
    print("=" * 70)
    print("🔍 Monitoring your entire 2026 BUSINESS IDEAS folder structure...")
    print("📊 Processing and analyzing business ideas automatically...")
    print("🔔 Sending notifications for all activities...")
    print()
    
    # Create ingestion system
    system = BusinessIdeasIngestionSystem()
    
    print("📁 Business Ideas Folders to Monitor:")
    for folder_name, folder_info in system.monitored_folders.items():
        exists = folder_info["path"].exists()
        status = "✅" if exists else "❌"
        print(f"  {status} {folder_name}: {folder_info['path']}")
        print(f"     {folder_info['description']}")
    
    print()
    print("🔍 Scanning existing structure...")
    system.scan_existing_structure()
    
    print()
    print("🚀 Starting real-time monitoring...")
    
    # Start monitoring
    observers = system.start_monitoring()
    
    print("✅ System is now active!")
    print("🔔 Drop files into any business ideas folder to see notifications")
    print()
    print("📊 Current Status:")
    status = system.get_ingestion_status()
    for key, value in status.items():
        print(f"  {key}: {value}")
    
    print()
    print("📋 Instructions:")
    print("1. Add business idea files to any monitored folder")
    print("2. System will automatically detect and analyze them")
    print("3. Check notifications for real-time updates")
    print("4. Monitor catalog for processed intelligence")
    print()
    print("🔔 Notification file location:")
    print(f"  {system.notification_file}")
    print()
    print("📊 Catalog file location:")
    print(f"  {system.catalog_file}")
    print()
    print("🔗 Relationships file location:")
    print(f"  {system.relationships_file}")
    print()
    print("⏹️  Press Ctrl+C to stop monitoring")
    
    try:
        # Keep the script running
        while True:
            time.sleep(15)
            
            # Show periodic status
            current_status = system.get_ingestion_status()
            if current_status["files_processed"] > status["files_processed"]:
                print(f"📈 Progress: {current_status['files_processed']} files processed")
                status = current_status
    
    except KeyboardInterrupt:
        print("\n🛑 Stopping monitoring...")
        
        # Stop observers
        for observer in observers:
            observer.stop()
            observer.join()
        
        print("✅ Monitoring stopped")
        
        # Create final summary
        summary = system.create_business_summary()
        summary_file = system.ingestion_dir / "business_ideas_summary.json"
        
        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2)
        
        print(f"📊 Final summary saved: {summary_file}")
        print(f"📈 Total files processed: {summary['ingestion_stats']['total_files']}")
        print(f"💰 Total investment range: ${summary['financial_analysis']['total_investment_range']['min']:,.0f} - ${summary['financial_analysis']['total_investment_range']['max']:,.0f}")
        print(f"🔗 Relationships mapped: {summary['business_intelligence']['project_relationships']['dependencies'] + summary['business_intelligence']['project_relationships']['synergies']}")

if __name__ == "__main__":
    main()
