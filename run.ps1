Write-Host "===================================================" -ForegroundColor Cyan
Write-Host "    Starting BAIT - Cyber Safety Platform" -ForegroundColor Cyan
Write-Host "===================================================" -ForegroundColor Cyan
Write-Host ""

$root = $PSScriptRoot
if (-not $root) { $root = (Get-Location).Path }

Set-Location "$root\backend"

if (-not (Test-Path ".env")) {
    Write-Host "[INFO] Creating .env configuration from .env.example..." -ForegroundColor Yellow
    Copy-Item ".env.example" ".env"
}

if (-not (Test-Path "venv\Scripts\python.exe")) {
    Write-Host "[INFO] Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
}

& ".\venv\Scripts\python.exe" -c "import fastapi, uvicorn, sqlalchemy, email_validator, jose, bcrypt" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "[INFO] Installing backend dependencies..." -ForegroundColor Yellow
    & ".\venv\Scripts\python.exe" -m pip install --upgrade pip
    & ".\venv\Scripts\pip.exe" install -r requirements.txt
}

$backendPort = $null
foreach ($candidatePort in @(8000, 8001)) {
    & ".\venv\Scripts\python.exe" -c "import json,sys,urllib.request; r=urllib.request.urlopen('http://127.0.0.1:$candidatePort/api/v1/health',timeout=1); sys.exit(0 if json.load(r).get('service')=='BAIT API' else 1)" 2>$null
    if ($LASTEXITCODE -eq 0) {
        $backendPort = $candidatePort
        break
    }
}

$startBackend = $null -eq $backendPort
if ($startBackend) {
    $backendPort = 8000
    & ".\venv\Scripts\python.exe" -c "import socket; s=socket.socket(); s.bind(('127.0.0.1',$backendPort)); s.close()" 2>$null
    if ($LASTEXITCODE -ne 0) {
        $backendPort = 8001
        & ".\venv\Scripts\python.exe" -c "import socket; s=socket.socket(); s.bind(('127.0.0.1',$backendPort)); s.close()" 2>$null
        if ($LASTEXITCODE -ne 0) {
            Write-Host "[ERROR] Ports 8000 and 8001 are both in use by other services. Stop one and try again." -ForegroundColor Red
            exit 1
        }
    }

    Write-Host "[INFO] Launching Backend on http://127.0.0.1:$backendPort..." -ForegroundColor Green
    Start-Process powershell -WorkingDirectory "$root\backend" -ArgumentList "-NoExit", "-Command", ".\venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port $backendPort"
} else {
    Write-Host "[INFO] Reusing BAIT backend on http://127.0.0.1:$backendPort..." -ForegroundColor Green
}

Write-Host "[INFO] Launching Frontend on http://localhost:5500..." -ForegroundColor Green
Start-Process powershell -WorkingDirectory "$root\frontend" -ArgumentList "-NoExit", "-Command", "..\backend\venv\Scripts\python.exe -m http.server 5500"

Start-Sleep -Seconds 3

try {
    $resp = Invoke-WebRequest -Uri "http://127.0.0.1:$backendPort/api/v1/health" -UseBasicParsing -TimeoutSec 3
    $health = $resp.Content | ConvertFrom-Json
    if ($resp.StatusCode -eq 200 -and $health.service -eq "BAIT API") {
        Write-Host "[OK] BAIT API is ready on http://127.0.0.1:$backendPort" -ForegroundColor Green
    }
} catch {
    Write-Host "[WARN] BAIT backend did not respond yet on port $backendPort. Check the BAIT Backend terminal window for errors." -ForegroundColor Yellow
}

Write-Host "[INFO] Opening browser at http://localhost:5500..." -ForegroundColor Cyan
Start-Process "http://localhost:5500"

Write-Host ""
Write-Host "Keep BOTH the backend and frontend terminal windows open."
