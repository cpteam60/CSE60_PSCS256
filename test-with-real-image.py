#!/usr/bin/env python3
"""
Test with a more realistic image that should trigger object detection
"""
import requests
import json
from PIL import Image, ImageDraw
import io

def create_test_image_with_objects():
    """Create a test image with recognizable objects"""
    # Create a larger image
    img = Image.new('RGB', (400, 300), color='lightblue')
    draw = ImageDraw.Draw(img)
    
    # Draw a simple car-like rectangle
    draw.rectangle([50, 150, 200, 250], fill='red', outline='black', width=2)
    # Draw wheels
    draw.ellipse([60, 200, 80, 220], fill='black')
    draw.ellipse([170, 200, 190, 220], fill='black')
    
    # Draw a simple person-like figure
    draw.ellipse([250, 100, 270, 120], fill='pink')  # head
    draw.rectangle([255, 120, 265, 200], fill='blue')  # body
    draw.rectangle([250, 200, 260, 250], fill='brown')  # legs
    
    return img

def test_with_realistic_image():
    print("🧪 Testing with Realistic Image")
    print("=" * 40)
    
    try:
        # Create test image
        img = create_test_image_with_objects()
        img_bytes = io.BytesIO()
        img.save(img_bytes, format='JPEG')
        img_bytes.seek(0)
        
        # Test vision endpoint
        files = {'file': ('realistic_test.jpg', img_bytes, 'image/jpeg')}
        response = requests.post("http://127.0.0.1:8010/vision/analyze", files=files, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            analysis = result.get('analysis', {})
            
            print(f"✅ Vision Analysis Successful")
            print(f"📊 Results:")
            print(f"   - Objects detected: {len(analysis.get('objects', []))}")
            print(f"   - Caption: '{analysis.get('caption', 'N/A')}'")
            print(f"   - YOLO loaded: {analysis.get('yolo_loaded', False)}")
            print(f"   - Model used: {analysis.get('model_used', 'N/A')}")
            
            objects = analysis.get('objects', [])
            if objects:
                print(f"\n🎯 Detected Objects:")
                for i, obj in enumerate(objects, 1):
                    print(f"   {i}. {obj.get('class', 'unknown')} (confidence: {obj.get('confidence', 0):.2%})")
            
            caption = analysis.get('caption', '')
            if 'Image analysis not available' in caption:
                print("\n❌ CAPTION STILL BROKEN - Still showing fallback message")
            elif 'Detected' in caption or 'confidence' in caption:
                print("\n✅ CAPTION FIXED - Now showing proper detection results!")
            elif 'No objects detected' in caption:
                print("\nℹ️  No objects detected in this test image (this is normal)")
            else:
                print(f"\nℹ️  Caption: '{caption}'")
                
        else:
            print(f"❌ Vision Analysis Failed: {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    test_with_realistic_image()
