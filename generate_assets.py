# ============================================================================
# CREATE JARVIS LOGO & SOUND WAVE ASSETS
# ============================================================================
# Generate PNG images for Jarvis avatar and sound wave animation frames

from PIL import Image, ImageDraw
import math
import os

def create_jarvis_logo():
    """Create Jarvis robot avatar/logo PNG with premium design."""
    
    # Create image with gradient-like dark background
    width, height = 250, 300
    img = Image.new('RGB', (width, height), color='#0f1419')
    draw = ImageDraw.Draw(img, 'RGBA')
    
    # Draw background circle glow
    for i in range(20, 0, -2):
        glow_opacity = int(30 * (1 - i/20))
        draw.ellipse([40-i, 30-i, 210+i, 200+i], 
                     outline=(0, 255, 0, glow_opacity), width=1)
    
    # Draw main head circle with gradient effect
    head_color = '#00ff00'
    head_outline = '#00ccff'
    
    # Head outer glow
    draw.ellipse([35, 25, 215, 205], fill=(20, 60, 40), outline='#003300', width=2)
    
    # Head main
    draw.ellipse([45, 35, 205, 195], fill=head_color, outline=head_outline, width=3)
    
    # Face plate (darker inner screen)
    face_color = '#001a33'
    draw.ellipse([55, 50, 195, 180], fill=face_color, outline=head_outline, width=2)
    
    # Draw high-tech eyes with multiple layers
    # Left eye glow
    for i in range(3, 0, -1):
        draw.ellipse([75-i, 65-i, 105+i, 95+i], 
                     outline=(0, 255, 255, 100-i*30), width=1)
    
    # Left eye outer
    draw.ellipse([75, 65, 105, 95], fill=(0, 100, 150), outline=(0, 255, 255), width=2)
    # Left eye middle
    draw.ellipse([80, 70, 100, 90], fill=(0, 200, 255), outline=(0, 255, 200), width=1)
    # Left eye inner glow
    draw.ellipse([85, 75, 95, 85], fill=(0, 255, 200))
    # Left eye shine
    draw.ellipse([87, 77, 93, 83], fill=(100, 255, 255))
    
    # Right eye glow
    for i in range(3, 0, -1):
        draw.ellipse([145-i, 65-i, 175+i, 95+i], 
                     outline=(0, 255, 255, 100-i*30), width=1)
    
    # Right eye outer
    draw.ellipse([145, 65, 175, 95], fill=(0, 100, 150), outline=(0, 255, 255), width=2)
    # Right eye middle
    draw.ellipse([150, 70, 170, 90], fill=(0, 200, 255), outline=(0, 255, 200), width=1)
    # Right eye inner glow
    draw.ellipse([155, 75, 165, 85], fill=(0, 255, 200))
    # Right eye shine
    draw.ellipse([157, 77, 163, 83], fill=(100, 255, 255))
    
    # Draw mouth (digital smile)
    mouth_color = '#00ff00'
    draw.arc([70, 100, 130, 140], 0, 180, fill=mouth_color, width=3)
    draw.line([70, 120, 130, 120], fill=mouth_color, width=2)
    
    # Draw antenna
    antenna_color = '#ffff00'
    # Antenna base glow
    draw.ellipse([118, 28, 132, 42], fill=(255, 200, 0), outline=antenna_color, width=2)
    # Antenna line
    draw.line([125, 30, 125, 10], fill=antenna_color, width=5)
    # Antenna top light
    draw.ellipse([120, 5, 130, 15], fill=antenna_color, outline='#ffffff', width=2)
    draw.ellipse([122, 7, 128, 13], fill='#ffff99')
    
    # Draw neck
    neck_color = '#2d2d3d'
    draw.rectangle([100, 190, 150, 210], fill=neck_color, outline=head_outline, width=2)
    
    # Draw chest/body
    body_color = '#0d0d1d'
    draw.rectangle([30, 210, 220, 290], fill=body_color, outline=head_outline, width=3)
    
    # Draw shoulders curve
    draw.ellipse([15, 200, 55, 240], fill=body_color, outline=head_outline, width=2)
    draw.ellipse([195, 200, 235, 240], fill=body_color, outline=head_outline, width=2)
    
    # Draw arms
    arm_color = '#00ff00'
    # Left arm
    draw.rectangle([5, 215, 30, 235], fill=arm_color, outline=head_outline, width=2)
    draw.ellipse([0, 215, 20, 235], fill=arm_color, outline=head_outline, width=2)
    
    # Right arm
    draw.rectangle([220, 215, 245, 235], fill=arm_color, outline=head_outline, width=2)
    draw.ellipse([230, 215, 250, 235], fill=arm_color, outline=head_outline, width=2)
    
    # Draw chest buttons/panel
    button_yellow = '#ffff00'
    button_cyan = '#00ccff'
    
    # Center buttons
    draw.ellipse([105, 235, 120, 250], fill=button_yellow, outline=button_cyan, width=2)
    draw.ellipse([130, 235, 145, 250], fill=button_yellow, outline=button_cyan, width=2)
    
    # Center display/screen
    draw.rectangle([70, 255, 180, 280], fill='#001a33', outline=head_outline, width=2)
    
    # Screen lines (digital effect)
    for y in range(260, 280, 5):
        draw.line([75, y, 175, y], fill=(0, 255, 0, 100), width=1)
    
    # Draw legs
    draw.rectangle([90, 280, 110, 300], fill=head_outline, outline=button_yellow, width=2)
    draw.rectangle([140, 280, 160, 300], fill=head_outline, outline=button_yellow, width=2)
    
    # Add final glow effect around entire robot
    for i in range(5, 0, -1):
        glow_opacity = int(50 * (1 - i/5))
        draw.rectangle([5-i, 5-i, 245+i, 295+i], 
                       outline=(0, 255, 0, glow_opacity), width=1)
    
    # Save image
    img.save('jar.png')
    print("✅ Created jar.png - Jarvis Avatar (Premium Design)")


def create_sound_wave_frames():
    """Create realistic sound wave animation frames like ocean waves."""
    
    width, height = 120, 80
    
    for i in range(8):
        img = Image.new('RGBA', (width, height), color=(30, 30, 46, 255))
        draw = ImageDraw.Draw(img)
        
        # Draw smooth wave using sine curves
        wave_color = (0, 255, 0)  # Green
        points = []
        
        # Create main wave - large smooth curve
        for x in range(width):
            offset = i * 15  # Animation offset
            y = height // 2 + int(15 * math.sin((x + offset) * 0.1))
            points.append((x, y))
        
        # Draw main wave line
        if len(points) > 1:
            draw.line(points, fill=wave_color, width=3)
        
        # Draw secondary wave (offset)
        points2 = []
        for x in range(width):
            offset = i * 15 + 20
            y = height // 2 + int(10 * math.sin((x + offset) * 0.1)) - 10
            points2.append((x, y))
        
        if len(points2) > 1:
            draw.line(points2, fill=(0, 200, 0), width=2)
        
        # Draw third wave (offset more)
        points3 = []
        for x in range(width):
            offset = i * 15 + 40
            y = height // 2 + int(8 * math.sin((x + offset) * 0.1)) + 10
            points3.append((x, y))
        
        if len(points3) > 1:
            draw.line(points3, fill=(0, 150, 0), width=2)
        
        img.save(f'sound_wave_frame_{i}.png')
    
    print(f"✅ Created 8 smooth wave animation frames")


def create_loading_spinner():
    """Create loading spinner animation frame."""
    
    width, height = 80, 80
    img = Image.new('RGBA', (width, height), color=(0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw spinner circle
    spinner_color = (0, 255, 0, 200)
    center_x, center_y = width // 2, height // 2
    radius = 30
    
    # Draw spinning bars
    for i in range(8):
        angle = (i * 45)
        x1 = center_x + radius * 0.7 * (angle / 360)
        y1 = center_y + radius * 0.7 * (angle / 360)
        x2 = center_x + radius * (angle / 360)
        y2 = center_y + radius * (angle / 360)
        
        opacity = int(255 * (i / 8))
        draw.line([(x1, y1), (x2, y2)], fill=(0, 255, 0, opacity), width=3)
    
    img.save('loading_spinner.png')
    print("✅ Created loading_spinner.png")


if __name__ == "__main__":
    print("🎨 Generating Jarvis Assets...\n")
    
    try:
        create_jarvis_logo()
        create_sound_wave_frames()
        create_loading_spinner()
        print("\n✅ All assets created successfully!")
    except Exception as e:
        print(f"❌ Error creating assets: {e}")
        print("Make sure you have PIL/Pillow installed: pip install pillow")
