#!/usr/bin/env python3
"""
Verification script for The Marauder's Map challenge
Tests all stages to ensure the challenge is correctly built
"""

import os
import sys
import zipfile
import base64
from PIL import Image

def verify_file_exists(filename):
    """Check if the challenge file exists"""
    if not os.path.exists(filename):
        print(f"❌ ERROR: {filename} not found!")
        return False
    print(f"✅ File exists: {filename}")
    return True

def verify_stage1_metadata(filename):
    """Verify Stage 1: Fake flag in metadata"""
    print("\n" + "="*60)
    print("🔍 STAGE 1: Checking metadata for fake flag")
    print("="*60)
    
    try:
        img = Image.open(filename)
        metadata = img.info
        
        if 'Comment' in metadata:
            comment = metadata['Comment']
            print(f"✅ Found Comment metadata: {comment}")
            if comment == "flag{mischief_managed}":
                print("✅ Stage 1 PASSED: Fake flag found in metadata")
                return True
            else:
                print(f"⚠️  Warning: Unexpected comment: {comment}")
        else:
            print("❌ FAILED: No Comment metadata found")
            return False
            
        if 'Description' in metadata:
            desc = metadata['Description']
            print(f"✅ Found hint: {desc}")
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False
    
    return False

def verify_stage2_hint(filename):
    """Verify Stage 2: Hint in metadata"""
    print("\n" + "="*60)
    print("🔍 STAGE 2: Checking for hint in metadata")
    print("="*60)
    
    try:
        img = Image.open(filename)
        metadata = img.info
        
        if 'Description' in metadata and 'Footprints tell the truth' in metadata['Description']:
            print("✅ Stage 2 PASSED: Hint found in metadata")
            return True
        else:
            print("❌ FAILED: Hint not found")
            return False
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

def verify_stage3_zip(filename):
    """Verify Stage 3: Hidden ZIP archive"""
    print("\n" + "="*60)
    print("🔍 STAGE 3: Checking for embedded ZIP")
    print("="*60)
    
    try:
        with open(filename, 'rb') as f:
            content = f.read()
        
        # Check for ZIP signature
        if b'map_secret.zip' in content:
            print("✅ Found ZIP marker: map_secret.zip")
            
            # Try to extract the ZIP
            start_marker = b'=== BEGIN HIDDEN ARCHIVE ==='
            end_marker = b'=== END HIDDEN ARCHIVE ==='
            
            start = content.find(start_marker)
            end = content.find(end_marker)
            
            if start != -1 and end != -1:
                # Find actual ZIP data (PK header)
                zip_start = content.find(b'PK\x03\x04', start)
                if zip_start != -1:
                    zip_data = content[zip_start:end]
                    
                    # Try to read the ZIP
                    import io
                    zip_buffer = io.BytesIO(zip_data)
                    with zipfile.ZipFile(zip_buffer, 'r') as zf:
                        files = zf.namelist()
                        print(f"✅ ZIP archive contains: {files}")
                        
                        if 'footprints.txt' in files:
                            print("✅ Stage 3 PASSED: footprints.txt found in ZIP")
                            return True
            else:
                print("⚠️  Archive markers found but couldn't extract ZIP")
        else:
            print("❌ FAILED: No ZIP marker found")
            return False
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False
    
    return False

def verify_stage4_hex(filename):
    """Verify Stage 4: Hex encoded message in ZIP"""
    print("\n" + "="*60)
    print("🔍 STAGE 4: Checking hex encoding and trap flag")
    print("="*60)
    
    try:
        with open(filename, 'rb') as f:
            content = f.read()
        
        # Extract ZIP
        start = content.find(b'PK\x03\x04')
        end = content.find(b'=== END HIDDEN ARCHIVE ===')
        
        if start != -1 and end != -1:
            zip_data = content[start:end]
            
            import io
            zip_buffer = io.BytesIO(zip_data)
            with zipfile.ZipFile(zip_buffer, 'r') as zf:
                footprints = zf.read('footprints.txt').decode('utf-8')
                
                # Check for hex message
                if '47 6f 20 74 6f 20 74 68 65 20 73 6f 75 72 63 65' in footprints:
                    print("✅ Found hex encoded message")
                    decoded = bytes.fromhex('476f20746f20746865 20736f75726365'.replace(' ', '')).decode('utf-8')
                    print(f"   Decodes to: '{decoded}'")
                else:
                    print("❌ Hex message not found")
                    return False
                
                # Check for trap flag
                if 'flag{you_found_me}' in footprints:
                    print("✅ Found trap flag: flag{you_found_me}")
                    print("✅ Stage 4 PASSED")
                    return True
                else:
                    print("⚠️  Trap flag not found")
                    return False
                    
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False
    
    return False

def verify_stage5_base64(filename):
    """Verify Stage 5: Base64 encoded hint"""
    print("\n" + "="*60)
    print("🔍 STAGE 5: Checking Base64 encoded hint")
    print("="*60)
    
    try:
        with open(filename, 'rb') as f:
            content = f.read()
        
        if b'YmV0d2VlbiB0aGUgZm9vdHN0ZXBz' in content:
            print("✅ Found Base64 string: YmV0d2VlbiB0aGUgZm9vdHN0ZXBz")
            decoded = base64.b64decode('YmV0d2VlbiB0aGUgZm9vdHN0ZXBz').decode('utf-8')
            print(f"   Decodes to: '{decoded}'")
            print("✅ Stage 5 PASSED")
            return True
        else:
            print("❌ FAILED: Base64 string not found")
            return False
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

def verify_stage6_final_flag(filename):
    """Verify Stage 6: Final real flag"""
    print("\n" + "="*60)
    print("🔍 STAGE 6: Checking for final flag")
    print("="*60)
    
    try:
        with open(filename, 'rb') as f:
            content = f.read()
        
        if b'flag{the_map_never_lies}' in content:
            print("✅ Found real flag: flag{the_map_never_lies}")
            print("✅ Stage 6 PASSED")
            return True
        else:
            print("❌ FAILED: Real flag not found")
            return False
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

def main():
    filename = "marauders_map.png"
    
    print("="*60)
    print("🧙 THE MARAUDER'S MAP - CHALLENGE VERIFICATION")
    print("="*60)
    print()
    
    results = []
    
    # Verify file exists
    if not verify_file_exists(filename):
        print("\n❌ Challenge file not found. Run generate_challenge.py first!")
        sys.exit(1)
    
    # Run all verification stages
    results.append(("Stage 1: Fake Flag (Metadata)", verify_stage1_metadata(filename)))
    results.append(("Stage 2: Hint (Metadata)", verify_stage2_hint(filename)))
    results.append(("Stage 3: Hidden ZIP", verify_stage3_zip(filename)))
    results.append(("Stage 4: Hex Encoding + Trap Flag", verify_stage4_hex(filename)))
    results.append(("Stage 5: Base64 Hint", verify_stage5_base64(filename)))
    results.append(("Stage 6: Final Flag", verify_stage6_final_flag(filename)))
    
    # Summary
    print("\n" + "="*60)
    print("📊 VERIFICATION SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for stage, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {stage}")
    
    print("="*60)
    print(f"\nTotal: {passed}/{total} stages passed")
    
    if passed == total:
        print("\n🎉 All stages verified successfully!")
        print("🚀 Challenge is ready to deploy!")
        return 0
    else:
        print("\n⚠️  Some stages failed verification")
        print("🔧 Please check the generation script")
        return 1

if __name__ == "__main__":
    sys.exit(main())
