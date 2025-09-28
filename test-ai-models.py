#!/usr/bin/env python3
"""
Test script to verify AI models are working correctly
"""

import os
import sys
import io
from PIL import Image
import numpy as np

# Set environment variables
os.environ['ENABLE_YOLO'] = '1'
os.environ['ENABLE_CLIP'] = '1'

def test_yolo_loading():
    """Test if YOLOv8 can be loaded"""
    try:
        from ultralytics import YOLO
        print("✅ YOLOv8 import successful")
        
        # Try to load the model
        model = YOLO("yolov8n.pt")
        print("✅ YOLOv8 model loaded successfully")
        return True
    except Exception as e:
        print(f"❌ YOLOv8 failed: {e}")
        return False

def test_clip_loading():
    """Test if CLIP can be loaded"""
    try:
        from transformers import CLIPModel, CLIPProcessor
        print("✅ CLIP import successful")
        
        # Try to load the model
        model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
        processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
        print("✅ CLIP model loaded successfully")
        return True
    except Exception as e:
        print(f"❌ CLIP failed: {e}")
        return False

def test_vision_service():
    """Test the vision service with a dummy image"""
    try:
        # Add the api directory to the path
        sys.path.append('api')
        from services.vision_service import VisionService
        
        print("✅ Vision service import successful")
        
        # Create a dummy image
        dummy_image = Image.new('RGB', (100, 100), color='red')
        img_bytes = io.BytesIO()
        dummy_image.save(img_bytes, format='PNG')
        img_bytes = img_bytes.getvalue()
        
        # Test the vision service
        vision_service = VisionService()
        result = vision_service.analyze(img_bytes)
        
        print(f"✅ Vision service analysis result: {result}")
        return True
    except Exception as e:
        print(f"❌ Vision service failed: {e}")
        return False

def main():
    print("🤖 Testing AI Models for Vision Chat Assistant")
    print("=" * 60)
    
    yolo_ok = test_yolo_loading()
    clip_ok = test_clip_loading()
    vision_ok = test_vision_service()
    
    print("\n" + "=" * 60)
    
    if yolo_ok and clip_ok and vision_ok:
        print("🎉 ALL AI MODELS WORKING!")
        print("✅ YOLOv8: Ready for object detection")
        print("✅ CLIP: Ready for scene understanding")
        print("✅ Vision Service: Ready for image analysis")
    else:
        print("❌ Some AI models failed to load")
        print("💡 Try: pip install ultralytics transformers torch")

if __name__ == "__main__":
    main()
