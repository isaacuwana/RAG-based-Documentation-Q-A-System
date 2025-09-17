@echo off
echo RAG Documentation Q&A System
echo =============================

REM Try different Python commands
python --version >nul 2>&1
if %errorlevel% == 0 (
    echo Using python command
    set PYTHON_CMD=python
    goto :run_system
)

python3 --version >nul 2>&1
if %errorlevel% == 0 (
    echo Using python3 command
    set PYTHON_CMD=python3
    goto :run_system
)

py --version >nul 2>&1
if %errorlevel% == 0 (
    echo Using py command
    set PYTHON_CMD=py
    goto :run_system
)

echo ERROR: Python not found. Please install Python 3.8+ from python.org
pause
exit /b 1

:run_system
echo.
echo Available commands:
echo 1. Check system status
echo 2. Run interactive Q&A
echo 3. Run system validation
echo 4. Install dependencies
echo 5. Exit
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" (
    %PYTHON_CMD% main.py status
    goto :end
)

if "%choice%"=="2" (
    %PYTHON_CMD% main.py query
    goto :end
)

if "%choice%"=="3" (
    %PYTHON_CMD% validate_system.py
    goto :end
)

if "%choice%"=="4" (
    %PYTHON_CMD% -m pip install -r requirements.txt
    goto :end
)

if "%choice%"=="5" (
    exit /b 0
)

echo Invalid choice. Please try again.
goto :run_system

:end
echo.
pause