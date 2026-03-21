@echo off
REM =========================================================
REM  build_complete.bat  –  Build Mass France Invoice Upload
REM  Run as Administrator from the mass-france-invoice-upload
REM  folder.
REM =========================================================

echo ============================================
echo  Mass France Invoice Upload - Build Script
echo ============================================
echo.

REM 1. Install / upgrade required packages
echo [1/3] Installing Python packages...
pip install --upgrade pyinstaller pywin32 pandas openpyxl
if %errorlevel% neq 0 (
    echo ERROR: pip install failed. Ensure Python is installed and in PATH.
    pause
    exit /b 1
)

REM 2. Build the standalone executable
echo.
echo [2/3] Building standalone executable...
pyinstaller --onefile ^
            --windowed ^
            --name "MassFranceInvoiceUpload" ^
            --icon NONE ^
            mass_france_invoice_upload.py
if %errorlevel% neq 0 (
    echo ERROR: PyInstaller build failed.
    pause
    exit /b 1
)

REM 3. Done
echo.
echo [3/3] Build complete!
echo.
echo Executable: dist\MassFranceInvoiceUpload.exe
echo.
pause
