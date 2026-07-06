@echo off
REM Seagrass Project - Initial Setup Script for Windows

echo.
echo ======================================
echo  Seagrass Project - Initial Setup
echo ======================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH!
    echo Please install Python 3.11+ and try again.
    pause
    exit /b 1
)

echo Python detected: 
python --version
echo.

REM Check if virtual environment exists
if exist "virtualenv\Scripts\activate.bat" (
    echo Virtual environment already exists.
    echo.
    goto activate
)

REM Create virtual environment
echo Creating virtual environment...
python -m venv virtualenv

if errorlevel 1 (
    echo Error: Failed to create virtual environment
    pause
    exit /b 1
)

echo Virtual environment created successfully!
echo.

:activate
REM Activate virtual environment
echo Activating virtual environment...
call virtualenv\Scripts\activate.bat

if errorlevel 1 (
    echo Error: Failed to activate virtual environment
    pause
    exit /b 1
)

echo Virtual environment activated successfully
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo.
echo Installing dependencies from requirements.txt...
pip install -r requirements.txt

if errorlevel 1 (
    echo Warning: Some packages may have failed to install
    echo Please check the output above for details
)

echo.
echo ======================================
echo  Dependencies Installed
echo ======================================
echo.

REM Run Django checks
echo Running Django system check...
python manage.py check

if errorlevel 1 (
    echo Warning: Django check completed with issues
    echo Please review the output above
)

echo.
echo ======================================
echo  Setup Complete!
echo ======================================
echo.
echo Next steps:
echo 1. Configure your database in seagrass_project/settings.py
echo 2. Run: python manage.py migrate
echo 3. Run: python manage.py createsuperuser
echo 4. Run: runserver.bat to start development server
echo.
echo For more information, see README.md
echo.

pause
