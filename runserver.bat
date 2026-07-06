@echo off
REM Seagrass Project - Development Server Startup Script for Windows

echo.
echo ======================================
echo  Seagrass Project - Development Start
echo ======================================
echo.

REM Check if virtual environment exists
if not exist "virtualenv\Scripts\activate.bat" (
    echo Error: Virtual environment not found!
    echo Please run setup.bat first.
    exit /b 1
)

REM Activate virtual environment
call virtualenv\Scripts\activate.bat

if errorlevel 1 (
    echo Error: Failed to activate virtual environment
    exit /b 1
)

echo Virtual environment activated successfully
echo.

REM Run Django migrations
echo Running database migrations...
python manage.py migrate --noinput

if errorlevel 1 (
    echo Warning: Migration completed with warnings
)

echo.
echo ======================================
echo  Development Server Starting...
echo ======================================
echo.
echo Server will run at: http://127.0.0.1:8000/
echo Admin panel at: http://127.0.0.1:8000/admin/
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start development server
python manage.py runserver 0.0.0.0:8000

pause
