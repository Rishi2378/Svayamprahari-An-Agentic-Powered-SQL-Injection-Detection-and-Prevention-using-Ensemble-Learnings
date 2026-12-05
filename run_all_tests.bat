@echo off
setlocal enabledelayedexpansion
title Suraksha-AI Target Application Automated Test Suite Runner

echo ===============================================================================
echo          SURAKSHA-AI TARGET APPLICATION AUTOMATED TEST SUITE RUNNER
echo ===============================================================================
echo.

:: Detect workspace root directory
set "WORKSPACE_DIR=%~dp0"
cd /d "%WORKSPACE_DIR%"

:: Determine Python executable (prefer Backend virtualenv if available)
if exist "Backend\venv\Scripts\python.exe" (
    set "PYTHON_EXE=Backend\venv\Scripts\python.exe"
    echo [*] Using Python from virtual environment: Backend\venv
) else (
    set "PYTHON_EXE=python"
    echo [*] Using system Python
)

:: Optional CLI argument overrides:
:: Usage: run_all_tests.bat [TARGET_URL] [REQUESTS_COUNT] [DELAY_SECONDS]
set "TARGET_URL=%~1"
set "REQUEST_COUNT=%~2"
set "DELAY_SEC=%~3"

:: Defaults if not provided
if "%TARGET_URL%"=="" set "TARGET_URL=http://localhost:3000/api/login"
if "%REQUEST_COUNT%"=="" set "REQUEST_COUNT=5"
if "%DELAY_SEC%"=="" set "DELAY_SEC=0.5"

set "TEST_PARAMS=--url %TARGET_URL% --requests %REQUEST_COUNT% --delay %DELAY_SEC%"

echo.
echo Configuration:
echo   - Target Endpoint:   %TARGET_URL%
echo   - Requests per Test: %REQUEST_COUNT%
echo   - Delay per Attack:  %DELAY_SEC%s
echo.
echo ===============================================================================
echo Starting execution of all 11 vulnerability test suites sequentially...
echo ===============================================================================
echo.

:: Test Suite 1: Authentication Bypass
echo [1/11] Running Authentication Bypass Test (test_auth_bypass.py)...
%PYTHON_EXE% test_auth_bypass.py %TEST_PARAMS%
if errorlevel 1 (
    echo [!] Warning: test_auth_bypass.py exited with error code %errorlevel%
)
echo.

:: Test Suite 2: Boolean-Based Blind SQLi
echo [2/11] Running Boolean-Based Blind SQLi Test (test_boolean_sqli.py)...
%PYTHON_EXE% test_boolean_sqli.py %TEST_PARAMS%
if errorlevel 1 (
    echo [!] Warning: test_boolean_sqli.py exited with error code %errorlevel%
)
echo.

:: Test Suite 3: Error-Based SQLi
echo [3/11] Running Error-Based SQLi Test (test_error_sqli.py)...
%PYTHON_EXE% test_error_sqli.py %TEST_PARAMS%
if errorlevel 1 (
    echo [!] Warning: test_error_sqli.py exited with error code %errorlevel%
)
echo.

:: Test Suite 4: UNION-Based SQLi
echo [4/11] Running UNION-Based SQLi Test (test_union_sqli.py)...
%PYTHON_EXE% test_union_sqli.py %TEST_PARAMS%
if errorlevel 1 (
    echo [!] Warning: test_union_sqli.py exited with error code %errorlevel%
)
echo.

:: Test Suite 5: Time-Based Blind SQLi
echo [5/11] Running Time-Based Blind SQLi Test (test_time_sqli.py)...
%PYTHON_EXE% test_time_sqli.py %TEST_PARAMS%
if errorlevel 1 (
    echo [!] Warning: test_time_sqli.py exited with error code %errorlevel%
)
echo.

:: Test Suite 6: Stacked Queries SQLi
echo [6/11] Running Stacked Queries SQLi Test (test_stacked_sqli.py)...
%PYTHON_EXE% test_stacked_sqli.py %TEST_PARAMS%
if errorlevel 1 (
    echo [!] Warning: test_stacked_sqli.py exited with error code %errorlevel%
)
echo.

:: Test Suite 7: Tautology-Based SQLi
echo [7/11] Running Tautology-Based SQLi Test (test_tautology_sqli.py)...
%PYTHON_EXE% test_tautology_sqli.py %TEST_PARAMS%
if errorlevel 1 (
    echo [!] Warning: test_tautology_sqli.py exited with error code %errorlevel%
)
echo.

:: Test Suite 8: Obfuscated SQLi
echo [8/11] Running Obfuscated SQLi Test (test_obfuscated_sqli.py)...
%PYTHON_EXE% test_obfuscated_sqli.py %TEST_PARAMS%
if errorlevel 1 (
    echo [!] Warning: test_obfuscated_sqli.py exited with error code %errorlevel%
)
echo.

:: Test Suite 9: Out-of-Band (OOB) SQLi
echo [9/11] Running Out-of-Band (OOB) SQLi Test (test_oob_sqli.py)...
%PYTHON_EXE% test_oob_sqli.py %TEST_PARAMS%
if errorlevel 1 (
    echo [!] Warning: test_oob_sqli.py exited with error code %errorlevel%
)
echo.

:: Test Suite 10: Polyglot SQLi
echo [10/11] Running Polyglot SQLi Test (test_polyglot_sqli.py)...
%PYTHON_EXE% test_polyglot_sqli.py %TEST_PARAMS%
if errorlevel 1 (
    echo [!] Warning: test_polyglot_sqli.py exited with error code %errorlevel%
)
echo.

:: Test Suite 11: Second-Order Stored SQLi
echo [11/11] Running Second-Order Stored SQLi Test (test_second_order.py)...
%PYTHON_EXE% test_second_order.py %TEST_PARAMS%
if errorlevel 1 (
    echo [!] Warning: test_second_order.py exited with error code %errorlevel%
)
echo.

echo ===============================================================================
echo                ALL 11 TEST SUITES COMPLETED!
echo ===============================================================================
echo.
echo Review telemetry & intercepted threats at:
echo   - Web UI Dashboard: http://localhost:5173/attack-logs
echo   - Backend DB:       Backend/instance/suraksha.db
echo.
pause
