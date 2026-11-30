@echo off
setlocal

echo [1/3] Checking Docker status...
docker info >nul 2>&1
if %errorlevel% equ 0 goto DOCKER_READY

echo Docker Desktop is not running. Starting Docker Desktop...
start "" "C:\Program Files\Docker\Docker\Docker Desktop.exe"
echo Waiting for Docker to start (this may take a few seconds)...

:WAITLOOP
timeout /t 5 /nobreak >nul
docker info >nul 2>&1
if %errorlevel% neq 0 goto WAITLOOP

:DOCKER_READY
echo Docker is ready!

echo [2/3] Starting n8n container...
docker start n8n >nul 2>&1
if %errorlevel% neq 0 (
    echo Creating and starting new n8n container...
    docker run -d --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n --restart unless-stopped n8nio/n8n:latest
)

echo [3/3] Opening n8n in browser...
start http://localhost:5678
echo n8n is up and running at http://localhost:5678 !
endlocal
