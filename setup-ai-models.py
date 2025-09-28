#!/usr/bin/env python3
"""
Setup script for AI Vision Chat Assistant
This script helps install and configure the AI models
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def main():
    print("🚀 Setting up AI Vision Chat Assistant")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("api"):
        print("❌ Please run this script from the project root directory")
        sys.exit(1)
    
    # Install Python dependencies
    print("\n📦 Installing Python dependencies...")
    if not run_command("cd api && pip install -r requirements.txt", "Installing Python packages"):
        print("❌ Failed to install Python dependencies")
        sys.exit(1)
    
    # Create .env file if it doesn't exist
    env_file = "api/.env"
    if not os.path.exists(env_file):
        print("\n🔧 Creating environment configuration...")
        env_content = """# Database Configuration
DATABASE_URL=sqlite:///./data.db

# AI Service Configuration
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
LLM_PROVIDER=openai

# Computer Vision Models
ENABLE_YOLO=1
ENABLE_CLIP=1

# API Configuration
API_NAME=AI Vision Chat API
"""
        with open(env_file, 'w') as f:
            f.write(env_content)
        print("✅ Environment file created")
    
    # Install Node.js dependencies
    print("\n📦 Installing Node.js dependencies...")
    if not run_command("cd web && npm install", "Installing Node.js packages"):
        print("❌ Failed to install Node.js dependencies")
        sys.exit(1)
    
    # Run database migrations
    print("\n🗄️ Setting up database...")
    if not run_command("cd api && alembic upgrade head", "Running database migrations"):
        print("❌ Failed to run database migrations")
        sys.exit(1)
    
    print("\n🎉 Setup completed successfully!")
    print("\n📝 Next steps:")
    print("1. Edit api/.env to add your API keys:")
    print("   - OPENAI_API_KEY=your_actual_openai_key")
    print("   - ANTHROPIC_API_KEY=your_actual_anthropic_key")
    print("2. Start the backend: cd api && uvicorn app:app --reload")
    print("3. Start the frontend: cd web && npm run dev")
    print("4. Open http://localhost:3000 in your browser")

if __name__ == "__main__":
    main()
