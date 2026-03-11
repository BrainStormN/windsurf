#!/usr/bin/env python3
"""
📚 LLM INGESTION SYSTEM WITH REAL-TIME MONITORING
Monitors folders for new LLM data, processes and catalogs automatically

Core Features:
- Real-time folder monitoring
- Automatic file ingestion
- Content categorization
- Progress notifications
- Business intelligence extraction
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

class LLMIngestionSystem:
    def __init__(self):
        self.workspace = Path(__file__).parent
        self.ingestion_dir = self.workspace / "llm_ingestion"
        self.processed_dir = self.ingestion_dir / "processed"
        self.catalog_dir = self.ingestion_dir / "catalog"
        self.notifications_dir = self.ingestion_dir / "notifications"
        
        # Create directories
        for dir_path in [self.ingestion_dir, self.processed_dir, self.catalog_dir, self.notifications_dir]:
            dir_path.mkdir(exist_ok=True)
        
        # Ingestion areas
        self.ingestion_areas = {
            "llm_exports": self.ingestion_dir / "llm_exports",
            "business_concepts": self.ingestion_dir / "business_concepts", 
            "project_docs": self.ingestion_dir / "project_docs",
            "market_research": self.ingestion_dir / "market_research",
            "ai_models": self.ingestion_dir / "ai_models",
            "code_snippets": self.ingestion_dir / "code_snippets"
        }
        
        # Create ingestion areas
        for area_name, area_path in self.ingestion_areas.items():
            area_path.mkdir(exist_ok=True)
        
        # File processing queue
        self.processing_queue = []
        self.processing_lock = threading.Lock()
        
        # Catalog database
        self.catalog_file = self.catalog_dir / "ingestion_catalog.json"
        self.catalog = self.load_catalog()
        
        # Notification system
        self.notification_file = self.notifications_dir / "latest_notification.json"
        
        # File type handlers
        self.file_handlers = {
            ".txt": self.process_text_file,
            ".md": self.process_markdown_file,
            ".json": self.process_json_file,
            ".csv": self.process_csv_file,
            ".py": self.process_code_file,
            ".js": self.process_code_file,
            ".html": self.process_html_file,
            ".pdf": self.process_pdf_file
        }
        
        # Content categories
        self.content_categories = {
            "business_strategy": ["strategy", "business", "revenue", "profit", "market"],
            "technology": ["code", "software", "api", "database", "algorithm"],
            "ai_ml": ["ai", "ml", "model", "neural", "training", "dataset"],
            "marketing": ["marketing", "sales", "customer", "brand", "advertising"],
            "operations": ["operations", "process", "workflow", "automation", "efficiency"],
            "finance": ["finance", "budget", "cost", "investment", "roi"],
            "innovation": ["innovation", "idea", "concept", "invention", "patent"]
        }
    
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
            "categories": {},
            "business_units": {},
            "revenue_opportunities": [],
            "files_processed": []
        }
    
    def save_catalog(self):
        """Save catalog to file"""
        self.catalog["last_updated"] = datetime.now().isoformat()
        with open(self.catalog_file, 'w') as f:
            json.dump(self.catalog, f, indent=2)
    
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
            "ingestion_areas": len(self.ingestion_areas),
            "files_in_queue": len(self.processing_queue),
            "files_processed": self.catalog["total_files"],
            "categories_identified": len(self.catalog["categories"]),
            "last_activity": datetime.now().isoformat()
        }
    
    def calculate_file_hash(self, file_path: Path) -> str:
        """Calculate MD5 hash of file"""
        hash_md5 = hashlib.md5()
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    
    def categorize_content(self, content: str, filename: str) -> List[str]:
        """Categorize content based on keywords"""
        content_lower = content.lower()
        filename_lower = filename.lower()
        
        categories = []
        
        for category, keywords in self.content_categories.items():
            score = 0
            
            # Check content keywords
            for keyword in keywords:
                if keyword in content_lower:
                    score += content_lower.count(keyword)
            
            # Check filename keywords
            for keyword in keywords:
                if keyword in filename_lower:
                    score += filename_lower.count(keyword) * 2
            
            if score > 0:
                categories.append((category, score))
        
        # Sort by score and return category names
        categories.sort(key=lambda x: x[1], reverse=True)
        return [cat[0] for cat in categories]
    
    def extract_business_intelligence(self, content: str, categories: List[str]) -> Dict[str, Any]:
        """Extract business intelligence from content"""
        intelligence = {
            "revenue_opportunities": [],
            "cost_savings": [],
            "strategic_insights": [],
            "action_items": [],
            "risk_factors": []
        }
        
        content_lower = content.lower()
        
        # Revenue opportunities
        revenue_keywords = ["revenue", "income", "profit", "monetize", "sell", "market", "customer"]
        for keyword in revenue_keywords:
            if keyword in content_lower:
                # Extract sentences containing revenue keywords
                sentences = content.split('.')
                for sentence in sentences:
                    if keyword in sentence.lower():
                        intelligence["revenue_opportunities"].append(sentence.strip())
        
        # Cost savings
        cost_keywords = ["cost", "save", "reduce", "optimize", "efficient", "cut"]
        for keyword in cost_keywords:
            if keyword in content_lower:
                sentences = content.split('.')
                for sentence in sentences:
                    if keyword in sentence.lower():
                        intelligence["cost_savings"].append(sentence.strip())
        
        # Strategic insights
        strategic_keywords = ["strategy", "plan", "goal", "objective", "vision", "mission"]
        for keyword in strategic_keywords:
            if keyword in content_lower:
                sentences = content.split('.')
                for sentence in sentences:
                    if keyword in sentence.lower():
                        intelligence["strategic_insights"].append(sentence.strip())
        
        return intelligence
    
    def process_text_file(self, file_path: Path) -> Dict[str, Any]:
        """Process text file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            return self.analyze_content(content, file_path)
        except Exception as e:
            return {"error": f"Failed to process text file: {e}"}
    
    def process_markdown_file(self, file_path: Path) -> Dict[str, Any]:
        """Process markdown file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract markdown structure
            lines = content.split('\n')
            headers = [line for line in lines if line.startswith('#')]
            
            result = self.analyze_content(content, file_path)
            result["markdown_structure"] = {
                "headers": headers,
                "header_count": len(headers)
            }
            
            return result
        except Exception as e:
            return {"error": f"Failed to process markdown file: {e}"}
    
    def process_json_file(self, file_path: Path) -> Dict[str, Any]:
        """Process JSON file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            content = json.dumps(data, indent=2)
            result = self.analyze_content(content, file_path)
            result["json_structure"] = {
                "keys": list(data.keys()) if isinstance(data, dict) else [],
                "type": type(data).__name__
            }
            
            return result
        except Exception as e:
            return {"error": f"Failed to process JSON file: {e}"}
    
    def process_csv_file(self, file_path: Path) -> Dict[str, Any]:
        """Process CSV file"""
        try:
            import csv
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                rows = list(reader)
            
            content = '\n'.join(['\t'.join(row) for row in rows])
            result = self.analyze_content(content, file_path)
            result["csv_structure"] = {
                "rows": len(rows),
                "columns": len(rows[0]) if rows else 0,
                "headers": rows[0] if rows else []
            }
            
            return result
        except Exception as e:
            return {"error": f"Failed to process CSV file: {e}"}
    
    def process_code_file(self, file_path: Path) -> Dict[str, Any]:
        """Process code file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            result = self.analyze_content(content, file_path)
            
            # Code-specific analysis
            lines = content.split('\n')
            functions = [line for line in lines if 'def ' in line or 'function ' in line]
            classes = [line for line in lines if 'class ' in line]
            imports = [line for line in lines if 'import ' in line or 'from ' in line]
            
            result["code_structure"] = {
                "functions": functions,
                "classes": classes,
                "imports": imports,
                "lines_of_code": len(lines)
            }
            
            return result
        except Exception as e:
            return {"error": f"Failed to process code file: {e}"}
    
    def process_html_file(self, file_path: Path) -> Dict[str, Any]:
        """Process HTML file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            result = self.analyze_content(content, file_path)
            
            # HTML-specific analysis
            import re
            tags = re.findall(r'<(\w+)', content)
            tag_counts = dict(Counter(tags))
            
            result["html_structure"] = {
                "tags": list(tag_counts.keys()),
                "tag_counts": tag_counts
            }
            
            return result
        except Exception as e:
            return {"error": f"Failed to process HTML file: {e}"}
    
    def process_pdf_file(self, file_path: Path) -> Dict[str, Any]:
        """Process PDF file"""
        # For now, just note that PDF processing requires additional libraries
        return {
            "note": "PDF processing requires additional libraries (PyPDF2, pdfplumber)",
            "file_size": file_path.stat().st_size,
            "suggested_action": "Install PyPDF2 or pdfplumber for full PDF processing"
        }
    
    def analyze_content(self, content: str, file_path: Path) -> Dict[str, Any]:
        """Analyze content and extract intelligence"""
        
        # Basic stats
        word_count = len(content.split())
        char_count = len(content)
        line_count = len(content.split('\n'))
        
        # Categorize content
        categories = self.categorize_content(content, file_path.name)
        
        # Extract business intelligence
        intelligence = self.extract_business_intelligence(content, categories)
        
        # Determine business units
        business_units = self.identify_business_units(content, categories)
        
        # Revenue potential
        revenue_potential = self.assess_revenue_potential(content, categories, intelligence)
        
        return {
            "file_info": {
                "name": file_path.name,
                "size": file_path.stat().st_size,
                "modified": datetime.fromtimestamp(file_path.stat().st_mtime).isoformat()
            },
            "content_stats": {
                "word_count": word_count,
                "char_count": char_count,
                "line_count": line_count
            },
            "categories": categories,
            "business_units": business_units,
            "business_intelligence": intelligence,
            "revenue_potential": revenue_potential,
            "processing_date": datetime.now().isoformat()
        }
    
    def identify_business_units(self, content: str, categories: List[str]) -> List[str]:
        """Identify relevant business units"""
        business_units = []
        content_lower = content.lower()
        
        # Business unit keywords
        unit_keywords = {
            "farm_biofuel": ["farm", "biofuel", "agriculture", "crop", "soil", "energy"],
            "softdev": ["software", "development", "code", "programming", "app", "web"],
            "photography": ["photo", "camera", "image", "video", "creative", "design"],
            "nonprofit": ["nonprofit", "charity", "donation", "fundraising", "mission"]
        }
        
        for unit, keywords in unit_keywords.items():
            if any(keyword in content_lower for keyword in keywords):
                business_units.append(unit)
        
        return business_units
    
    def assess_revenue_potential(self, content: str, categories: List[str], intelligence: Dict[str, Any]) -> Dict[str, Any]:
        """Assess revenue potential of content"""
        
        potential_score = 0
        revenue_streams = []
        
        # High-value categories
        if "business_strategy" in categories:
            potential_score += 30
            revenue_streams.extend(["consulting", "strategy_workshops"])
        
        if "technology" in categories:
            potential_score += 25
            revenue_streams.extend(["software_development", "licensing"])
        
        if "ai_ml" in categories:
            potential_score += 35
            revenue_streams.extend(["ai_models", "api_services", "training"])
        
        if "marketing" in categories:
            potential_score += 20
            revenue_streams.extend(["marketing_services", "content_creation"])
        
        # Business intelligence boost
        if intelligence["revenue_opportunities"]:
            potential_score += len(intelligence["revenue_opportunities"]) * 5
            revenue_streams.append("business_consulting")
        
        if intelligence["cost_savings"]:
            potential_score += len(intelligence["cost_savings"]) * 3
            revenue_streams.append("optimization_consulting")
        
        # Determine potential level
        if potential_score > 50:
            level = "high"
            estimated_value = 50000
        elif potential_score > 25:
            level = "medium"
            estimated_value = 25000
        else:
            level = "low"
            estimated_value = 10000
        
        return {
            "score": potential_score,
            "level": level,
            "estimated_value": estimated_value,
            "revenue_streams": list(set(revenue_streams))
        }
    
    def process_file(self, file_path: Path, ingestion_area: str) -> Dict[str, Any]:
        """Process a single file"""
        
        # Check if already processed
        file_hash = self.calculate_file_hash(file_path)
        
        # Check if file exists in catalog
        for processed_file in self.catalog["files_processed"]:
            if processed_file.get("file_hash") == file_hash:
                return {"status": "already_processed", "file_id": processed_file["id"]}
        
        # Get file handler
        file_ext = file_path.suffix.lower()
        handler = self.file_handlers.get(file_ext, self.process_text_file)
        
        # Process file
        result = handler(file_path)
        
        if "error" in result:
            self.send_notification("processing_error", f"Failed to process {file_path.name}", 
                                {"error": result["error"], "area": ingestion_area})
            return result
        
        # Add metadata
        result["ingestion_area"] = ingestion_area
        result["file_hash"] = file_hash
        result["file_id"] = hashlib.md5(f"{file_path}_{time.time()}".encode()).hexdigest()[:8]
        
        # Update catalog
        self.catalog["files_processed"].append({
            "id": result["file_id"],
            "filename": file_path.name,
            "area": ingestion_area,
            "processed_date": datetime.now().isoformat(),
            "categories": result["categories"],
            "business_units": result["business_units"],
            "revenue_potential": result["revenue_potential"],
            "file_hash": file_hash
        })
        
        self.catalog["total_files"] += 1
        
        # Update categories
        for category in result["categories"]:
            if category not in self.catalog["categories"]:
                self.catalog["categories"][category] = 0
            self.catalog["categories"][category] += 1
        
        # Update business units
        for unit in result["business_units"]:
            if unit not in self.catalog["business_units"]:
                self.catalog["business_units"][unit] = 0
            self.catalog["business_units"][unit] += 1
        
        # Add revenue opportunities
        if result["revenue_potential"]["level"] in ["high", "medium"]:
            self.catalog["revenue_opportunities"].append({
                "file_id": result["file_id"],
                "potential": result["revenue_potential"],
                "filename": file_path.name
            })
        
        # Save catalog
        self.save_catalog()
        
        # Move to processed directory
        processed_path = self.processed_dir / f"{result['file_id']}_{file_path.name}"
        try:
            file_path.rename(processed_path)
        except:
            # If move fails, copy instead
            import shutil
            shutil.copy2(file_path, processed_path)
        
        # Send notification
        self.send_notification("file_processed", 
                              f"Successfully processed {file_path.name}",
                              {
                                  "categories": result["categories"],
                                  "business_units": result["business_units"],
                                  "revenue_potential": result["revenue_potential"]["level"],
                                  "area": ingestion_area
                              })
        
        return result
    
    def start_monitoring(self):
        """Start monitoring all ingestion areas"""
        
        class IngestionHandler(FileSystemEventHandler):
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
                
                # Find which ingestion area
                ingestion_area = None
                for area_name, area_path in self.ingestion_system.ingestion_areas.items():
                    if area_path in file_path.parents:
                        ingestion_area = area_name
                        break
                
                if ingestion_area:
                    # Add to processing queue
                    with self.ingestion_system.processing_lock:
                        self.ingestion_system.processing_queue.append((file_path, ingestion_area))
                    
                    self.ingestion_system.send_notification("file_detected", 
                                                          f"New file detected: {file_path.name}",
                                                          {
                                                              "area": ingestion_area,
                                                              "size": file_path.stat().st_size,
                                                              "queue_position": len(self.ingestion_system.processing_queue)
                                                          })
        
        # Create and start observers
        observers = []
        
        for area_name, area_path in self.ingestion_areas.items():
            event_handler = IngestionHandler(self)
            observer = Observer()
            observer.schedule(event_handler, str(area_path), recursive=False)
            observer.start()
            observers.append(observer)
            
            print(f"🔍 Started monitoring: {area_name} -> {area_path}")
        
        # Processing thread
        def process_queue():
            while True:
                with self.processing_lock:
                    if self.processing_queue:
                        file_path, ingestion_area = self.processing_queue.pop(0)
                        
                        # Process file
                        self.process_file(file_path, ingestion_area)
                        
                        # Brief pause to prevent overwhelming
                        time.sleep(0.5)
                
                time.sleep(1)
        
        processing_thread = threading.Thread(target=process_queue, daemon=True)
        processing_thread.start()
        
        self.send_notification("system_started", 
                              "LLM Ingestion System is now monitoring folders",
                              {
                                  "monitoring_areas": list(self.ingestion_areas.keys()),
                                  "processed_files": self.catalog["total_files"]
                              })
        
        return observers
    
    def get_ingestion_status(self) -> Dict[str, Any]:
        """Get current ingestion status"""
        return {
            "system_active": True,
            "monitoring_areas": {name: str(path) for name, path in self.ingestion_areas.items()},
            "files_processed": self.catalog["total_files"],
            "categories_found": list(self.catalog["categories"].keys()),
            "business_units_found": list(self.catalog["business_units"].keys()),
            "revenue_opportunities": len(self.catalog["revenue_opportunities"]),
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
    
    def create_ingestion_summary(self) -> Dict[str, Any]:
        """Create comprehensive ingestion summary"""
        
        # Calculate statistics
        total_revenue_potential = 0
        high_potential_files = 0
        
        for file_data in self.catalog["files_processed"]:
            if "revenue_potential" in file_data:
                potential = file_data["revenue_potential"]
                total_revenue_potential += potential.get("estimated_value", 0)
                if potential.get("level") == "high":
                    high_potential_files += 1
        
        summary = {
            "generated": datetime.now().isoformat(),
            "ingestion_stats": {
                "total_files": self.catalog["total_files"],
                "categories": len(self.catalog["categories"]),
                "business_units": len(self.catalog["business_units"]),
                "revenue_opportunities": len(self.catalog["revenue_opportunities"])
            },
            "business_intelligence": {
                "total_revenue_potential": total_revenue_potential,
                "high_potential_files": high_potential_files,
                "top_categories": sorted(self.catalog["categories"].items(), 
                                       key=lambda x: x[1], reverse=True)[:5],
                "top_business_units": sorted(self.catalog["business_units"].items(), 
                                          key=lambda x: x[1], reverse=True)[:3]
            },
            "recent_files": self.catalog["files_processed"][-10:],
            "high_value_opportunities": sorted(self.catalog["revenue_opportunities"], 
                                            key=lambda x: x["potential"]["estimated_value"], 
                                            reverse=True)[:5]
        }
        
        return summary

def main():
    print("📚 LLM INGESTION SYSTEM WITH REAL-TIME MONITORING")
    print("=" * 60)
    print("🔍 Monitoring folders for new LLM data...")
    print("📊 Processing and cataloging automatically...")
    print("🔔 Sending notifications for all activities...")
    print()
    
    # Create ingestion system
    system = LLMIngestionSystem()
    
    print("📁 Ingestion Areas Created:")
    for area_name, area_path in system.ingestion_areas.items():
        print(f"  {area_name}: {area_path}")
    
    print()
    print("🚀 Starting real-time monitoring...")
    
    # Start monitoring
    observers = system.start_monitoring()
    
    print("✅ System is now active!")
    print("🔔 Drop files into any ingestion area to see notifications")
    print()
    print("📊 Current Status:")
    status = system.get_ingestion_status()
    for key, value in status.items():
        print(f"  {key}: {value}")
    
    print()
    print("📋 Instructions:")
    print("1. Drop LLM files into any ingestion area folder")
    print("2. System will automatically detect and process them")
    print("3. Check notifications for real-time updates")
    print("4. Monitor catalog for processed intelligence")
    print()
    print("🔔 Notification file location:")
    print(f"  {system.notification_file}")
    print()
    print("📊 Catalog file location:")
    print(f"  {system.catalog_file}")
    print()
    print("⏹️  Press Ctrl+C to stop monitoring")
    
    try:
        # Keep the script running
        while True:
            time.sleep(10)
            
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
        summary = system.create_ingestion_summary()
        summary_file = system.ingestion_dir / "ingestion_summary.json"
        
        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2)
        
        print(f"📊 Final summary saved: {summary_file}")
        print(f"📈 Total files processed: {summary['ingestion_stats']['total_files']}")
        print(f"💰 Total revenue potential: ${summary['business_intelligence']['total_revenue_potential']:,.2f}")

if __name__ == "__main__":
    main()
