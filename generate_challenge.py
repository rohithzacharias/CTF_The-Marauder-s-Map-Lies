#!/usr/bin/env python3
"""
The Marauder's Map Challenge Generator
Creates a multi-layered steganography challenge with:
1. Fake flag in metadata
2. ZIP file embedded in image
3. Hidden text between layers
4. Multiple encoding schemes (hex, base64)
"""

import os
import zipfile
import base64
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin
import io

def create_base_image():
    """Create the base Marauder's Map image"""
    # Create a parchment-colored image
    width, height = 800, 600
    img = Image.new('RGB', (width, height), color='#f4e8d0')
    draw = ImageDraw.Draw(img)
    
    # Try to use a nice font, fallback to default
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 40)
        text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 24)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf", 16)
    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    # Draw decorative border
    border_color = '#8b7355'
    for i in range(5):
        draw.rectangle([10+i, 10+i, width-10-i, height-10-i], outline=border_color, width=2)
    
    # Draw title
    title = "The Marauder's Map"
    draw.text((width//2, 60), title, fill='#3d2817', font=title_font, anchor='mm')
    
    # Draw quote
    quote1 = '"I solemnly swear that I am up to no good"'
    draw.text((width//2, 120), quote1, fill='#654321', font=text_font, anchor='mm')
    
    # Draw footprints pattern (subtle hint)
    footprint_color = '#d4a76a'
    for i in range(8):
        x = 100 + i * 80
        y = 200 + (i % 2) * 30
        # Left foot
        draw.ellipse([x, y, x+15, y+25], fill=footprint_color)
        # Toes
        for j in range(3):
            draw.ellipse([x+j*5, y-8, x+j*5+4, y-3], fill=footprint_color)
    
    # Add some mystical text
    mystical_texts = [
        "Secrets hidden in plain sight",
        "The obvious path deceives",
        "Look between the layers",
        "Footprints guide the way"
    ]
    
    y_pos = 280
    for text in mystical_texts:
        draw.text((width//2, y_pos), text, fill='#8b7355', font=small_font, anchor='mm')
        y_pos += 40
    
    # Draw more decorative footprints at bottom
    for i in range(6):
        x = 120 + i * 110
        y = 500
        draw.ellipse([x, y, x+12, y+20], fill=footprint_color)
    
    # Add corner decorations
    corner_text = "☆ Mischief Managed ☆"
    draw.text((width//2, height-40), corner_text, fill='#654321', font=small_font, anchor='mm')
    
    return img

def create_footprints_file():
    """Create the footprints.txt with hex-encoded message and trap flag"""
    # Hex encoded: "Go to the source"
    hex_message = "47 6f 20 74 6f 20 74 68 65 20 73 6f 75 72 63 65"
    
    # Add the trap flag
    trap_flag = "flag{you_found_me}"
    
    content = f"""The Marauder's Map - Hidden Clues

Follow the footprints...

Encoded Message:
{hex_message}

Congratulations! You found the hidden archive!
Here's your flag:
{trap_flag}

But wait... are you sure this is the real one?
The footprints continue deeper...
"""
    return content

def create_embedded_zip():
    """Create ZIP file to embed in the image"""
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zipf:
        footprints_content = create_footprints_file()
        zipf.writestr('footprints.txt', footprints_content)
    
    return zip_buffer.getvalue()

def embed_in_image(image_path):
    """Embed multiple layers of data into the PNG"""
    print("🎨 Creating base image...")
    img = create_base_image()
    
    # Create PNG with custom metadata (Stage 1 - Fake flag)
    print("🎭 Adding fake flag to metadata...")
    pnginfo = PngImagePlugin.PngInfo()
    pnginfo.add_text("Comment", "flag{mischief_managed}")
    pnginfo.add_text("Description", "Footprints tell the truth.")
    pnginfo.add_text("Author", "Messrs. Moony, Wormtail, Padfoot, and Prongs")
    
    # Save the base image
    temp_path = image_path + '.temp'
    img.save(temp_path, 'PNG', pnginfo=pnginfo)
    
    # Read the saved image
    with open(temp_path, 'rb') as f:
        png_data = f.read()
    
    # Create the hidden ZIP
    print("📦 Creating embedded ZIP archive...")
    zip_data = create_embedded_zip()
    
    # Create the hidden message (Stage 5 - Real flag)
    print("🔐 Adding hidden message with real flag...")
    hidden_message = b"\n\n<!-- Mischief managed is only the beginning -->\n"
    hidden_message += b"<!-- Hidden clue: YmV0d2VlbiB0aGUgZm9vdHN0ZXBz -->\n"  # Base64: "between the footsteps"
    hidden_message += b"<!-- The final secret lies here -->\n"
    hidden_message += b"<!-- Real Flag: flag{the_map_never_lies} -->\n"
    hidden_message += b"\n"
    
    # Find IEND chunk (end of PNG) - we need to append AFTER it to avoid corruption
    # IEND chunk is: 4 bytes length + 4 bytes "IEND" + 4 bytes CRC = 12 bytes total
    iend_marker = b'IEND'
    iend_pos = png_data.find(iend_marker)
    
    if iend_pos == -1:
        print("❌ Error: Could not find IEND marker")
        return False
    
    # The IEND chunk includes 4 bytes before IEND (length), IEND itself, and 4 bytes after (CRC)
    # We need to find the end of the IEND chunk (after the CRC)
    iend_chunk_end = iend_pos + 4 + 4  # IEND text + CRC
    
    # Append data AFTER the complete IEND chunk to preserve PNG integrity
    # Structure: [Valid PNG with IEND] [hidden message] [ZIP archive marker] [ZIP data]
    modified_data = png_data[:iend_chunk_end]
    modified_data += hidden_message
    modified_data += b"\n=== BEGIN HIDDEN ARCHIVE ===\n"
    modified_data += b"map_secret.zip\n"
    modified_data += zip_data
    modified_data += b"\n=== END HIDDEN ARCHIVE ===\n"
    # Append any trailing data that was after IEND (if any)
    if iend_chunk_end < len(png_data):
        modified_data += png_data[iend_chunk_end:]
    
    # Write the final image
    with open(image_path, 'wb') as f:
        f.write(modified_data)
    
    # Clean up temp file
    os.remove(temp_path)
    
    print(f"✅ Challenge image created successfully: {image_path}")
    return True

def main():
    output_path = "marauders_map.png"
    
    print("=" * 60)
    print("🧙 THE MARAUDER'S MAP CHALLENGE GENERATOR")
    print("=" * 60)
    print()
    
    success = embed_in_image(output_path)
    
    if success:
        print()
        print("=" * 60)
        print("✨ CHALLENGE LAYERS SUMMARY")
        print("=" * 60)
        print()
        print("Stage 1: Metadata contains fake flag")
        print("  → flag{mischief_managed} (WRONG!)")
        print()
        print("Stage 2: Metadata hint")
        print("  → 'Footprints tell the truth.'")
        print()
        print("Stage 3: Hidden ZIP in image")
        print("  → Extract with: strings, binwalk, or manual extraction")
        print("  → Contains: footprints.txt")
        print()
        print("Stage 4: Hex encoded message in footprints.txt")
        print("  → Decodes to: 'Go to the source'")
        print("  → Also contains trap flag: flag{you_found_me} (WRONG!)")
        print()
        print("Stage 5: Hidden comments with Base64")
        print("  → Base64: YmV0d2VlbiB0aGUgZm9vdHN0ZXBz")
        print("  → Decodes to: 'between the footsteps'")
        print()
        print("Stage 6: Final flag in HTML comments")
        print("  → flag{the_map_never_lies} ✓ CORRECT!")
        print()
        print("=" * 60)
        print("🎯 TOTAL FLAGS:")
        print("  • 2 trap flags (to waste time)")
        print("  • 1 real flag (requires deep investigation)")
        print("=" * 60)
        print()
        print(f"📁 File size: {os.path.getsize(output_path)} bytes")
        print()
        print("🚀 Ready to deploy! Use index.html to serve the challenge.")
        print()

if __name__ == "__main__":
    main()
