# RAG Documentation Q&A System - PowerShell Runner
# This script helps users run the system on Windows

Write-Host "RAG Documentation Q&A System" -ForegroundColor Cyan
Write-Host "=============================" -ForegroundColor Cyan

# Function to find Python executable
function Find-Python {
    $pythonCommands = @("python", "python3", "py")
    
    foreach ($cmd in $pythonCommands) {
        try {
            $version = & $cmd --version 2>$null
            if ($LASTEXITCODE -eq 0) {
                Write-Host "Found Python: $cmd ($version)" -ForegroundColor Green
                return $cmd
            }
        }
        catch {
            continue
        }
    }
    
    Write-Host "ERROR: Python not found. Please install Python 3.8+ from python.org" -ForegroundColor Red
    return $null
}

# Find Python
$pythonCmd = Find-Python
if (-not $pythonCmd) {
    Read-Host "Press Enter to exit"
    exit 1
}

# Main menu loop
do {
    Write-Host ""
    Write-Host "Available commands:" -ForegroundColor Yellow
    Write-Host "1. Check system status"
    Write-Host "2. Run interactive Q&A"
    Write-Host "3. Run system validation"
    Write-Host "4. Install dependencies"
    Write-Host "5. Setup system (first time)"
    Write-Host "6. Exit"
    Write-Host ""
    
    $choice = Read-Host "Enter your choice (1-6)"
    
    switch ($choice) {
        "1" {
            Write-Host "Checking system status..." -ForegroundColor Blue
            & $pythonCmd main.py status
        }
        "2" {
            Write-Host "Starting interactive Q&A..." -ForegroundColor Blue
            & $pythonCmd main.py query
        }
        "3" {
            Write-Host "Running system validation..." -ForegroundColor Blue
            & $pythonCmd validate_system.py
        }
        "4" {
            Write-Host "Installing dependencies..." -ForegroundColor Blue
            & $pythonCmd -m pip install -r requirements.txt
        }
        "5" {
            Write-Host "Running setup..." -ForegroundColor Blue
            & $pythonCmd setup.py
        }
        "6" {
            Write-Host "Goodbye!" -ForegroundColor Green
            break
        }
        default {
            Write-Host "Invalid choice. Please try again." -ForegroundColor Red
        }
    }
    
    if ($choice -ne "6") {
        Write-Host ""
        Read-Host "Press Enter to continue"
    }
    
} while ($choice -ne "6")