#!/usr/bin/env python3
"""
Test script to verify the AI Vision Chat Assistant API is working correctly
"""

import requests
import json

def test_chat_completion():
    """Test the chat completion endpoint"""
    url = "http://127.0.0.1:8010/chat/complete"
    data = {
        "messages": [
            {"role": "user", "content": "Hello, can you help me analyze an image?"}
        ]
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"✅ Chat Completion Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Response: {result.get('reply', 'No reply')[:100]}...")
            return True
        else:
            print(f"❌ Error: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False

def test_health():
    """Test the health endpoint"""
    url = "http://127.0.0.1:8010/health"
    
    try:
        response = requests.get(url)
        print(f"✅ Health Check Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Health: {result}")
            return True
        else:
            print(f"❌ Health Error: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Health Exception: {e}")
        return False

def main():
    print("🚀 Testing AI Vision Chat Assistant API")
    print("=" * 50)
    
    # Test health endpoint
    print("\n1. Testing Health Endpoint...")
    health_ok = test_health()
    
    # Test chat completion
    print("\n2. Testing Chat Completion...")
    chat_ok = test_chat_completion()
    
    print("\n" + "=" * 50)
    if health_ok and chat_ok:
        print("🎉 ALL TESTS PASSED! The API is working correctly.")
        print("✅ No more 422 errors")
        print("✅ Chat completion working")
        print("✅ Ready for frontend testing")
    else:
        print("❌ Some tests failed. Check the errors above.")
    
    print("\n📝 Next Steps:")
    print("1. Open http://localhost:3000 in your browser")
    print("2. Upload an image and test the analysis")
    print("3. Chat with the AI about the image")

if __name__ == "__main__":
    main()
