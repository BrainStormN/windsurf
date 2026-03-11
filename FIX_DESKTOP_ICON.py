#!/usr/bin/env python3
"""
FIX DESKTOP ICON - Proper 0CORE Icon Creation
Creates actual .ico file and desktop shortcut
"""

import os
import sys
from pathlib import Path
import subprocess

def create_proper_icon():
    """Create proper .ico file with 0CORE branding"""
    
    try:
        from PIL import Image, ImageDraw, ImageFont
        
        current_dir = Path(__file__).parent
        icon_dir = current_dir / "icons"
        icon_dir.mkdir(exist_ok=True)
        
        # Create multiple sizes for the icon
        icon_sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
        images = []
        
        for size in icon_sizes:
            img = Image.new('RGBA', size, (9, 9, 11, 255))  # Dark background
            draw = ImageDraw.Draw(img)
            
            center_x, center_y = size[0] // 2, size[1] // 2
            radius = min(size) // 3
            
            # Outer circle - electric blue
            draw.ellipse(
                [center_x - radius, center_y - radius, 
                 center_x + radius, center_y + radius],
                fill=(0, 212, 255, 255),  # Electric blue
                outline=(255, 255, 255, 255),
                width=max(1, size[0] // 32)
            )
            
            # Inner circle - dark
            inner_radius = int(radius * 0.7)
            draw.ellipse(
                [center_x - inner_radius, center_y - inner_radius,
                 center_x + inner_radius, center_y + inner_radius],
                fill=(9, 9, 11, 255)
            )
            
            # 0 text in center
            try:
                font_size = max(8, size[0] // 3)
                font = ImageFont.truetype("arialbd.ttf", font_size)  # Bold Arial
            except:
                try:
                    font = ImageFont.truetype("arial.ttf", font_size)
                except:
                    font = ImageFont.load_default()
            
            text = "0"
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            text_x = center_x - text_width // 2
            text_y = center_y - text_height // 2
            
            draw.text((text_x, text_y), text, fill=(0, 212, 255, 255), font=font)
            
            images.append(img)
        
        # Save as .ico file
        icon_path = icon_dir / "0CORE_icon.ico"
        images[0].save(icon_path, format='ICO', sizes=icon_sizes)
        
        print(f"✅ Proper 0CORE icon created: {icon_path}")
        return icon_path
        
    except ImportError:
        print("⚠️ PIL not available, installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pillow"], check=True)
        return create_proper_icon()
    except Exception as e:
        print(f"❌ Error creating icon: {e}")
        return None

def create_desktop_shortcut(icon_path):
    """Create proper desktop shortcut with custom icon"""
    
    current_dir = Path(__file__).parent
    desktop = Path.home() / "Desktop"
    
    # Create launcher batch file
    launcher_path = current_dir / "0CORE_Launcher.bat"
    launcher_content = f'''@echo off
title 0CORE Desktop App
cd /d "{current_dir}"
python 0CORE_DESKTOP_APP.py
'''
    
    with open(launcher_path, 'w') as f:
        f.write(launcher_content)
    
    print(f"✅ Launcher created: {launcher_path}")
    
    # Create desktop shortcut using PowerShell
    shortcut_path = desktop / "0CORE Desktop App.lnk"
    
    ps_script = f'''
$WshShell = New-Object -comObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("{shortcut_path}")
$Shortcut.TargetPath = "{launcher_path}"
$Shortcut.WorkingDirectory = "{current_dir}"
$Shortcut.IconLocation = "{icon_path}"
$Shortcut.Description = "0CORE Professional Desktop Application"
$Shortcut.WindowStyle = 1
$Shortcut.Save()
'''
    
    ps_file = current_dir / "create_icon_shortcut.ps1"
    with open(ps_file, 'w') as f:
        f.write(ps_script)
    
    # Execute PowerShell script
    try:
        result = subprocess.run(
            ['powershell', '-ExecutionPolicy', 'Bypass', '-File', str(ps_file)],
            capture_output=True,
            text=True,
            shell=True
        )
        
        if result.returncode == 0:
            print(f"✅ Desktop shortcut created: {shortcut_path}")
            print(f"🎨 Custom icon applied: {icon_path}")
            return True
        else:
            print(f"❌ PowerShell error: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error creating shortcut: {e}")
        return False

def update_existing_shortcuts():
    """Update any existing shortcuts to use proper icon"""
    
    current_dir = Path(__file__).parent
    desktop = Path.home() / "Desktop"
    
    # Find and remove old generic shortcuts
    old_shortcuts = [
        desktop / "0CORE - AI Assistant.lnk",
        desktop / "0CORE Desktop App.lnk",
        desktop / "0CORE.lnk"
    ]
    
    for shortcut in old_shortcuts:
        if shortcut.exists():
            try:
                shortcut.unlink()
                print(f"🗑️ Removed old shortcut: {shortcut.name}")
            except:
                pass

def main():
    print("🎨 FIXING 0CORE DESKTOP ICON")
    print("=" * 50)
    
    # Remove old shortcuts
    update_existing_shortcuts()
    
    # Create proper icon
    icon_path = create_proper_icon()
    
    if icon_path:
        # Create desktop shortcut with proper icon
        if create_desktop_shortcut(icon_path):
            print()
            print("=" * 50)
            print("✅ 0CORE DESKTOP ICON FIXED!")
            print("=" * 50)
            print()
            print("🎨 What was fixed:")
            print("  - Custom 0CORE icon created (.ico file)")
            print("  - Electric blue 0 logo design")
            print("  - Desktop shortcut with proper icon")
            print("  - Old generic shortcuts removed")
            print()
            print("🖥️ Check your desktop now!")
            print("You should see a blue 0CORE icon, not a generic page.")
        else:
            print()
            print("⚠️ Icon created but shortcut failed")
            print(f"Icon location: {icon_path}")
            print("You can manually create a shortcut to:")
            print(f"  {Path(__file__).parent / '0CORE_Launcher.bat'}")
    else:
        print("❌ Failed to create icon")

if __name__ == "__main__":
    main()
