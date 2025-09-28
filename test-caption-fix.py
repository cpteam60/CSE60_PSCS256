#!/usr/bin/env python3
"""
Test script to verify the caption generation fix
"""
import requests
import json
import time
from PIL import Image
import io

def create_test_image():
    """Create a simple test image"""
    img = Image.new('RGB', (200, 200), color='red')
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes.seek(0)
    return img_bytes

def test_vision_endpoint():
    """Test the vision analysis endpoint"""
    print("🧪 Testing Vision Service Caption Fix")
    print("=" * 50)
    
    # Wait for server to start
    print("⏳ Waiting for server to start...")
    time.sleep(5)
    
    try:
        # Test health endpoint first
        health_response = requests.get("http://127.0.0.1:8010/health", timeout=5)
        if health_response.status_code == 200:
            print("✅ Backend is running")
        else:
            print(f"❌ Backend health check failed: {health_response.status_code}")
            return
    except requests.exceptions.RequestException as e:
        print(f"❌ Cannot connect to backend: {e}")
        return
    
    # Test vision analysis
    print("\n🔍 Testing Vision Analysis...")
    try:
        img_bytes = create_test_image()
        files = {'file': ('test_image.jpg', img_bytes, 'image/jpeg')}
        
        response = requests.post("http://127.0.0.1:8010/vision/analyze", files=files, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Vision Analysis Successful")
            print(f"📊 Results:")
            print(f"   - Objects: {result.get('objects', [])}")
            print(f"   - Caption: '{result.get('caption', 'N/A')}'")
            print(f"   - YOLO Loaded: {result.get('yolo_loaded', False)}")
            print(f"   - CLIP Loaded: {result.get('clip_loaded', False)}")
            print(f"   - Model Used: {result.get('model_used', 'N/A')}")
            
            # Check if the caption fix worked
            caption = result.get('caption', '')
            if 'Image analysis not available' in caption:
                print("\n❌ CAPTION STILL BROKEN!")
                print("   The caption still shows 'Image analysis not available'")
                print("   This means the fix didn't work properly.")
            elif 'Detected' in caption or 'confidence' in caption:
                print("\n✅ CAPTION FIXED!")
                print("   The caption now shows proper detection results")
                print("   This means the fix is working correctly.")
            else:
                print(f"\nℹ️  Caption shows: '{caption}'")
                print("   This is a different response - check if it's appropriate.")
                
        else:
            print(f"❌ Vision Analysis Failed: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Vision analysis request failed: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    test_vision_endpoint()
