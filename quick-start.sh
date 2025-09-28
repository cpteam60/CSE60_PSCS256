#!/bin/bash

echo "🚀 AI Vision Chat Assistant - Quick Start"
echo "========================================"

echo ""
echo "📋 Prerequisites Check..."

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python is not installed. Please install Python 3.11 or higher."
    exit 1
fi

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 18 or higher."
    exit 1
fi

echo "✅ Prerequisites check passed!"

echo ""
echo "🔧 Setting up backend..."
cd api

# Create virtual environment
if [ ! -d ".venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Create .env file
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cat > .env << EOF
DATABASE_URL=sqlite:///./sql_app.db
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
LLM_PROVIDER=openai
ENABLE_YOLO=0
ENABLE_CLIP=0
EOF
fi

# Run database migrations
echo "Running database migrations..."
python -m alembic upgrade head

echo ""
echo "🎨 Setting up frontend..."
cd ../web

# Install dependencies
if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies..."
    npm install
fi

# Create .env.local file
if [ ! -f ".env.local" ]; then
    echo "Creating .env.local file..."
    echo "NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8010" > .env.local
fi

echo ""
echo "🎉 Setup completed successfully!"
echo ""
echo "📋 Next steps:"
echo "1. Configure your API keys in api/.env"
echo "2. Start the backend: cd api && source .venv/bin/activate && python -m uvicorn app:app --reload"
echo "3. Start the frontend: cd web && npm run dev"
echo "4. Open http://localhost:3000 in your browser"
echo ""
echo "📚 For detailed instructions, see README.md"
echo ""
