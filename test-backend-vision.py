#!/usr/bin/env python3
"""
Test the backend vision service directly
"""
import requests
import json
from PIL import Image
import io

def test_backend_vision():
    print("🧪 Testing Backend Vision Service")
    print("=" * 40)
    
    # Create a test image
    img = Image.new('RGB', (200, 200), color='red')
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes.seek(0)
    
    try:
        # Test health endpoint
        health_response = requests.get("http://127.0.0.1:8010/health", timeout=5)
        print(f"✅ Health check: {health_response.status_code}")
        
        # Test vision endpoint
        files = {'file': ('test_image.jpg', img_bytes, 'image/jpeg')}
        response = requests.post("http://127.0.0.1:8010/vision/analyze", files=files, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Vision Analysis Successful")
            print(f"📊 Full Response:")
            print(json.dumps(result, indent=2))
            
            # Check specific fields from the analysis object
            analysis = result.get('analysis', {})
            objects = analysis.get('objects', [])
            caption = analysis.get('caption', '')
            yolo_loaded = analysis.get('yolo_loaded', False)
            clip_loaded = analysis.get('clip_loaded', False)
            model_used = analysis.get('model_used', 'N/A')
            
            print(f"\n🔍 Analysis:")
            print(f"   - Objects detected: {len(objects)}")
            print(f"   - Caption: '{caption}'")
            print(f"   - YOLO loaded: {yolo_loaded}")
            print(f"   - CLIP loaded: {clip_loaded}")
            print(f"   - Model used: {model_used}")
            
            if yolo_loaded:
                print("✅ YOLO is loaded in backend")
            else:
                print("❌ YOLO is NOT loaded in backend")
                
            if 'Image analysis not available' in caption:
                print("❌ Caption still shows fallback message")
            elif 'Detected' in caption or 'confidence' in caption:
                print("✅ Caption shows proper detection results")
            else:
                print(f"ℹ️  Caption: '{caption}'")
                
        else:
            print(f"❌ Vision Analysis Failed: {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    test_backend_vision()
