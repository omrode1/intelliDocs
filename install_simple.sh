#!/bin/bash

# IntelliDocs Simple Installation Script
# This script only installs packages that work without compilation

set -e  # Exit on any error

echo "🚀 IntelliDocs Simple Installation Script"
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

# Install working packages only
echo "📚 Installing working packages (no compilation required)..."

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
    echo "⚠️  Note: This is a simplified version without:"
    echo "   - PyMuPDF (advanced PDF features)"
    echo "   - LLaMA integration (LLM features)"
    echo ""
    echo "✅ Core functionality available:"
    echo "   - PDF processing with PyPDF2"
    echo "   - Text chunking and embedding"
    echo "   - Vector search with ChromaDB"
    echo "   - Document management and search"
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
