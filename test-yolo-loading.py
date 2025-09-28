#!/usr/bin/env python3
"""
Test YOLO model loading directly
"""
import os
import sys

# Add the api directory to the path
sys.path.append('api')

def test_yolo_loading():
    print("🧪 Testing YOLO Model Loading")
    print("=" * 40)
    
    # Set environment variables
    os.environ["ENABLE_YOLO"] = "1"
    os.environ["ENABLE_CLIP"] = "0"
    
    try:
        from api.services.vision_service import VisionService
        print("✅ VisionService imported successfully")
        
        # Create vision service instance
        vision_service = VisionService()
        print(f"✅ VisionService created")
        print(f"   - YOLO enabled: {vision_service.enable_yolo}")
        print(f"   - CLIP enabled: {vision_service.enable_clip}")
        print(f"   - YOLO loaded: {vision_service._yolo is not None}")
        print(f"   - CLIP loaded: {vision_service._clip is not None}")
        
        if vision_service._yolo is not None:
            print("✅ YOLO model loaded successfully!")
        else:
            print("❌ YOLO model failed to load")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_yolo_loading()
