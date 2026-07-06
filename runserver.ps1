# Seagrass Project - Development Server Startup Script for PowerShell

Write-Host ""
Write-Host "======================================"
Write-Host "  Seagrass Project - Development Start"
Write-Host "======================================"
Write-Host ""

# Check if virtual environment exists
if (-not (Test-Path "virtualenv\Scripts\Activate.ps1")) {
    Write-Host "Error: Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please run setup_powershell.ps1 first."
    exit 1
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Green
& ".\virtualenv\Scripts\Activate.ps1"

if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Failed to activate virtual environment" -ForegroundColor Red
    exit 1
}

Write-Host "Virtual environment activated successfully" -ForegroundColor Green
Write-Host ""

# Run Django migrations
Write-Host "Running database migrations..." -ForegroundColor Yellow
python manage.py migrate --noinput

if ($LASTEXITCODE -ne 0) {
    Write-Host "Warning: Migration completed with warnings" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "======================================"
Write-Host "  Development Server Starting..."
Write-Host "======================================"
Write-Host ""
Write-Host "Server will run at: http://127.0.0.1:8000/" -ForegroundColor Cyan
Write-Host "Admin panel at: http://127.0.0.1:8000/admin/" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Start development server
python manage.py runserver 0.0.0.0:8000
