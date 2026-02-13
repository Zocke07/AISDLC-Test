@echo off
REM =============================================================================
REM ZT-AISDLC Network Latency Simulator (Windows)
REM =============================================================================
REM Simulates realistic WAN latency between Docker containers.
REM This script wraps Docker exec calls to the Linux-based containers.
REM
REM USAGE:
REM   simulate_network_latency.bat enable    - Apply latency profiles
REM   simulate_network_latency.bat disable   - Remove latency
REM   simulate_network_latency.bat status    - Show current settings
REM
REM NOTE: Requires Docker Desktop with Linux containers.
REM The tc (traffic control) commands run inside the Linux containers.
REM =============================================================================

setlocal

REM Configurable latency parameters (edit these as needed)
if "%EDGE_TO_CLOUD_DELAY_MS%"=="" set EDGE_TO_CLOUD_DELAY_MS=25
if "%JITTER_MS%"=="" set JITTER_MS=5

set CONTAINERS=zt-edge-gateway-1 zt-edge-gateway-2 zt-edge-ollama-1 zt-edge-ollama-2

if "%1"=="enable" goto enable
if "%1"=="disable" goto disable
if "%1"=="status" goto status
goto usage

:enable
echo.
echo ============================================================
echo ZT-AISDLC Network Latency Simulation - ENABLING
echo ============================================================
echo.
echo Configuration:
echo   Edge-to-Cloud delay: %EDGE_TO_CLOUD_DELAY_MS%ms +/- %JITTER_MS%ms
echo.

for %%c in (%CONTAINERS%) do (
    docker exec %%c tc qdisc del dev eth0 root 2>nul
    docker exec %%c tc qdisc add dev eth0 root netem delay %EDGE_TO_CLOUD_DELAY_MS%ms %JITTER_MS%ms distribution normal
    if not errorlevel 1 (
        echo   [OK] %%c: %EDGE_TO_CLOUD_DELAY_MS%ms +/- %JITTER_MS%ms
    ) else (
        echo   [!!] %%c: Failed - container may need iproute2 installed
    )
)

echo.
echo Latency simulation ENABLED.
goto end

:disable
echo.
echo ============================================================
echo ZT-AISDLC Network Latency Simulation - DISABLING
echo ============================================================
echo.

for %%c in (%CONTAINERS%) do (
    docker exec %%c tc qdisc del dev eth0 root 2>nul
    echo   [OK] %%c: latency removed
)

echo.
echo Latency simulation DISABLED.
goto end

:status
echo.
echo ============================================================
echo ZT-AISDLC Network Latency Simulation - STATUS
echo ============================================================
echo.

for %%c in (%CONTAINERS%) do (
    echo   %%c:
    docker exec %%c tc qdisc show dev eth0 2>nul || echo     (no qdisc or container not running)
)
echo.
goto end

:usage
echo Usage: %0 {enable^|disable^|status}
echo.
echo Environment variables:
echo   EDGE_TO_CLOUD_DELAY_MS  Edge-to-cloud delay (default: 25)
echo   JITTER_MS               Jitter +/- (default: 5)

:end
endlocal
