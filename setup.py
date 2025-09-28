#!/usr/bin/env python3
"""
AI Vision Chat Assistant - Setup Script
This script helps set up the development environment for the AI Vision Chat Assistant.
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def run_command(command, cwd=None, shell=True):
    """Run a command and return the result."""
    try:
        result = subprocess.run(command, shell=shell, cwd=cwd, check=True, capture_output=True, text=True)
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr

def check_python_version():
    """Check if Python version is 3.11 or higher."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 11):
        print("❌ Python 3.11 or higher is required.")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def check_node_version():
    """Check if Node.js is installed."""
    success, output = run_command("node --version")
    if not success:
        print("❌ Node.js is not installed. Please install Node.js 18 or higher.")
        return False
    print(f"✅ Node.js {output.strip()} detected")
    return True

def setup_backend():
    """Set up the backend environment."""
    print("\n🔧 Setting up backend...")
    
    api_dir = Path("api")
    if not api_dir.exists():
        print("❌ API directory not found. Please run this script from the project root.")
        return False
    
    # Create virtual environment
    venv_path = api_dir / ".venv"
    if not venv_path.exists():
        print("Creating Python virtual environment...")
        success, output = run_command(f"python -m venv {venv_path}")
        if not success:
            print(f"❌ Failed to create virtual environment: {output}")
            return False
        print("✅ Virtual environment created")
    
    # Determine activation script path
    if platform.system() == "Windows":
        activate_script = venv_path / "Scripts" / "activate.bat"
        python_exec = venv_path / "Scripts" / "python.exe"
        pip_exec = venv_path / "Scripts" / "pip.exe"
    else:
        activate_script = venv_path / "bin" / "activate"
        python_exec = venv_path / "bin" / "python"
        pip_exec = venv_path / "bin" / "pip"
    
    # Install dependencies
    print("Installing Python dependencies...")
    success, output = run_command(f"{pip_exec} install -r requirements.txt", cwd=api_dir)
    if not success:
        print(f"❌ Failed to install dependencies: {output}")
        return False
    print("✅ Dependencies installed")
    
    # Create .env file if it doesn't exist
    env_file = api_dir / ".env"
    if not env_file.exists():
        print("Creating .env file...")
        env_content = """# Database Configuration
DATABASE_URL=sqlite:///./sql_app.db

# AI Service Configuration
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
LLM_PROVIDER=openai

# AI Model Configuration
ENABLE_YOLO=0
ENABLE_CLIP=0

# Development Configuration
DEBUG=True
"""
        env_file.write_text(env_content)
        print("✅ .env file created")
    
    return True

def setup_frontend():
    """Set up the frontend environment."""
    print("\n🔧 Setting up frontend...")
    
    web_dir = Path("web")
    if not web_dir.exists():
        print("❌ Web directory not found. Please run this script from the project root.")
        return False
    
    # Install dependencies
    print("Installing Node.js dependencies...")
    success, output = run_command("npm install", cwd=web_dir)
    if not success:
        print(f"❌ Failed to install dependencies: {output}")
        return False
    print("✅ Dependencies installed")
    
    # Create .env.local file if it doesn't exist
    env_file = web_dir / ".env.local"
    if not env_file.exists():
        print("Creating .env.local file...")
        env_content = """NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8010
"""
        env_file.write_text(env_content)
        print("✅ .env.local file created")
    
    return True

def setup_database():
    """Set up the database."""
    print("\n🔧 Setting up database...")
    
    api_dir = Path("api")
    if not api_dir.exists():
        print("❌ API directory not found.")
        return False
    
    # Determine Python executable path
    if platform.system() == "Windows":
        python_exec = api_dir / ".venv" / "Scripts" / "python.exe"
    else:
        python_exec = api_dir / ".venv" / "bin" / "python"
    
    # Run database migrations
    print("Running database migrations...")
    success, output = run_command(f"{python_exec} -m alembic upgrade head", cwd=api_dir)
    if not success:
        print(f"❌ Failed to run migrations: {output}")
        return False
    print("✅ Database migrations completed")
    
    return True

def main():
    """Main setup function."""
    print("🚀 AI Vision Chat Assistant - Setup Script")
    print("=" * 50)
    
    # Check prerequisites
    if not check_python_version():
        sys.exit(1)
    
    if not check_node_version():
        sys.exit(1)
    
    # Setup backend
    if not setup_backend():
        print("❌ Backend setup failed")
        sys.exit(1)
    
    # Setup frontend
    if not setup_frontend():
        print("❌ Frontend setup failed")
        sys.exit(1)
    
    # Setup database
    if not setup_database():
        print("❌ Database setup failed")
        sys.exit(1)
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Configure your API keys in api/.env")
    print("2. Start the backend: cd api && .venv\\Scripts\\python.exe -m uvicorn app:app --reload")
    print("3. Start the frontend: cd web && npm run dev")
    print("4. Open http://localhost:3000 in your browser")
    print("\n📚 For detailed instructions, see README.md")

if __name__ == "__main__":
    main()
