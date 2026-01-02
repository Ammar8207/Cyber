@echo off
echo ========================================
echo Starting Docusaurus + RAG Bot
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH
    pause
    exit /b 1
)

echo Step 1: Installing backend dependencies...
cd /d "%~dp0backend"
python -m pip install -e . >nul 2>&1
if errorlevel 1 (
    echo WARNING: Backend install had issues, continuing anyway...
)

REM Install uvicorn and fastapi if not already installed
python -m pip install fastapi uvicorn >nul 2>&1

echo Step 2: Installing frontend dependencies...
cd /d "%~dp0docu-youtube"
if not exist node_modules (
    echo Installing npm packages (this may take a few minutes^)...
    call npm install
)

echo.
echo ========================================
echo Starting Backend API on port 8000...
echo ========================================
cd /d "%~dp0backend"
start "Backend API" cmd /k "python api.py"

echo Waiting for backend to start...
timeout /t 5 /nobreak >nul

echo.
echo ========================================
echo Starting Docusaurus on port 3000...
echo ========================================
cd /d "%~dp0docu-youtube"
start "Docusaurus" cmd /k "npm run start"

echo.
echo ========================================
echo DONE!
echo ========================================
echo.
echo Backend API: http://localhost:8000
echo Docusaurus Site: http://localhost:3000
echo Chat Page: http://localhost:3000/chat
echo.
echo NOTE: If you haven't run the ingestion yet, the chat won't work.
echo To ingest docs, run: cd backend ^&^& python main.py --url "https://cyberattacks-in-history.vercel.app/docs" --batch-size 1
echo.
pause
