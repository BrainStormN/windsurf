#!/usr/bin/env python3
"""
CREATE DESKTOP SHORTCUT - 0CORE Desktop App
Custom icon and proper desktop shortcut
"""

import os
import sys
from pathlib import Path
import subprocess

def create_desktop_shortcut():
    """Create desktop shortcut with custom icon"""
    
    # Get paths
    current_dir = Path(__file__).parent
    desktop = Path.home() / "Desktop"
    
    # Icon directory
    icon_dir = current_dir / "icons"
    icon_dir.mkdir(exist_ok=True)
    
    # Create icon
    create_icon(icon_dir)
    
    # Create batch file launcher
    launcher_path = current_dir / "0CORE_Desktop_Launcher.bat"
    create_launcher(launcher_path, current_dir)
    
    # Create desktop shortcut
    desktop_shortcut = desktop / "0CORE Desktop App.lnk"
    create_shortcut(desktop_shortcut, launcher_path, icon_dir)
    
    print(f"✅ Desktop shortcut created: {desktop_shortcut}")
    print(f"🖥️ Double-click to launch 0CORE Desktop App")

def create_icon(icon_dir):
    """Create custom icon using PIL"""
    try:
        from PIL import Image, ImageDraw, ImageFont
        
        # Create 256x256 icon
        size = 256
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Draw 0CORE logo
        center = size // 2
        radius = int(size * 0.3)
        
        # Outer circle
        draw.ellipse([center-radius, center-radius, center+radius, center+radius], 
                    fill=(0, 212, 255, 255), outline=(0, 0, 0, 255), width=8)
        
        # Inner design
        inner_radius = int(radius * 0.6)
        draw.ellipse([center-inner_radius, center-inner_radius, center+inner_radius, center+inner_radius],
                    fill=(9, 9, 11, 255))
        
        # 0CORE text
        try:
            font_size = 48
            font = ImageFont.truetype("arial.ttf", font_size)
            text = "0CORE"
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            text_x = center - text_width // 2
            text_y = center - text_height // 2
            
            draw.text((text_x, text_y), text, fill=(0, 212, 255, 255), font=font)
        except:
            # Fallback
            draw.text((center-8, center-8), "0", fill=(0, 212, 255, 255))
        
        # Save icon
        icon_path = icon_dir / "app_icon.ico"
        img.save(icon_path, format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
        
        print(f"✅ Icon created: {icon_path}")
        
    except ImportError:
        print("⚠️ PIL not available, creating simple icon")
        # Fallback - create simple text file as icon placeholder
        icon_path = icon_dir / "app_icon.ico"
        with open(icon_path, 'w') as f:
            f.write("0CORE Icon")

def create_launcher(launcher_path, current_dir):
    """Create batch file launcher"""
    
    launcher_content = f'''@echo off
title 0CORE Desktop App
cd /d "{current_dir}"
echo.
echo ==========================================
echo     0CORE - DESKTOP APPLICATION
echo ==========================================
echo.
echo 🖥️ Starting 0CORE Desktop App...
echo.
python 0CORE_DESKTOP_APP.py
echo.
echo ✅ 0CORE Desktop App closed
pause
'''
    
    with open(launcher_path, 'w') as f:
        f.write(launcher_content)
    
    print(f"✅ Launcher created: {launcher_path}")

def create_shortcut(shortcut_path, launcher_path, icon_dir):
    """Create Windows desktop shortcut"""
    
    try:
        import winshell
        from win32com.client import Dispatch
        
        # Create shortcut
        shell = Dispatch('WScript.Shell')
        shortcut = shell.CreateShortCut(str(shortcut_path))
        shortcut.Targetpath = str(launcher_path)
        shortcut.WorkingDirectory = str(launcher_path.parent)
        shortcut.IconLocation = str(icon_dir / "app_icon.ico")
        shortcut.Description = "0CORE Professional Desktop Application"
        shortcut.save()
        
    except ImportError:
        # Fallback method using PowerShell
        ps_script = f'''
$WshShell = New-Object -comObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("{shortcut_path}")
$Shortcut.TargetPath = "{launcher_path}"
$Shortcut.WorkingDirectory = "{launcher_path.parent}"
$Shortcut.IconLocation = "{icon_dir / 'app_icon.ico'}"
$Shortcut.Description = "0CORE Professional Desktop Application"
$Shortcut.Save()
'''
        
        ps_file = launcher_path.parent / "create_shortcut.ps1"
        with open(ps_file, 'w') as f:
            f.write(ps_script)
        
        # Run PowerShell script
        result = subprocess.run(['powershell', '-ExecutionPolicy', 'Bypass', '-File', str(ps_file)], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Shortcut created via PowerShell")
        else:
            print("❌ Failed to create shortcut")
            print(f"Error: {result.stderr}")

def main():
    print("🖥️ CREATING 0CORE DESKTOP SHORTCUT")
    print("=" * 50)
    
    create_desktop_shortcut()
    
    print()
    print("=" * 50)
    print("✅ DESKTOP SHORTCUT READY!")
    print("=" * 50)
    print()
    print("🎯 What was created:")
    print("  - Custom 0CORE icon")
    print("  - Desktop launcher")
    print("  - Desktop shortcut")
    print()
    print("🖥️ How to use:")
    print("  1. Double-click desktop shortcut")
    print("  2. 0CORE Desktop App launches")
    print("  3. No browser required")
    print()
    print("🎨 Features:")
    print("  - Standalone desktop app")
    print("  - Custom program icon")
    print("  - Art agent integration")
    print("  - Media content skills")
    print("  - Real-time metrics")

if __name__ == "__main__":
    main()
