import requests
import json

def test_vision_analysis():
    print("🧪 Testing Fixed Vision Service")
    print("================================")
    
    # Test with a simple image upload
    try:
        # Create a simple test image
        from PIL import Image
        import io
        
        # Create a simple red square image
        img = Image.new('RGB', (100, 100), color='red')
        img_bytes = io.BytesIO()
        img.save(img_bytes, format='JPEG')
        img_bytes.seek(0)
        
        # Test the vision endpoint
        files = {'file': ('test_image.jpg', img_bytes, 'image/jpeg')}
        response = requests.post("http://127.0.0.1:8010/vision/analyze", files=files)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Vision Analysis Status: {response.status_code}")
            print(f"📊 Analysis Result:")
            print(f"   - Objects: {result.get('objects', [])}")
            print(f"   - Caption: {result.get('caption', 'N/A')}")
            print(f"   - YOLO Loaded: {result.get('yolo_loaded', False)}")
            print(f"   - CLIP Loaded: {result.get('clip_loaded', False)}")
            print(f"   - Model Used: {result.get('model_used', 'N/A')}")
            
            # Check if caption is now properly formatted
            caption = result.get('caption', '')
            if 'Detected' in caption or 'confidence' in caption:
                print("✅ CAPTION FIXED! Now showing proper detection results")
            elif 'Image analysis not available' in caption:
                print("❌ CAPTION STILL BROKEN - Still showing fallback message")
            else:
                print(f"ℹ️  Caption: {caption}")
                
        else:
            print(f"❌ Vision Analysis Failed: {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    test_vision_analysis()
