@echo off
REM ZT-AISDLC Experiment Startup Script for Windows
REM ===============================================

echo.
echo ================================================
echo   ZT-AISDLC Virtual Federated Edge Laboratory
echo   Master's Thesis Experiment Environment
echo ================================================
echo.

REM Check if Docker is running
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker is not running.
    echo Please start Docker Desktop and try again.
    pause
    exit /b 1
)
echo [OK] Docker is running

REM Navigate to infrastructure directory
cd /d "%~dp0infrastructure"
if %errorlevel% neq 0 (
    echo [ERROR] Cannot find infrastructure directory
    pause
    exit /b 1
)

REM Start Docker Compose
echo.
echo Starting Docker services...
echo This may take 5-10 minutes on first run (downloading images)
echo.
docker-compose up -d

if %errorlevel% neq 0 (
    echo [ERROR] Failed to start Docker services
    pause
    exit /b 1
)

echo.
echo ================================================
echo   Services Starting...
echo ================================================
echo.
echo Cloud Services:
echo   - OPA Policy Server: http://localhost:8181
echo   - PostgreSQL: localhost:5432
echo   - Elasticsearch: http://localhost:9200
echo   - Cloud Gateway: http://localhost:8000
echo.
echo Edge Services:
echo   - Edge Gateway 1: http://localhost:8001 (phi3:mini)
echo   - Edge Gateway 2: http://localhost:8002 (codellama)
echo   - Edge Gateway 3: http://localhost:8003 (tinyllama)
echo   - Edge Gateway 4: http://localhost:8004 (deepseek)
echo   - Edge Gateway 5: http://localhost:8005 (starcoder)
echo.
echo Monitoring:
echo   - Prometheus: http://localhost:9090
echo   - Grafana: http://localhost:3000
echo.
echo ================================================
echo   Wait for services to be healthy before running experiments
echo   Run: python scripts/run_experiments.py --check-services
echo ================================================
echo.

cd /d "%~dp0"
pause
