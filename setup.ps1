# Seagrass Project - Initial Setup Script for PowerShell

Write-Host ""
Write-Host "======================================"
Write-Host "  Seagrass Project - Initial Setup"
Write-Host "======================================"
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python detected: $pythonVersion" -ForegroundColor Green
    Write-Host ""
} catch {
    Write-Host "Error: Python is not installed or not in PATH!" -ForegroundColor Red
    Write-Host "Please install Python 3.11+ and try again."
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if virtual environment exists
if (Test-Path "virtualenv\Scripts\Activate.ps1") {
    Write-Host "Virtual environment already exists." -ForegroundColor Cyan
    Write-Host ""
    goto Activate
}

# Create virtual environment
Write-Host "Creating virtual environment..." -ForegroundColor Yellow
python -m venv virtualenv

if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Failed to create virtual environment" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "Virtual environment created successfully!" -ForegroundColor Green
Write-Host ""

:Activate
# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& ".\virtualenv\Scripts\Activate.ps1"

if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Failed to activate virtual environment" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "Virtual environment activated successfully" -ForegroundColor Green
Write-Host ""

# Upgrade pip
Write-Host "Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip

# Install requirements
Write-Host ""
Write-Host "Installing dependencies from requirements.txt..." -ForegroundColor Yellow
pip install -r requirements.txt

if ($LASTEXITCODE -ne 0) {
    Write-Host "Warning: Some packages may have failed to install" -ForegroundColor Yellow
    Write-Host "Please check the output above for details"
}

Write-Host ""
Write-Host "======================================"
Write-Host "  Dependencies Installed"
Write-Host "======================================"
Write-Host ""

# Run Django checks
Write-Host "Running Django system check..." -ForegroundColor Yellow
python manage.py check

if ($LASTEXITCODE -ne 0) {
    Write-Host "Warning: Django check completed with issues" -ForegroundColor Yellow
    Write-Host "Please review the output above"
}

Write-Host ""
Write-Host "======================================"
Write-Host "  Setup Complete!" -ForegroundColor Green
Write-Host "======================================"
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Green
Write-Host "1. Configure your database in seagrass_project/settings.py"
Write-Host "2. Run: python manage.py migrate"
Write-Host "3. Run: python manage.py createsuperuser"
Write-Host "4. Run: .\runserver.ps1 to start development server"
Write-Host ""
Write-Host "For more information, see README.md"
Write-Host ""
Write-Host "Press Enter to exit"
Read-Host
