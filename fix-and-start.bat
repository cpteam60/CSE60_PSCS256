@echo off
echo 🚀 Fixing and Starting AI Vision Chat Assistant
echo ================================================

echo.
echo 📦 Installing Python dependencies...
cd api
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ Failed to install Python dependencies
    pause
    exit /b 1
)

echo.
echo 🗄️ Setting up database...
alembic upgrade head
if %errorlevel% neq 0 (
    echo ❌ Failed to run database migrations
    pause
    exit /b 1
)

echo.
echo 📦 Installing Node.js dependencies...
cd ..\web
npm install
if %errorlevel% neq 0 (
    echo ❌ Failed to install Node.js dependencies
    pause
    exit /b 1
)

echo.
echo 🎉 Setup completed successfully!
echo.
echo 📝 Next steps:
echo 1. Edit api\.env to add your API keys
echo 2. Start the backend: cd api ^&^& uvicorn app:app --reload
echo 3. Start the frontend: cd web ^&^& npm run dev
echo 4. Open http://localhost:3000 in your browser
echo.
pause
