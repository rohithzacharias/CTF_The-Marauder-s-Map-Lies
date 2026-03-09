# 🧙 The Marauder's Map - Solution Guide

## 🎯 Challenge Overview

This is a multi-layered steganography challenge with **2 trap flags** and **1 real flag**.

---

## 📋 Quick Reference

### Flags
- ❌ `flag{mischief_managed}` - TRAP FLAG #1 (in metadata)
- ❌ `flag{you_found_me}` - TRAP FLAG #2 (in footprints.txt)
- ✅ `flag{the_map_never_lies}` - REAL FLAG (hidden in image data)

---

## 🔍 Stage-by-Stage Solution

### Stage 1: Metadata Analysis (5 min)
**What players do:**
```bash
exiftool marauders_map.png
# or
identify -verbose marauders_map.png
```

**What they find:**
- Comment: `flag{mischief_managed}` ❌
- Description: "Footprints tell the truth."

**Result:** Players submit the first flag → WRONG! → Confusion begins 😈

---

### Stage 2: Following the Hint (10 min)
**What players do:**
Look for more clues, use `strings` command:
```bash
strings marauders_map.png | less
```

**What they find:**
- Text: `map_secret.zip`
- Markers: `=== BEGIN HIDDEN ARCHIVE ===`

**Result:** Players realize there's a ZIP file hidden in the image

---

### Stage 3: Extracting the ZIP (10 min)
**Method 1 - Using binwalk:**
```bash
binwalk -e marauders_map.png
```

**Method 2 - Manual extraction:**
```bash
# Find the ZIP data
strings marauders_map.png > output.txt
# Look for PK header (ZIP signature)

# Or use this Python script:
python3 << 'EOF'
with open('marauders_map.png', 'rb') as f:
    data = f.read()
    
# Find ZIP marker
start = data.find(b'PK\x03\x04')
end = data.find(b'=== END HIDDEN ARCHIVE ===')

if start != -1 and end != -1:
    zip_data = data[start:end]
    with open('extracted.zip', 'wb') as out:
        out.write(zip_data)
    print("ZIP extracted!")
EOF

unzip extracted.zip
```

**What they find:**
- File: `footprints.txt`

---

### Stage 4: Decoding Hex (10 min)
**What's in footprints.txt:**
```
The Marauder's Map - Hidden Clues

Follow the footprints...

Encoded Message:
47 6f 20 74 6f 20 74 68 65 20 73 6f 75 72 63 65

Congratulations! You found the hidden archive!
Here's your flag:
flag{you_found_me}

But wait... are you sure this is the real one?
The footprints continue deeper...
```

**Decoding the hex:**
```bash
echo "476f20746f20746865 20736f75726365" | xxd -r -p
# Output: "Go to the source"

# Or in Python:
python3 -c "print(bytes.fromhex('476f20746f20746865 20736f75726365'.replace(' ', '')).decode())"
```

**Result:** 
- Decoded message: "Go to the source"
- Trap flag: `flag{you_found_me}` ❌
- Hint continues: "The footprints continue deeper..."

---

### Stage 5: Finding Base64 (10 min)
**What players do:**
"Go to the source" → Check the image file itself

```bash
strings marauders_map.png | grep -E '[A-Za-z0-9+/]{20,}'
# or
tail -c 2000 marauders_map.png | strings
```

**What they find:**
```
<!-- Mischief managed is only the beginning -->
<!-- Hidden clue: YmV0d2VlbiB0aGUgZm9vdHN0ZXBz -->
```

**Decoding Base64:**
```bash
echo "YmV0d2VlbiB0aGUgZm9vdHN0ZXBz" | base64 -d
# Output: "between the footsteps"

# Or
python3 -c "import base64; print(base64.b64decode('YmV0d2VlbiB0aGUgZm9vdHN0ZXBz').decode())"
```

**Result:** Decoded message: "between the footsteps"

---

### Stage 6: Final Discovery (10 min)
**What players do:**
Search ALL flags in the file:

```bash
strings marauders_map.png | grep -i "flag{"
```

**What they find:**
```
flag{mischief_managed}
flag{you_found_me}
flag{the_map_never_lies}
```

**Testing flags:**
1. Try `flag{mischief_managed}` → Already tried → Wrong
2. Try `flag{you_found_me}` → Already tried → Wrong
3. Try `flag{the_map_never_lies}` → ✅ **CORRECT!**

---

## 🛠️ Tools Summary

### Essential Tools
```bash
# Metadata extraction
exiftool marauders_map.png

# String extraction
strings marauders_map.png
strings marauders_map.png | grep flag

# Binary analysis
hexdump -C marauders_map.png | less
xxd marauders_map.png | less

# Find embedded files
binwalk marauders_map.png
binwalk -e marauders_map.png

# Hex decoding
echo "476f..." | xxd -r -p

# Base64 decoding
echo "YmV0..." | base64 -d
```

### Installation (if needed)
```bash
# Ubuntu/Debian
sudo apt install exiftool binwalk

# Or use Python
pip install pillow
```

---

## 💡 Hints for Stuck Players

### Hint 1 (If stuck after first flag)
> "The Marauder's Map is known for its deception. The first thing you see might not be the truth. Have you checked what else might be hiding in the file?"

### Hint 2 (If can't find ZIP)
> "Use the `strings` command to look for readable text in the image. Look for file extensions or archive markers."

### Hint 3 (If stuck on hex)
> "The numbers and letters in footprints.txt follow a pattern. They're hexadecimal! Try converting them to text."

### Hint 4 (If can't find final flag)
> "You've found two flags already. Both were wrong. Have you looked at ALL the flags in the file? Try: `strings marauders_map.png | grep flag`"

### Hint 5 (Nuclear option)
> "There are exactly 3 flags total in this challenge. Two are traps. The real flag mentions something about truth and the map."

---

## 📊 Expected Solve Path

```
Start
  ↓
Examine metadata → Find flag{mischief_managed} → Submit → WRONG!
  ↓
Read hint: "Footprints tell the truth"
  ↓
Use strings → Find map_secret.zip mention
  ↓
Extract ZIP → Get footprints.txt
  ↓
Decode hex → Get "Go to the source" + flag{you_found_me} → Submit → WRONG!
  ↓
Search deeper in source → Find Base64
  ↓
Decode Base64 → "between the footsteps"
  ↓
Search all flags → Find three flags total
  ↓
Try remaining flag → flag{the_map_never_lies} → SUCCESS! ✅
```

---

## 🎭 Why This Challenge Works

1. **Immediate False Success:** Quick win creates overconfidence
2. **Double Trap:** Second false flag increases frustration
3. **Multi-Encoding:** Hex and Base64 slow down progress
4. **Story Integration:** Harry Potter theme is engaging
5. **Progressive Difficulty:** Each stage requires different skills
6. **Persistence Reward:** Final flag requires thorough investigation

---

## 🏆 Challenge Statistics

| Metric | Value |
|--------|-------|
| Difficulty | Easy → Medium |
| Time to solve | 30-45 minutes |
| Number of flags | 3 (2 trap, 1 real) |
| Encoding methods | Hex, Base64 |
| Skills tested | Metadata analysis, Steganography, Decoding |
| Tools required | strings, hex decoder, base64 decoder |

---

## 📝 For Organizers

### Common Issues

**Players submit first flag immediately:**
- Expected behavior
- System should reject with message: "Nice try, but this is a trap flag!"

**Players can't extract ZIP:**
- Provide hint about binwalk
- Or show manual extraction method

**Players find all flags too quickly:**
- They might use `strings | grep flag` early
- That's OK - they still need to figure out which is correct
- The two wrong flags will cause confusion

### Monitoring Tips

Watch for:
- Multiple submissions of trap flags (player is stuck)
- Long time between finding ZIP and next step (needs hint)
- Quick solve time (<20 min = likely used automated tools)

---

## 🎉 Success Message

When players submit the correct flag:

> 🎊 **Congratulations!** You successfully navigated through all the deceptions and found the true flag! The Marauder's Map never lies... when you look deep enough. **Mischief Managed!** 🧙‍♂️

---

**"I solemnly swear that I am up to no good."** 🗺️
