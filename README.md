# IntelliDocs - Intelligent Multi-Document Query & Analysis Agent

IntelliDocs is a powerful AI-powered system that enables professionals to extract, analyze, and compare information from large collections of unstructured PDF documents through a conversational interface. It eliminates the need for manual searching and cross-referencing by using advanced semantic understanding and vector search technologies.

## 🚀 Features

### Phase 1 - Core Retrieval Chatbot ✅
- **PDF Ingestion Pipeline**: Robust text extraction using PyPDF2, PyMuPDF, and Docling
- **Intelligent Chunking**: Configurable chunk sizes with smart overlap for optimal search
- **Semantic Embeddings**: Uses state-of-the-art sentence transformers for understanding document meaning
- **Vector Search**: ChromaDB-powered similarity search for context-aware retrieval
- **LLaMA Integration**: Ready for LLaMA 4 integration for advanced query understanding

### Planned Features
- **Phase 2**: Comparative analysis across multiple documents
- **Phase 3**: Table extraction, OCR, and hybrid search
- **Phase 4**: Enterprise deployment with multi-user support

## 🎯 Target Use Cases

- **Legal & Compliance**: Clause extraction and cross-document verification
- **Research & Academia**: Literature review automation and study comparison
- **Technical & Manufacturing**: Quick access to specifications, manuals, and SOPs
- **Policy & Government**: Navigating regulatory frameworks and amendments

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   PDF Input     │    │  Text Chunker   │    │  Embedding      │
│   (PyMuPDF/     │───▶│  (Configurable  │───▶│  Manager        │
│   PyPDF2)       │    │   chunk size)   │    │  (Sentence      │
└─────────────────┘    └─────────────────┘    │  Transformers)  │
                                              └─────────────────┘
                                                       │
                                                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Query Input   │    │  Vector Store   │    │  Document       │
│   (Natural      │◀───│  (ChromaDB)     │◀───│  Manager        │
│   Language)     │    │                 │    │  (Orchestrator) │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 📋 Requirements

- Python 3.8+
- 4GB+ RAM (for embedding models)
- 2GB+ disk space for ChromaDB storage

## 🛠️ Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd intelliDocs
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
cp env.example .env
# Edit .env with your configuration
```

### 5. Verify Installation
```bash
python test_system.py
```

## 🚀 Quick Start

### 1. Test the System
```bash
# Run the comprehensive test suite
python test_system.py

# Or run the interactive demo
python demo.py
```

### 2. Process Your First PDF
```bash
# Process a single PDF
python src/cli.py process --file your_document.pdf

# Process multiple PDFs
python src/cli.py process --files doc1.pdf doc2.pdf doc3.pdf
```

### 3. Search Your Documents
```bash
# Search with natural language
python src/cli.py search --query "What are the main requirements?"

# Get more results
python src/cli.py search --query "Explain the process" --results 10
```

### 4. Check System Status
```bash
# View collection statistics
python src/cli.py stats

# Get document information
python src/cli.py info --file document.pdf
```

## 📖 Usage Examples

### Basic Document Processing
```python
from src.document_manager import DocumentManager

# Initialize the system
doc_manager = DocumentManager()

# Process a PDF
result = doc_manager.process_document("contract.pdf")
print(f"Processed {result['total_chunks']} chunks")

# Search for information
results = doc_manager.search_documents("What are the payment terms?")
for result in results:
    print(f"Found: {result['document'][:100]}...")
```

### Advanced Search with Filtering
```python
# Search only in specific document types
legal_results = doc_manager.search_documents(
    "liability clauses",
    filter_metadata={'document_type': 'legal'}
)

# Search with custom result count
detailed_results = doc_manager.search_documents(
    "technical specifications",
    n_results=20
)
```

### Batch Processing
```python
# Process multiple documents
file_paths = ["doc1.pdf", "doc2.pdf", "doc3.pdf"]
results = doc_manager.process_multiple_documents(file_paths)

for result in results:
    if result['status'] == 'success':
        print(f"✓ {result['filename']}: {result['total_chunks']} chunks")
    else:
        print(f"✗ {result['filename']}: {result['error']}")
```

## ⚙️ Configuration

### Environment Variables (.env)
```bash
# LLaMA model path (for future use)
LLAMA_MODEL_PATH=/path/to/llama-2-7b-chat.gguf

# ChromaDB settings
CHROMA_PERSIST_DIRECTORY=./chroma_db

# Embedding model
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Chunking settings
CHUNK_SIZE=1000
CHUNK_OVERLAP=200

# Server settings
HOST=0.0.0.0
PORT=8000
```

### Chunking Strategy
- **Chunk Size**: Default 1000 characters (configurable)
- **Overlap**: Default 200 characters for context continuity
- **Smart Boundaries**: Breaks at sentence boundaries when possible

## 🔧 Development

### Project Structure
```
intelliDocs/
├── src/                    # Source code
│   ├── __init__.py
│   ├── config.py          # Configuration management
│   ├── pdf_processor.py   # PDF text extraction
│   ├── text_chunker.py    # Text chunking logic
│   ├── embedding_manager.py # Semantic embeddings
│   ├── vector_store.py    # ChromaDB integration
│   ├── document_manager.py # Main orchestrator
│   └── cli.py            # Command-line interface
├── requirements.txt       # Python dependencies
├── setup.py             # Installation script
├── test_system.py       # System test suite
├── demo.py              # Interactive demonstration
├── env.example          # Environment template
└── README.md            # This file
```

### Running Tests
```bash
# Run all tests
python test_system.py

# Run specific test modules
python -m pytest src/  # If pytest is installed
```

### Adding New Features
1. **PDF Processors**: Extend `PDFProcessor` class for new document types
2. **Chunking Strategies**: Implement new chunking logic in `TextChunker`
3. **Embedding Models**: Add support for new models in `EmbeddingManager`
4. **Vector Stores**: Extend `VectorStore` for different databases

## 🚧 Roadmap

### Phase 2 - Comparative Analysis Agent
- [ ] Multi-document comparison
- [ ] Side-by-side analysis
- [ ] Difference highlighting
- [ ] Citation tracking

### Phase 3 - Advanced Document Intelligence
- [ ] Table extraction and querying
- [ ] OCR for scanned documents
- [ ] Hybrid search (BM25 + vector)
- [ ] Context re-ranking

### Phase 4 - Enterprise Deployment
- [ ] Multi-user authentication
- [ ] Role-based access control
- [ ] Cloud deployment options
- [ ] GPU acceleration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

- **Issues**: Report bugs and feature requests on GitHub
- **Documentation**: Check this README and inline code comments
- **Testing**: Run `python test_system.py` to diagnose issues

## 🙏 Acknowledgments

- **Sentence Transformers**: For semantic embedding capabilities
- **ChromaDB**: For vector storage and similarity search
- **PyMuPDF/PyPDF2**: For robust PDF processing
- **Open Source Community**: For the amazing tools that make this possible

---

**IntelliDocs** - Making document intelligence accessible to everyone! 🚀
