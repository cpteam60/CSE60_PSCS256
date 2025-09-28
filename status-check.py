#!/usr/bin/env python3
"""
Comprehensive status check for AI Vision Chat Assistant
"""

import requests
import json
import time

def check_backend():
    """Check if backend is running and responding"""
    try:
        # Health check
        health_response = requests.get("http://127.0.0.1:8010/health", timeout=5)
        if health_response.status_code == 200:
            print("✅ Backend Health: OK")
        else:
            print(f"❌ Backend Health: {health_response.status_code}")
            return False
        
        # Chat completion test
        chat_data = {
            "messages": [{"role": "user", "content": "Test message"}]
        }
        chat_response = requests.post(
            "http://127.0.0.1:8010/chat/complete", 
            json=chat_data, 
            timeout=10
        )
        
        if chat_response.status_code == 200:
            print("✅ Chat Completion: 200 OK (No 422 errors!)")
            return True
        else:
            print(f"❌ Chat Completion: {chat_response.status_code}")
            print(f"Response: {chat_response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Backend: Connection refused - server not running")
        return False
    except Exception as e:
        print(f"❌ Backend Error: {e}")
        return False

def check_frontend():
    """Check if frontend is running"""
    try:
        response = requests.get("http://localhost:3000", timeout=5)
        if response.status_code == 200:
            print("✅ Frontend: Running on localhost:3000")
            return True
        else:
            print(f"❌ Frontend: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Frontend: Connection refused - server not running")
        return False
    except Exception as e:
        print(f"❌ Frontend Error: {e}")
        return False

def main():
    print("🔍 AI Vision Chat Assistant - Status Check")
    print("=" * 60)
    
    backend_ok = check_backend()
    frontend_ok = check_frontend()
    
    print("\n" + "=" * 60)
    
    if backend_ok and frontend_ok:
        print("🎉 SUCCESS! All systems are operational!")
        print("✅ Backend: http://127.0.0.1:8010")
        print("✅ Frontend: http://localhost:3000")
        print("✅ No more 422 errors!")
        print("\n📝 Ready to test:")
        print("1. Open http://localhost:3000 in your browser")
        print("2. Upload an image and see realistic analysis")
        print("3. Chat with the AI - no more errors!")
    else:
        print("❌ Some issues detected. Check the errors above.")
        if not backend_ok:
            print("💡 Backend fix: Run 'cd api && uvicorn app:app --host 127.0.0.1 --port 8010'")
        if not frontend_ok:
            print("💡 Frontend fix: Run 'cd web && npm run dev'")

if __name__ == "__main__":
    main()
