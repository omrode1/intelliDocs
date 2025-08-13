@echo off
REM IntelliDocs Robust Installation Script for Windows
REM This script handles PyMuPDF compilation issues gracefully

echo 🚀 IntelliDocs Robust Installation Script
echo =========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH. Please install Python 3.8+ first.
    pause
    exit /b 1
)

REM Check Python version
for /f "tokens=2" %%i in ('python -c "import sys; print(sys.version.split()[0])"') do set PYTHON_VERSION=%%i
echo ✅ Python %PYTHON_VERSION% detected

REM Create virtual environment
echo 📦 Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo ✅ Virtual environment created
) else (
    echo ✅ Virtual environment already exists
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo ⬆️  Upgrading pip...
python -m pip install --upgrade pip

REM Install core dependencies first (without problematic packages)
echo 📚 Installing core dependencies...
pip install python-dotenv fastapi uvicorn pydantic numpy pandas reportlab

REM Try to install PyMuPDF with different approaches
echo 🔧 Attempting to install PyMuPDF...
set PYMUPDF_INSTALLED=false

REM Method 1: Try pre-compiled wheel
echo   Trying pre-compiled wheel...
pip install --only-binary=all PyMuPDF
if not errorlevel 1 (
    echo ✅ PyMuPDF installed successfully via pre-compiled wheel
    set PYMUPDF_INSTALLED=true
) else (
    echo   Pre-compiled wheel failed, trying alternative approaches...
    
    REM Method 2: Try specific version
    pip install PyMuPDF==1.23.7
    if not errorlevel 1 (
        echo ✅ PyMuPDF 1.23.7 installed successfully
        set PYMUPDF_INSTALLED=true
    ) else (
        echo   Version 1.23.7 failed, trying older version...
        
        REM Method 3: Try older version
        pip install PyMuPDF==1.23.6
        if not errorlevel 1 (
            echo ✅ PyMuPDF 1.23.6 installed successfully
            set PYMUPDF_INSTALLED=true
        ) else (
            echo   All PyMuPDF versions failed, will use PyPDF2 only
        )
    )
)

REM Install remaining dependencies
echo 📚 Installing remaining dependencies...
if "%PYMUPDF_INSTALLED%"=="true" (
    REM Install full requirements if PyMuPDF succeeded
    pip install -r requirements.txt
) else (
    REM Install without PyMuPDF
    echo   Installing dependencies without PyMuPDF...
    pip install PyPDF2 chromadb sentence-transformers llama-cpp-python
)

REM Create necessary directories
echo 📁 Creating necessary directories...
if not exist "uploads" mkdir uploads
if not exist "temp" mkdir temp

REM Copy environment file
if not exist ".env" (
    echo ⚙️  Creating .env file from template...
    copy env.example .env
    echo ✅ .env file created. Please edit it with your configuration.
) else (
    echo ✅ .env file already exists
)

REM Test the installation
echo 🧪 Testing the installation...
python test_system.py
if errorlevel 1 (
    echo.
    echo ❌ Installation test failed. Please check the errors above.
    pause
    exit /b 1
)

echo.
echo 🎉 Installation completed successfully!
echo.
if "%PYMUPDF_INSTALLED%"=="true" (
    echo ✅ PyMuPDF is installed - full PDF processing capabilities available
) else (
    echo ⚠️  PyMuPDF installation failed - using PyPDF2 fallback only
    echo    Some PDF features may be limited, but core functionality will work
)
echo.
echo Next steps:
echo 1. Edit .env file with your configuration
echo 2. Activate the virtual environment: venv\Scripts\activate.bat
echo 3. Run the demo: python demo.py
echo 4. Process your first PDF: python src\cli.py process --file your_document.pdf
echo.
echo For help, run: python src\cli.py --help
echo.
pause
