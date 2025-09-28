@echo off
echo 🚀 AI Vision Chat Assistant - Quick Start
echo ========================================

echo.
echo 📋 Prerequisites Check...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.11 or higher.
    pause
    exit /b 1
)

node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed. Please install Node.js 18 or higher.
    pause
    exit /b 1
)

echo ✅ Prerequisites check passed!

echo.
echo 🔧 Setting up backend...
cd api
if not exist .venv (
    echo Creating Python virtual environment...
    python -m venv .venv
)

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo Installing Python dependencies...
pip install -r requirements.txt

echo Setting up database...
if not exist .env (
    echo Creating .env file...
    echo DATABASE_URL=sqlite:///./sql_app.db > .env
    echo OPENAI_API_KEY=your_openai_api_key_here >> .env
    echo ANTHROPIC_API_KEY=your_anthropic_api_key_here >> .env
    echo LLM_PROVIDER=openai >> .env
    echo ENABLE_YOLO=0 >> .env
    echo ENABLE_CLIP=0 >> .env
)

echo Running database migrations...
python -m alembic upgrade head

echo.
echo 🎨 Setting up frontend...
cd ..\web
if not exist node_modules (
    echo Installing Node.js dependencies...
    npm install
)

if not exist .env.local (
    echo Creating .env.local file...
    echo NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8010 > .env.local
)

echo.
echo 🎉 Setup completed successfully!
echo.
echo 📋 Next steps:
echo 1. Configure your API keys in api\.env
echo 2. Start the backend: cd api ^&^& .venv\Scripts\python.exe -m uvicorn app:app --reload
echo 3. Start the frontend: cd web ^&^& npm run dev
echo 4. Open http://localhost:3000 in your browser
echo.
echo 📚 For detailed instructions, see README.md
echo.
pause
