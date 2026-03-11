#!/usr/bin/env python3
"""
🔧 INGESTION SYSTEM SETUP
Installs dependencies and configures the LLM ingestion system
"""

import subprocess
import sys
from pathlib import Path

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies for LLM Ingestion System...")
    
    dependencies = [
        "watchdog",  # File system monitoring
        "pathlib",   # Path handling (built-in)
        "hashlib",   # File hashing (built-in)
        "threading", # Threading (built-in)
        "json",      # JSON handling (built-in)
        "datetime",  # Date/time (built-in)
        "csv",       # CSV processing (built-in)
        "re",        # Regex (built-in)
        "collections" # Counter (built-in)
    ]
    
    # Only install watchdog (others are built-in)
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "watchdog"], check=True)
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_ingestion_directories():
    """Create all necessary directories"""
    print("📁 Creating ingestion directories...")
    
    base_dir = Path("f:/2026 BUSINESS IDEAS/00 CORE/CascadeProjects/windsurf-product/ECOSYSTEM_MONETIZATION_ENGINE")
    ingestion_dir = base_dir / "llm_ingestion"
    
    # Main directories
    directories = [
        "llm_ingestion",
        "llm_ingestion/llm_exports",
        "llm_ingestion/business_concepts", 
        "llm_ingestion/project_docs",
        "llm_ingestion/market_research",
        "llm_ingestion/ai_models",
        "llm_ingestion/code_snippets",
        "llm_ingestion/processed",
        "llm_ingestion/catalog",
        "llm_ingestion/notifications"
    ]
    
    for dir_path in directories:
        full_path = base_dir / dir_path
        full_path.mkdir(parents=True, exist_ok=True)
        print(f"  ✅ Created: {full_path}")
    
    return ingestion_dir

def create_quick_start_guide():
    """Create quick start guide"""
    print("📝 Creating quick start guide...")
    
    guide_content = """# 📚 LLM Ingestion System - Quick Start Guide

## 🚀 Getting Started

### 1. Install Dependencies
```bash
python setup_ingestion.py
```

### 2. Start the System
```bash
python LLM_Ingestion_System.py
```

### 3. Drop Files for Processing
Place your LLM files into any of these folders:

- `llm_exports/` - LLM export files
- `business_concepts/` - Business ideas and concepts
- `project_docs/` - Project documentation
- `market_research/` - Market research data
- `ai_models/` - AI model files
- `code_snippets/` - Code examples

## 🔔 Real-Time Notifications

The system will notify you when:
- ✅ New files are detected
- 📊 Files are processed and categorized
- 💰 Revenue opportunities are identified
- 🎯 Business intelligence is extracted

Check `notifications/latest_notification.json` for the latest update.

## 📊 Monitoring

### System Status
The system provides real-time status including:
- Files processed count
- Categories identified
- Business units discovered
- Revenue opportunities found
- Queue processing status

### Catalog Access
All processed data is stored in:
- `catalog/ingestion_catalog.json` - Main database
- `processed/` - Processed files
- `notifications/` - Activity log

## 🎯 What the System Does

### Automatic Processing
1. **Detects** new files in ingestion areas
2. **Analyzes** content and categorizes it
3. **Extracts** business intelligence
4. **Identifies** revenue opportunities
5. **Catalogs** everything for easy access

### Content Analysis
- **Categorization**: Business, tech, AI, marketing, etc.
- **Business Units**: Farm biofuel, softdev, photography, nonprofit
- **Revenue Potential**: High/medium/low value assessment
- **Intelligence**: Opportunities, insights, action items

### Monetization Integration
Every processed file is evaluated for:
- Revenue stream opportunities
- Cost saving potential
- Strategic insights
- Cross-business synergies

## 🔧 Advanced Features

### File Type Support
- Text files (.txt)
- Markdown (.md)
- JSON (.json)
- CSV (.csv)
- Code files (.py, .js)
- HTML (.html)
- PDF (.pdf) - requires additional setup

### Business Intelligence
- Revenue opportunity detection
- Cost saving identification
- Strategic insight extraction
- Action item generation

### Integration
- Works with ecosystem monetization engine
- Feeds business data integration system
- Supports continuous revenue generation

## 📈 Success Metrics

Track your progress:
- **Files Processed**: Total files ingested
- **Categories Found**: Content types identified
- **Revenue Potential**: Monetization opportunities
- **Business Intelligence**: Insights extracted

## 🛑 Troubleshooting

### Common Issues
1. **Dependencies**: Run `python setup_ingestion.py`
2. **Permissions**: Ensure write access to directories
3. **File Types**: Some formats may need additional libraries

### Getting Help
Check `notifications/latest_notification.json` for error messages.
Review `ingestion_summary.json` for processing statistics.

## 🚀 Next Steps

1. **Start the system** with `python LLM_Ingestion_System.py`
2. **Drop your LLM files** into the ingestion areas
3. **Monitor notifications** for real-time updates
4. **Review catalog** for processed intelligence
5. **Integrate** with monetization engine

---

**🎉 Your LLM Ingestion System is ready to turn 3 years of data into actionable business intelligence!**
"""
    
    base_dir = Path("f:/2026 BUSINESS IDEAS/00 CORE/CascadeProjects/windsurf-product/ECOSYSTEM_MONETIZATION_ENGINE")
    guide_path = base_dir / "INGESTION_QUICK_START.md"
    
    with open(guide_path, 'w') as f:
        f.write(guide_content)
    
    print(f"  ✅ Created: {guide_path}")
    return guide_path

def create_launcher_script():
    """Create easy launcher script"""
    print("🚀 Creating launcher script...")
    
    launcher_content = '''@echo off
title LLM Ingestion System
echo.
echo ========================================
echo     LLM INGESTION SYSTEM
echo     Real-Time File Monitoring
echo ========================================
echo.
echo Starting ingestion system...
echo.
echo 🔍 Monitoring folders for new files...
echo 📊 Processing and cataloging automatically...
echo 🔔 Sending notifications for activities...
echo.
echo 📁 Ingestion Areas:
echo   - llm_exports/
echo   - business_concepts/
echo   - project_docs/
echo   - market_research/
echo   - ai_models/
echo   - code_snippets/
echo.
echo ⏹️  Press Ctrl+C to stop monitoring
echo.
python LLM_Ingestion_System.py
echo.
echo Ingestion system stopped.
pause
'''
    
    base_dir = Path("f:/2026 BUSINESS IDEAS/00 CORE/CascadeProjects/windsurf-product/ECOSYSTEM_MONETIZATION_ENGINE")
    launcher_path = base_dir / "START_INGESTION.bat"
    
    with open(launcher_path, 'w') as f:
        f.write(launcher_content)
    
    print(f"  ✅ Created: {launcher_path}")
    return launcher_path

def main():
    print("🔧 LLM INGESTION SYSTEM SETUP")
    print("=" * 50)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Setup failed - dependency installation error")
        return
    
    # Create directories
    ingestion_dir = create_ingestion_directories()
    
    # Create guide
    guide_path = create_quick_start_guide()
    
    # Create launcher
    launcher_path = create_launcher_script()
    
    print("\n" + "=" * 50)
    print("✅ SETUP COMPLETE!")
    print("=" * 50)
    print("\n📁 Ingestion Directory Created:")
    print(f"  {ingestion_dir}")
    print("\n🚀 Quick Start Options:")
    print("  1. Run: python LLM_Ingestion_System.py")
    print("  2. Double-click: START_INGESTION.bat")
    print("\n📋 Quick Start Guide:")
    print(f"  {guide_path}")
    print("\n🔔 Drop files into any ingestion area to see real-time processing!")
    print("\n🎯 What happens next:")
    print("  1. System detects new files automatically")
    print("  2. Processes and categorizes content")
    print("  3. Extracts business intelligence")
    print("  4. Identifies revenue opportunities")
    print("  5. Sends notifications for all activities")
    print("\n🚀 Your LLM ingestion system is ready!")

if __name__ == "__main__":
    main()
