@echo off
title BAIT Platform Launcher
echo ===================================================
echo     Starting BAIT - Cyber Safety Platform
echo ===================================================
echo.

cd /d "%~dp0backend"

if not exist ".env" (
    echo [INFO] Creating .env file from .env.example...
    copy .env.example .env >nul
)

if not exist "venv\Scripts\python.exe" (
    echo [INFO] Creating Python virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Python is not found in PATH or failed to create venv.
        pause
        exit /b 1
    )
)

venv\Scripts\python.exe -c "import fastapi, uvicorn, sqlalchemy, email_validator, jose, bcrypt" >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installing or updating backend dependencies...
    venv\Scripts\python.exe -m pip install --upgrade pip
    venv\Scripts\pip.exe install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install backend dependencies.
        pause
        exit /b 1
    )
)

set "BACKEND_PORT="
set "START_BACKEND=1"
for %%P in (8000 8001) do (
    venv\Scripts\python.exe -c "import json,sys,urllib.request; r=urllib.request.urlopen('http://127.0.0.1:%%P/api/v1/health',timeout=1); sys.exit(0 if json.load(r).get('service')=='BAIT API' else 1)" >nul 2>&1
    if not errorlevel 1 (
        set "BACKEND_PORT=%%P"
        set "START_BACKEND=0"
        goto backend_configured
    )
)

set "BACKEND_PORT=8000"
venv\Scripts\python.exe -c "import socket; s=socket.socket(); s.bind(('127.0.0.1',8000)); s.close()" >nul 2>&1
if errorlevel 1 (
    set "BACKEND_PORT=8001"
    venv\Scripts\python.exe -c "import socket; s=socket.socket(); s.bind(('127.0.0.1',8001)); s.close()" >nul 2>&1
    if errorlevel 1 (
        echo [ERROR] Ports 8000 and 8001 are both in use by other services. Stop one and try again.
        pause
        exit /b 1
    )
)

:backend_configured
if "%START_BACKEND%"=="1" (
    echo [INFO] Starting Backend Server on http://127.0.0.1:%BACKEND_PORT%...
    start "BAIT Backend (FastAPI)" /D "%~dp0backend" cmd /k "venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port %BACKEND_PORT%"
) else (
    echo [INFO] Reusing BAIT backend on http://127.0.0.1:%BACKEND_PORT%...
)

echo [INFO] Starting Frontend Server on http://localhost:5500...
start "BAIT Frontend Server" /D "%~dp0frontend" cmd /k "..\backend\venv\Scripts\python.exe -m http.server 5500"

echo [INFO] Waiting for backend to become ready...
timeout /t 3 /nobreak >nul
powershell -NoProfile -Command "try { $r = Invoke-WebRequest -Uri 'http://127.0.0.1:%BACKEND_PORT%/api/v1/health' -UseBasicParsing -TimeoutSec 3; $health = $r.Content | ConvertFrom-Json; if ($r.StatusCode -eq 200 -and $health.service -eq 'BAIT API') { Write-Host '[OK] BAIT API is responding on http://127.0.0.1:%BACKEND_PORT%' -ForegroundColor Green } else { Write-Host '[WARN] A server responded, but it is not the BAIT API.' -ForegroundColor Yellow } } catch { Write-Host '[WARN] Backend is still starting or failed. Check the BAIT Backend window!' -ForegroundColor Yellow }"

echo [INFO] Opening BAIT in your default browser...
start http://localhost:5500

echo.
echo ===================================================
echo     BAIT URLs:
echo     - Frontend: http://localhost:5500
echo     - Backend Health: http://127.0.0.1:%BACKEND_PORT%/api/v1/health
echo     - Backend API Docs: http://127.0.0.1:%BACKEND_PORT%/api/docs
echo ===================================================
echo.
echo Keep BOTH the Backend and Frontend terminal windows open!
pause
