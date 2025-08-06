# Restaurant Recommendation System - PowerShell Launcher
# This script launches the Restaurant Recommendation System

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   Restaurant Recommendation System" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting the application..." -ForegroundColor Green
Write-Host ""

# Change to script directory
Set-Location $PSScriptRoot

# Run the main application
python main.py

Write-Host ""
Write-Host "Press any key to exit..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")