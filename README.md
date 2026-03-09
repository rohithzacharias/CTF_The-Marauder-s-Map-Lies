# 🧙 The Marauder's Map Lies - CTF Challenge

A multi-layered steganography challenge inspired by Harry Potter's Marauder's Map.

## 📖 Challenge Description

**Difficulty:** Easy → Medium (with hidden twist)  
**Time:** 30-45 minutes  
**Category:** Steganography, Forensics, Cryptography

Players must navigate through multiple layers of deception to find the real flag.

## 🎯 Challenge Structure

### Stage 1: The Obvious Trap (5 minutes)
- **What:** Fake flag in image metadata
- **Flag:** `flag{mischief_managed}` ❌ WRONG
- **Tool:** `exiftool marauders_map.png` or any metadata viewer
- **Purpose:** Waste time and create confusion

### Stage 2: The Real Hint (10 minutes)
- **What:** Hint in metadata
- **Hint:** "Footprints tell the truth."
- **Tool:** `exiftool marauders_map.png`
- **Purpose:** Point players toward deeper investigation

### Stage 3: Hidden Archive (10 minutes)
- **What:** ZIP file embedded in the image
- **Discovery:** `strings marauders_map.png | grep -i zip`
- **Extraction:** Manual or using `binwalk -e marauders_map.png`
- **Contents:** `footprints.txt`

### Stage 4: Hex Encoding + Second Trap (10 minutes)
- **What:** Hex-encoded message + trap flag in footprints.txt
- **Hex Message:** `47 6f 20 74 6f 20 74 68 65 20 73 6f 75 72 63 65`
- **Decoded:** "Go to the source"
- **Trap Flag:** `flag{you_found_me}` ❌ WRONG
- **Tool:** Any hex decoder or `echo "47 6f..." | xxd -r -p`

### Stage 5: Base64 Clue (10 minutes)
- **What:** Base64-encoded hint in hidden comments
- **Location:** Between ZIP data and end of file
- **Base64:** `YmV0d2VlbiB0aGUgZm9vdHN0ZXBz`
- **Decoded:** "between the footsteps"
- **Tool:** `strings marauders_map.png` or `tail marauders_map.png`

### Stage 6: Final Flag (Discovery)
- **What:** The real flag in HTML comments
- **Flag:** `flag{the_map_never_lies}` ✅ CORRECT
- **Location:** Hidden in the embedded data
- **Tool:** `strings marauders_map.png | grep flag`

## 🚀 Setup Instructions

### Prerequisites
- Python 3.6+
- Pillow (PIL) library
- A web browser

### Installation

1. Install required Python packages:
```bash
pip install Pillow
```

2. Generate the challenge image:
```bash
python3 generate_challenge.py
```

3. Verify the challenge was created correctly:
```bash
python3 verify_challenge.py
```

4. Start a local web server:
```bash
python3 -m http.server 8000
```

5. Open your browser to:
```
http://localhost:8000
```

## 🎮 For Players

### Tools You'll Need
- `exiftool` - For metadata examination
- `strings` - For extracting readable text
- `hexdump` or `xxd` - For hex viewing
- `binwalk` - For finding embedded files (optional)
- Hex/Base64 decoders
- Text editor or `grep`

### Getting Started
1. Download `marauders_map.png` from the web interface
2. Start with basic image analysis
3. Don't trust the first flag you find!
4. Follow the clues methodically
5. Look for patterns and encodings

### Hints
- The obvious answer is often wrong
- Check metadata first
- Use `strings` to find hidden text
- Look for encoding patterns (hex, base64)
- Multiple flags exist - only one is correct
- The theme gives clues about where to look

## 🛠️ For CTF Organizers

### Deployment Options

**Option 1: Simple HTTP Server**
```bash
python3 -m http.server 8000
```

**Option 2: Using Node.js**
```bash
npx http-server -p 8000
```

**Option 3: Nginx/Apache**
- Copy files to web root
- Configure virtual host
- Serve static files

### Customization

To change flags or add more layers:
1. Edit `generate_challenge.py`
2. Modify the flag variables
3. Regenerate the image
4. Update `index.html` with new correct flag

### Testing
Always run `verify_challenge.py` after making changes to ensure all layers are intact.

## 📊 Expected Player Experience

1. **0-5 min:** Find fake flag, submit, get rejected
2. **5-15 min:** Discover hint, find ZIP, extract
3. **15-25 min:** Decode hex, find second trap flag
4. **25-35 min:** Find Base64 hint, search deeper
5. **35-45 min:** Discover final flag, submit successfully

## 🏆 Solution Walkthrough

<details>
<summary>Click to reveal full solution</summary>

### Step 1: Metadata Analysis
```bash
exiftool marauders_map.png
# Find: flag{mischief_managed} and hint "Footprints tell the truth."
```

### Step 2: String Search
```bash
strings marauders_map.png
# Find: map_secret.zip
```

### Step 3: Extract ZIP
```bash
# Manual extraction or:
binwalk -e marauders_map.png
# Find footprints.txt
```

### Step 4: Decode Hex
```bash
cat footprints.txt
# Hex: 47 6f 20 74 6f 20 74 68 65 20 73 6f 75 72 63 65
echo "476f20746f20746865 20736f75726365" | xxd -r -p
# Output: "Go to the source"
# Also find: flag{you_found_me} (trap)
```

### Step 5: Find Base64
```bash
strings marauders_map.png | grep -E '[A-Za-z0-9+/]{20,}='
# Find: YmV0d2VlbiB0aGUgZm9vdHN0ZXBz
echo "YmV0d2VlbiB0aGUgZm9vdHN0ZXBz" | base64 -d
# Output: "between the footsteps"
```

### Step 6: Final Search
```bash
strings marauders_map.png | grep -i flag
# Find all flags including: flag{the_map_never_lies}
```

</details>

## 🎨 Psychological Tricks Used

1. **Immediate Gratification Trap:** First flag is easy to find
2. **Multiple Encodings:** Hex and Base64 slow progress
3. **Trap Flags:** Two fake flags waste time
4. **Story Integration:** Theme gives subtle hints
5. **Layered Discovery:** Each clue leads to the next
6. **Hidden in Plain Sight:** Final flag is accessible but requires persistence

## 📝 Files Included

- `index.html` - Web interface for the challenge
- `generate_challenge.py` - Script to create the challenge image
- `verify_challenge.py` - Script to verify all layers are correct
- `marauders_map.png` - The challenge image (generated)
- `README.md` - This file

## 🐛 Troubleshooting

**Image not generating?**
- Check Python version (3.6+)
- Install Pillow: `pip install Pillow`
- Check file permissions

**Web page not loading?**
- Verify web server is running
- Check port 8000 is not in use
- Try a different port: `python3 -m http.server 8080`

**Verification failing?**
- Regenerate the image
- Check file integrity
- Ensure no manual edits to PNG

## 📜 License

This challenge is created for educational purposes for CTF competitions.

## 🙏 Credits

Inspired by:
- Harry Potter's Marauder's Map
- Classic steganography CTF challenges
- The art of digital deception

---

**"Mischief Managed!"** 🧙‍♂️
