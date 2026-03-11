#!/usr/bin/env python3
"""
0CORE LOGO DESIGN - Professional Designer Assets
Clean, modern, professional logo system
"""

from PIL import Image, ImageDraw, ImageFont
import os
from pathlib import Path

class ZeroCoreLogoDesigner:
    def __init__(self):
        self.workspace = Path(__file__).parent
        self.assets_dir = self.workspace / "0CORE_Brand_Assets"
        self.assets_dir.mkdir(exist_ok=True)
        
        # Professional color palette
        self.colors = {
            'primary': '#1a1a1a',      # Deep charcoal
            'accent': '#00d4ff',       # Electric blue
            'secondary': '#ff6b35',     # Orange accent
            'white': '#ffffff',        # Clean white
            'gray': '#808080'          # Neutral gray
        }
        
        # Typography
        self.font_styles = {
            'modern': 'sans-serif',
            'tech': 'monospace',
            'clean': 'sans-serif'
        }
    
    def create_logo_variants(self):
        """Create professional logo variants"""
        
        # Logo 1: Minimalist 0
        self.create_minimalist_zero()
        
        # Logo 2: Tech 0CORE
        self.create_tech_zero_core()
        
        # Logo 3: Modern Abstract
        self.create_modern_abstract()
        
        # Logo 4: Clean Typography
        self.create_clean_typography()
        
        # Logo 5: Icon System
        self.create_icon_system()
        
        print("✅ All logo variants created")
    
    def create_minimalist_zero(self):
        """Clean, minimalist zero-based logo"""
        sizes = [16, 32, 64, 128, 256, 512]
        
        for size in sizes:
            img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)
            
            # Calculate proportions
            thickness = max(2, size // 16)
            margin = size // 8
            
            # Draw perfect zero
            draw.ellipse([margin, margin, size-margin, size-margin], 
                         outline=self.hex_to_rgb(self.colors['primary']), 
                         width=thickness)
            
            # Add accent dot
            dot_size = max(2, size // 32)
            dot_pos = size // 2 - thickness
            draw.ellipse([dot_pos, dot_pos, dot_pos+dot_size*2, dot_pos+dot_size*2],
                         fill=self.hex_to_rgb(self.colors['accent']))
            
            img.save(self.assets_dir / f'0core_minimal_{size}x{size}.png')
    
    def create_tech_zero_core(self):
        """Tech-focused 0CORE logo"""
        sizes = [32, 64, 128, 256, 512]
        
        for size in sizes:
            img = Image.new('RGBA', (size, size//2), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)
            
            # 0 part
            zero_size = size // 3
            zero_x = size // 6
            zero_y = size // 6
            thickness = max(2, size // 32)
            
            draw.ellipse([zero_x, zero_y, zero_x+zero_size, zero_y+zero_size],
                         outline=self.hex_to_rgb(self.colors['primary']),
                         width=thickness)
            
            # CORE text
            if size >= 64:
                text_size = max(8, size // 8)
                text_x = zero_x + zero_size + size // 12
                text_y = size // 4 - text_size // 2
                
                # Draw CORE text
                try:
                    font = ImageFont.truetype("arial.ttf", text_size)
                except:
                    font = ImageFont.load_default()
                
                text = "CORE"
                draw.text((text_x, text_y), text, 
                         fill=self.hex_to_rgb(self.colors['primary']),
                         font=font)
            
            img.save(self.assets_dir / f'0core_tech_{size}x{size//2}.png')
    
    def create_modern_abstract(self):
        """Modern abstract geometric logo"""
        sizes = [64, 128, 256, 512]
        
        for size in sizes:
            img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)
            
            # Geometric 0 shape
            center = size // 2
            radius = size // 3
            
            # Outer circle segments
            segments = 8
            for i in range(segments):
                angle1 = (i * 360 / segments) * 3.14159 / 180
                angle2 = ((i + 1) * 360 / segments) * 3.14159 / 180
                
                x1 = center + radius * 0.8 * (1 if i % 2 == 0 else 0.6) * (1 if i < segments//2 else -1) * (1 if i % 4 < 2 else -1)
                y1 = center + radius * 0.8 * (1 if i % 2 == 0 else 0.6) * (1 if i % 4 < 2 else -1) * (-1 if i < segments//2 else 1)
                x2 = center + radius * 0.8 * (1 if i % 2 == 1 else 0.6) * (1 if i < segments//2 else -1) * (1 if i % 4 < 2 else -1)
                y2 = center + radius * 0.8 * (1 if i % 2 == 1 else 0.6) * (1 if i < segments//2 else -1) * (-1 if i < segments//2 else 1)
                
                color = self.colors['primary'] if i % 2 == 0 else self.colors['accent']
                draw.line([(x1, y1), (x2, y2)], 
                         fill=self.hex_to_rgb(color),
                         width=max(2, size // 64))
            
            # Center dot
            dot_size = max(4, size // 32)
            draw.ellipse([center-dot_size, center-dot_size, center+dot_size, center+dot_size],
                         fill=self.hex_to_rgb(self.colors['secondary']))
            
            img.save(self.assets_dir / f'0core_abstract_{size}x{size}.png')
    
    def create_clean_typography(self):
        """Clean typography-focused logo"""
        sizes = [128, 256, 512]
        
        for size in sizes:
            img = Image.new('RGBA', (size*2, size//2), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)
            
            try:
                font_large = ImageFont.truetype("arial.ttf", size//4)
                font_small = ImageFont.truetype("arial.ttf", size//8)
            except:
                font_large = ImageFont.load_default()
                font_small = ImageFont.load_default()
            
            # 0 with CORE inside
            zero_x = size // 8
            zero_y = size // 8
            zero_size = size // 3
            
            # Draw 0
            draw.ellipse([zero_x, zero_y, zero_x+zero_size, zero_y+zero_size],
                         outline=self.hex_to_rgb(self.colors['primary']),
                         width=max(2, size//64))
            
            # CORE text inside
            text_x = zero_x + zero_size//4
            text_y = zero_y + zero_size//2 - size//16
            
            draw.text((text_x, text_y), "CORE",
                     fill=self.hex_to_rgb(self.colors['accent']),
                     font=font_small)
            
            # 0CORE text
            text_x = zero_x + zero_size + size//8
            text_y = size//4 - size//16
            
            draw.text((text_x, text_y), "0CORE",
                     fill=self.hex_to_rgb(self.colors['primary']),
                     font=font_large)
            
            # Tagline
            tagline = "Intelligence System"
            tag_x = text_x
            tag_y = text_y + size//8
            
            draw.text((tag_x, tag_y), tagline,
                     fill=self.hex_to_rgb(self.colors['gray']),
                     font=font_small)
            
            img.save(self.assets_dir / f'0core_typo_{size*2}x{size//2}.png')
    
    def create_icon_system(self):
        """Create complete icon system for applications"""
        
        # App icons (square)
        app_sizes = [16, 32, 64, 128, 256]
        for size in app_sizes:
            self.create_app_icon(size)
        
        # Favicon
        self.create_favicon()
        
        # Splash screen
        self.create_splash_screen()
        
        print("✅ Icon system created")
    
    def create_app_icon(self, size):
        """Create square app icon"""
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Background gradient effect
        for i in range(size):
            color_intensity = int(255 * (1 - i / size))
            color = (26, 26, 26, color_intensity)
            draw.line([(0, i), (size, i)], fill=color)
        
        # Central 0
        margin = size // 6
        thickness = max(2, size // 16)
        
        draw.ellipse([margin, margin, size-margin, size-margin],
                     outline=self.hex_to_rgb(self.colors['accent']),
                     width=thickness)
        
        # Inner detail
        if size >= 32:
            inner_margin = margin + thickness * 2
            draw.ellipse([inner_margin, inner_margin, size-inner_margin, size-inner_margin],
                         outline=self.hex_to_rgb(self.colors['secondary']),
                         width=max(1, thickness//2))
        
        img.save(self.assets_dir / f'app_icon_{size}x{size}.png')
    
    def create_favicon(self):
        """Create favicon.ico"""
        # Create 16x16 and 32x32 versions
        icons = []
        for size in [16, 32]:
            img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)
            
            # Simple 0 for favicon
            margin = size // 8
            draw.ellipse([margin, margin, size-margin, size-margin],
                         outline=self.hex_to_rgb(self.colors['accent']),
                         width=1)
            
            icons.append(img)
        
        # Save as ICO (simplified - in real production would use proper ICO library)
        icons[0].save(self.assets_dir / 'favicon.ico')
    
    def create_splash_screen(self):
        """Create splash screen"""
        width, height = 800, 600
        img = Image.new('RGBA', (width, height), (26, 26, 26, 255))
        draw = ImageDraw.Draw(img)
        
        # Large centered 0
        center_x, center_y = width // 2, height // 2
        radius = 80
        
        draw.ellipse([center_x-radius, center_y-radius, center_x+radius, center_y+radius],
                     outline=self.hex_to_rgb(self.colors['accent']),
                     width=4)
        
        # 0CORE text
        try:
            font_large = ImageFont.truetype("arial.ttf", 48)
            font_small = ImageFont.truetype("arial.ttf", 24)
        except:
            font_large = ImageFont.load_default()
            font_small = ImageFont.load_default()
        
        text_width = 200
        text_x = center_x - text_width // 2
        text_y = center_y + radius + 40
        
        draw.text((text_x, text_y), "0CORE",
                 fill=self.hex_to_rgb(self.colors['white']),
                 font=font_large)
        
        # Tagline
        tagline = "Intelligence System"
        tag_width = 200
        tag_x = center_x - tag_width // 2
        tag_y = text_y + 60
        
        draw.text((tag_x, tag_y), tagline,
                 fill=self.hex_to_rgb(self.colors['gray']),
                 font=font_small)
        
        img.save(self.assets_dir / 'splash_screen.png')
    
    def create_brand_guidelines(self):
        """Create brand usage guidelines"""
        guidelines = '''# 0CORE Brand Guidelines

## Logo System

### Primary Logo
- Use 0core_tech_256x128.png for main applications
- Minimalist variants for mobile/icon use
- Maintain clear space equal to logo height

### Color Palette
- Primary: #1a1a1a (Deep charcoal)
- Accent: #00d4ff (Electric blue)  
- Secondary: #ff6b35 (Orange accent)
- White: #ffffff (Clean white)
- Gray: #808080 (Neutral gray)

### Typography
- Primary: Clean sans-serif
- Secondary: Monospace for tech contexts
- Maintain readability at all sizes

### Usage Rules
- Minimum size: 16x16px for icons
- Maintain contrast on all backgrounds
- Don't stretch or distort proportions
- Use provided variants for different contexts

### Icon System
- App icons: 16x16 to 256x256px
- Favicon: 16x16px, 32x32px
- Splash: 800x600px
- Maintain consistency across all touchpoints

### Clean Design Philosophy
- Minimal, functional, professional
- No unnecessary elements
- Clear visual hierarchy
- Consistent spacing and proportions
'''
        
        with open(self.assets_dir / 'BRAND_GUIDELINES.md', 'w') as f:
            f.write(guidelines)
        
        print("✅ Brand guidelines created")
    
    def hex_to_rgb(self, hex_color):
        """Convert hex to RGB tuple"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    def package_software(self):
        """Create proper software package"""
        
        package_dir = self.workspace / "0CORE_Package"
        package_dir.mkdir(exist_ok=True)
        
        # Create package structure
        (package_dir / "bin").mkdir(exist_ok=True)
        (package_dir / "assets").mkdir(exist_ok=True)
        (package_dir / "docs").mkdir(exist_ok=True)
        
        # Copy executable files
        import shutil
        
        # Main executables
        shutil.copy2(self.workspace / "0CORE_Assistant.bat", 
                     package_dir / "bin" / "0CORE_Assistant.bat")
        shutil.copy2(self.workspace / "0CORE_Launcher.py",
                     package_dir / "bin" / "0CORE_Launcher.py")
        
        # Copy assets
        for asset_file in self.assets_dir.glob("*.png"):
            shutil.copy2(asset_file, package_dir / "assets" / asset_file.name)
        
        # Create installer
        installer_content = '''@echo off
title 0CORE Installation
echo.
echo ==========================================
echo     0CORE - Installation
echo ==========================================
echo.
echo Installing 0CORE Intelligence System...
echo.

REM Create desktop shortcut
echo Creating desktop shortcut...
powershell "$s = (New-Object -ComObject WScript.Shell).CreateShortcut('%USERPROFILE%\\Desktop\\0CORE.lnk'); $s.TargetPath = '%~dp0\\bin\\0CORE_Assistant.bat'; $s.Save()"

echo.
echo ✅ Installation complete!
echo.
echo Find "0CORE" on your desktop to launch.
echo.
pause
'''
        
        with open(package_dir / "install.bat", 'w') as f:
            f.write(installer_content)
        
        # Create README
        readme_content = '''# 0CORE Intelligence System

## Installation
1. Run install.bat
2. Find "0CORE" on your desktop
3. Double-click to launch

## What's Included
- AI Assistant Interface
- Life Organization System  
- Business Ideas Processor
- Working UI with real-time monitoring

## System Requirements
- Windows 10 or later
- Python 3.8 or later
- Modern web browser

## Support
Check the docs folder for detailed guides.
'''
        
        with open(package_dir / "README.md", 'w') as f:
            f.write(readme_content)
        
        print(f"✅ Software package created: {package_dir}")
        return package_dir

def main():
    print("🎨 0CORE PROFESSIONAL LOGO DESIGN")
    print("=" * 50)
    print("Clean, modern, professional assets")
    print()
    
    designer = ZeroCoreLogoDesigner()
    
    print("🎯 Creating logo variants...")
    designer.create_logo_variants()
    
    print("📱 Creating icon system...")
    designer.create_icon_system()
    
    print("📋 Creating brand guidelines...")
    designer.create_brand_guidelines()
    
    print("📦 Creating software package...")
    package_dir = designer.package_software()
    
    print("\n" + "=" * 50)
    print("✅ PROFESSIONAL BRAND ASSETS CREATED")
    print("=" * 50)
    print()
    print("📁 Asset Location:")
    print(f"  {designer.assets_dir}")
    print()
    print("📦 Software Package:")
    print(f"  {package_dir}")
    print()
    print("🎨 Logo Variants Created:")
    print("  - Minimalist zero-based logos")
    print("  - Tech-focused 0CORE logos") 
    print("  - Modern abstract designs")
    print("  - Clean typography versions")
    print("  - Complete icon system")
    print()
    print("📱 Icon System:")
    print("  - App icons (16x16 to 256x256)")
    print("  - Favicon.ico")
    print("  - Splash screen")
    print("  - Brand guidelines")
    print()
    print("🚀 Ready for professional packaging!")

if __name__ == "__main__":
    main()
