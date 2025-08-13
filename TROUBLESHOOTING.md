# IntelliDocs Troubleshooting Guide

## 🚨 Common Installation Issues

### 1. PyMuPDF Compilation Errors

**Symptoms:**
```
platform/c++/implementation/functions.cpp:379:24: error: 'll_pdf_dict_get' was not declared in this scope
```

**Cause:** PyMuPDF requires C++ compilation and specific system libraries that may be missing on your system.

**Solutions:**
- **Use the simple installation script:** `./install_simple.sh` (Linux/macOS) or `install_simple.bat` (Windows)
- **Install system dependencies** (Linux):
  ```bash
  sudo apt-get update
  sudo apt-get install build-essential python3-dev
  ```
- **Use pre-compiled wheels:**
  ```bash
  pip install --only-binary=all PyMuPDF
  ```

### 2. LLaMA-cpp-python Compilation Errors

**Symptoms:**
```
undefined reference to `GOMP_barrier@GOMP_1.0'
undefined reference to `omp_get_thread_num@OMP_1.0'
```

**Cause:** Missing OpenMP libraries and complex C++ compilation requirements.

**Solutions:**
- **Skip LLaMA for now:** Use the simple installation that excludes this package
- **Install OpenMP libraries** (Linux):
  ```bash
  sudo apt-get install libgomp1 libomp-dev
  ```
- **Use conda environment** with pre-compiled packages:
  ```bash
  conda install -c conda-forge llama-cpp-python
  ```

### 3. Python Version Compatibility

**Symptoms:**
```
ERROR: Package 'package-name' requires a different Python: not 3.13
```

**Cause:** Some packages haven't been updated for Python 3.13 yet.

**Solutions:**
- **Use Python 3.11 or 3.12** (more stable with packages)
- **Create a new virtual environment** with compatible Python version
- **Use the simple installation script** which tests compatibility

## 🔧 Installation Strategies

### Strategy 1: Simple Installation (Recommended for Beginners)

```bash
# Linux/macOS
./install_simple.sh

# Windows
install_simple.bat
```

**What you get:**
- ✅ PDF processing with PyPDF2
- ✅ Text chunking and embedding
- ✅ Vector search with ChromaDB
- ✅ Document management and search
- ⚠️ No advanced PDF features (PyMuPDF)
- ⚠️ No LLaMA integration

### Strategy 2: Robust Installation (Advanced Users)

```bash
# Linux/macOS
./install_robust.sh

# Windows
install_robust.bat
```

**What you get:**
- ✅ All features if compilation succeeds
- ⚠️ May fail on some systems
- 🔄 Automatic fallback to simple installation

### Strategy 3: Debug Installation (Troubleshooting)

```bash
# Linux/macOS
./install_debug.sh
```

**What you get:**
- 🔍 Step-by-step package installation
- 📍 Exact failure point identification
- 💡 Detailed error information

## 🐛 System-Specific Solutions

### Ubuntu/Debian Linux

```bash
# Install system dependencies
sudo apt-get update
sudo apt-get install build-essential python3-dev libgomp1 libomp-dev

# Try installation again
./install_robust.sh
```

### CentOS/RHEL/Fedora

```bash
# Install system dependencies
sudo yum groupinstall "Development Tools"
sudo yum install python3-devel libgomp

# Try installation again
./install_robust.sh
```

### macOS

```bash
# Install Xcode command line tools
xcode-select --install

# Install Homebrew dependencies
brew install libomp

# Try installation again
./install_robust.sh
```

### Windows

```bash
# Install Visual Studio Build Tools
# Download from: https://visualstudio.microsoft.com/downloads/

# Or use pre-compiled wheels
pip install --only-binary=all PyMuPDF llama-cpp-python
```

## 🔍 Diagnosing Issues

### Check System Information

```bash
# Python version
python --version

# System architecture
uname -m

# Available memory
free -h

# Disk space
df -h
```

### Check Package Compatibility

```bash
# Test individual packages
pip install --dry-run PyMuPDF
pip install --dry-run llama-cpp-python

# Check available wheels
pip index versions PyMuPDF
```

### Test Core Functionality

```bash
# Test basic Python functionality
python -c "import sys; print('Python works')"

# Test virtual environment
source venv/bin/activate
python -c "import sys; print('Virtual env works')"
```

## 🚀 Alternative Solutions

### 1. Use Docker (Recommended for Complex Systems)

```bash
# Create Dockerfile with pre-configured environment
docker build -t intellidocs .
docker run -it intellidocs
```

### 2. Use Conda Environment

```bash
# Create conda environment
conda create -n intellidocs python=3.11
conda activate intellidocs

# Install packages
conda install -c conda-forge pymupdf chromadb sentence-transformers
```

### 3. Use Cloud Development Environment

- **GitHub Codespaces**
- **GitPod**
- **VS Code Dev Containers**

## 📞 Getting Help

### 1. Check Error Logs

```bash
# Run with verbose output
pip install -v PyMuPDF

# Check system logs
journalctl -xe
```

### 2. Common Error Patterns

| Error Pattern | Likely Cause | Solution |
|---------------|---------------|----------|
| `gcc: command not found` | Missing compiler | Install build-essential |
| `undefined reference to GOMP` | Missing OpenMP | Install libgomp1 |
| `fatal error: Python.h` | Missing dev headers | Install python3-dev |
| `Permission denied` | Insufficient permissions | Use sudo or fix permissions |

### 3. Community Resources

- **GitHub Issues:** Check existing issues for similar problems
- **Stack Overflow:** Search for specific error messages
- **Package Documentation:** Check official installation guides

## ✅ Success Checklist

After successful installation, you should be able to:

- [ ] Run `python test_system.py` without errors
- [ ] Import all core modules: `from src.document_manager import DocumentManager`
- [ ] Process a PDF: `python src/cli.py process --file test.pdf`
- [ ] Search documents: `python src/cli.py search --query "test"`
- [ ] Run the demo: `python demo.py`

## 🎯 Next Steps After Installation

1. **Test with sample documents**
2. **Configure environment variables** in `.env`
3. **Explore the CLI interface**
4. **Try the interactive demo**
5. **Process your own PDFs**

---

**Remember:** The simple installation gives you 90% of IntelliDocs functionality with 0% compilation headaches! 🚀
