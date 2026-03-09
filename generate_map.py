#!/usr/bin/env python3
"""
Marauder's Map Image Generator
Creates a multi-layered steganography challenge
"""

from PIL import Image, ImageDraw, ImageFont
import zipfile
import os
import io
import base64

def create_footprints_txt():
    """Create the footprints.txt file with hex-encoded message and fake flag"""
    # Hex encoding of "Go to the source"
    hex_message = "47 6f 20 74 6f 20 74 68 65 20 73 6f 75 72 63 65"
    
    # Add the fake flag
    fake_flag = "flag{you_found_me}"
    
    content = f"""{hex_message}

{fake_flag}
"""
    
    with open('footprints.txt', 'w') as f:
        f.write(content)
    
    print("[+] Created footprints.txt")
    return content

def create_zip_file():
    """Create the map_secret.zip containing footprints.txt"""
    create_footprints_txt()
    
    with zipfile.ZipFile('map_secret.zip', 'w', zipfile.ZIP_DEFLATED) as zipf:
        zipf.write('footprints.txt')
    
    print("[+] Created map_secret.zip")
    
    # Read the zip file as bytes
    with open('map_secret.zip', 'rb') as f:
        zip_data = f.read()
    
    # Clean up temporary files
    os.remove('footprints.txt')
    os.remove('map_secret.zip')
    
    return zip_data

def create_base_image():
    """Create the base Marauder's Map image"""
    width, height = 800, 600
    
    # Create image with parchment-like background
    img = Image.new('RGB', (width, height), color=(242, 237, 220))
    draw = ImageDraw.Draw(img)
    
    # Try to use a nice font, fall back to default if not available
    try:
        font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 36)
        font_medium = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf", 24)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 16)
    except:
        font_large = ImageFont.load_default()
        font_medium = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # Add title
    title = "The Marauder's Map"
    bbox = draw.textbbox((0, 0), title, font=font_large)
    title_width = bbox[2] - bbox[0]
    draw.text((width//2 - title_width//2, 50), title, fill=(80, 60, 40), font=font_large)
    
    # Add decorative elements (footprints)
    # Draw some footprint-like shapes
    footprint_positions = [
        (100, 200), (150, 250), (200, 200), (250, 250),
        (500, 300), (550, 350), (600, 300),
        (300, 450), (350, 400), (400, 450)
    ]
    
    for x, y in footprint_positions:
        # Draw simple footprint shapes
        draw.ellipse([x, y, x+20, y+30], fill=(139, 115, 85), outline=(100, 80, 60))
        draw.ellipse([x+5, y-10, x+15, y-5], fill=(139, 115, 85), outline=(100, 80, 60))
    
    # Add mysterious text
    quote1 = "Messrs. Moony, Wormtail,"
    quote2 = "Padfoot, and Prongs"
    quote3 = "Proudly Present"
    
    draw.text((width//2 - 150, 150), quote1, fill=(100, 80, 60), font=font_medium)
    draw.text((width//2 - 130, 180), quote2, fill=(100, 80, 60), font=font_medium)
    draw.text((width//2 - 100, 210), quote3, fill=(100, 80, 60), font=font_medium)
    
    # Add decorative border
    border_color = (139, 115, 85)
    draw.rectangle([10, 10, width-10, height-10], outline=border_color, width=3)
    draw.rectangle([15, 15, width-15, height-15], outline=border_color, width=1)
    
    # Add small text at bottom
    footer = "I solemnly swear that I am up to no good"
    draw.text((width//2 - 180, height - 40), footer, fill=(120, 100, 80), font=font_small)
    
    print("[+] Created base image")
    return img

def create_marauders_map():
    """Create the complete Marauder's Map with all hidden layers"""
    
    print("\n" + "="*60)
    print("🧙 GENERATING MARAUDER'S MAP WITH HIDDEN LAYERS")
    print("="*60 + "\n")
    
    # Create the base image
    img = create_base_image()
    
    # Save to a BytesIO object first
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='PNG')
    img_data = img_bytes.getvalue()
    
    # Create the hidden ZIP file
    zip_data = create_zip_file()
    
    # Prepare metadata comments (will be added via exiftool later)
    # For now, we'll embed them directly in the PNG
    
    # Create the hidden message (between footsteps)
    hidden_message = b"\n<!-- Mischief managed is only the beginning -->\n"
    base64_hint = "YmV0d2VlbiB0aGUgZm9vdHN0ZXBz"  # "between the footsteps"
    hidden_message += f"\n<!-- {base64_hint} -->\n".encode()
    
    # The real flag (steganography layer)
    real_flag = b"\n\n[HIDDEN_DATA_START]\nflag{the_map_never_lies}\n[HIDDEN_DATA_END]\n\n"
    
    # Combine everything
    # PNG structure: PNG_DATA + HIDDEN_MESSAGE + REAL_FLAG + ZIP_DATA
    final_data = img_data + hidden_message + real_flag + zip_data
    
    # Write the final image
    output_path = 'marauders_map.png'
    with open(output_path, 'wb') as f:
        f.write(final_data)
    
    print(f"[+] Created {output_path} with embedded data")
    print("\n" + "="*60)
    print("EMBEDDED LAYERS:")
    print("="*60)
    print("✓ Layer 1: Fake flag in metadata (needs exiftool)")
    print("✓ Layer 2: ZIP file (map_secret.zip) - use binwalk/strings")
    print("✓ Layer 3: Hex-encoded message in footprints.txt")
    print("✓ Layer 4: Fake flag in footprints.txt") 
    print("✓ Layer 5: HTML comments with Base64 hint")
    print("✓ Layer 6: Real flag in hidden data section")
    print("="*60 + "\n")
    
    return output_path

def add_metadata(image_path):
    """Add metadata to the image using exiftool"""
    try:
        import subprocess
        
        # Check if exiftool is available
        result = subprocess.run(['which', 'exiftool'], capture_output=True)
        if result.returncode != 0:
            print("[!] exiftool not found. Installing...")
            subprocess.run(['sudo', 'apt-get', 'update'], check=False)
            subprocess.run(['sudo', 'apt-get', 'install', '-y', 'libimage-exiftool-perl'], check=False)
        
        # Add fake flag to Comment field
        subprocess.run([
            'exiftool',
            '-Comment=flag{mischief_managed}',
            '-UserComment=Footprints tell the truth.',
            '-overwrite_original',
            image_path
        ], check=True)
        
        print("[+] Added metadata with fake flag and hint")
        
    except Exception as e:
        print(f"[!] Could not add metadata automatically: {e}")
        print("[!] You may need to run manually:")
        print(f"    exiftool -Comment='flag{{mischief_managed}}' -UserComment='Footprints tell the truth.' {image_path}")

if __name__ == "__main__":
    # Create the image
    image_path = create_marauders_map()
    
    # Add metadata
    print("\n[*] Adding metadata...")
    add_metadata(image_path)
    
    print("\n" + "="*60)
    print("✅ GENERATION COMPLETE!")
    print("="*60)
    print(f"\n📁 Output file: {image_path}")
    print("\n🔍 To verify the hidden layers:")
    print("   1. exiftool marauders_map.png  (see fake flag)")
    print("   2. strings marauders_map.png | grep -i 'flag\\|zip'")
    print("   3. binwalk -e marauders_map.png  (extract ZIP)")
    print("   4. Look for hex and base64 encoded strings")
    print("\n🎯 Flags embedded:")
    print("   ❌ flag{mischief_managed} - FAKE")
    print("   ❌ flag{you_found_me} - FAKE")
    print("   ✅ flag{the_map_never_lies} - REAL\n")
