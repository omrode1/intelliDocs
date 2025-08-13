@echo off
REM IntelliDocs Simple Installation Script for Windows
REM This script only installs packages that work without compilation

echo 🚀 IntelliDocs Simple Installation Script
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

REM Install working packages only
echo 📚 Installing working packages (no compilation required)...

echo   Installing python-dotenv...
pip install python-dotenv

echo   Installing fastapi...
pip install fastapi

echo   Installing uvicorn...
pip install uvicorn

echo   Installing pydantic...
pip install pydantic

echo   Installing numpy...
pip install numpy

echo   Installing pandas...
pip install pandas

echo   Installing reportlab...
pip install reportlab

echo   Installing PyPDF2...
pip install PyPDF2

echo   Installing chromadb...
pip install chromadb

echo   Installing sentence-transformers...
pip install sentence-transformers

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
echo ⚠️  Note: This is a simplified version without:
echo    - PyMuPDF (advanced PDF features)
echo    - LLaMA integration (LLM features)
echo.
echo ✅ Core functionality available:
echo    - PDF processing with PyPDF2
echo    - Text chunking and embedding
echo    - Vector search with ChromaDB
echo    - Document management and search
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
