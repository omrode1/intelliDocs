#!/bin/bash

# IntelliDocs Debug Installation Script
# This script installs packages individually to identify issues

set -e  # Exit on any error

echo "🔍 IntelliDocs Debug Installation Script"
echo "========================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
REQUIRED_VERSION="3.8"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo "❌ Python $PYTHON_VERSION is installed, but Python $REQUIRED_VERSION+ is required."
    exit 1
fi

echo "✅ Python $PYTHON_VERSION detected"

# Create virtual environment
echo "📦 Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install packages one by one to identify issues
echo "📚 Installing packages individually..."

echo "  Installing python-dotenv..."
pip install python-dotenv

echo "  Installing fastapi..."
pip install fastapi

echo "  Installing uvicorn..."
pip install uvicorn

echo "  Installing pydantic..."
pip install pydantic

echo "  Installing numpy..."
pip install numpy

echo "  Installing pandas..."
pip install pandas

echo "  Installing reportlab..."
pip install reportlab

echo "  Installing PyPDF2..."
pip install PyPDF2

echo "  Installing chromadb..."
pip install chromadb

echo "  Installing sentence-transformers..."
pip install sentence-transformers

echo "  Installing llama-cpp-python..."
pip install llama-cpp-python

# Try PyMuPDF with different approaches
echo "🔧 Attempting to install PyMuPDF..."
PYMUPDF_INSTALLED=false

# Method 1: Try pre-compiled wheel
echo "  Trying pre-compiled wheel..."
if pip install --only-binary=all PyMuPDF; then
    echo "✅ PyMuPDF installed successfully via pre-compiled wheel"
    PYMUPDF_INSTALLED=true
else
    echo "  Pre-compiled wheel failed, trying alternative approaches..."
    
    # Method 2: Try specific version
    if pip install PyMuPDF==1.23.7; then
        echo "✅ PyMuPDF 1.23.7 installed successfully"
        PYMUPDF_INSTALLED=true
    else
        echo "  Version 1.23.7 failed, trying older version..."
        
        # Method 3: Try older version
        if pip install PyMuPDF==1.23.6; then
            echo "✅ PyMuPDF 1.23.6 installed successfully"
            PYMUPDF_INSTALLED=true
        else
            echo "  All PyMuPDF versions failed, will use PyPDF2 only"
        fi
    fi
fi

# Create necessary directories
echo "📁 Creating necessary directories..."
mkdir -p uploads temp

# Copy environment file
if [ ! -f ".env" ]; then
    echo "⚙️  Creating .env file from template..."
    cp env.example .env
    echo "✅ .env file created. Please edit it with your configuration."
else
    echo "✅ .env file already exists"
fi

# Test the installation
echo "🧪 Testing the installation..."
if python test_system.py; then
    echo ""
    echo "🎉 Installation completed successfully!"
    echo ""
    if [ "$PYMUPDF_INSTALLED" = true ]; then
        echo "✅ PyMuPDF is installed - full PDF processing capabilities available"
    else
        echo "⚠️  PyMuPDF installation failed - using PyPDF2 fallback only"
        echo "   Some PDF features may be limited, but core functionality will work"
    fi
    echo ""
    echo "Next steps:"
    echo "1. Edit .env file with your configuration"
    echo "2. Activate the virtual environment: source venv/bin/activate"
    echo "3. Run the demo: python demo.py"
    echo "4. Process your first PDF: python src/cli.py process --file your_document.pdf"
    echo ""
    echo "For help, run: python src/cli.py --help"
else
    echo ""
    echo "❌ Installation test failed. Please check the errors above."
    exit 1
fi
