#!/usr/bin/env python3
"""
Test script for IntelliDocs system components
"""

import logging
import sys
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def test_imports():
    """Test that all modules can be imported"""
    print("Testing module imports...")
    
    try:
        from src.config import Config
        print("✓ Config module imported successfully")
        
        from src.pdf_processor import PDFProcessor
        print("✓ PDFProcessor module imported successfully")
        
        from src.text_chunker import TextChunker
        print("✓ TextChunker module imported successfully")
        
        from src.embedding_manager import EmbeddingManager
        print("✓ EmbeddingManager module imported successfully")
        
        from src.vector_store import VectorStore
        print("✓ VectorStore module imported successfully")
        
        from src.document_manager import DocumentManager
        print("✓ DocumentManager module imported successfully")
        
        return True
        
    except ImportError as e:
        print(f"✗ Import failed: {e}")
        return False

def test_config():
    """Test configuration loading"""
    print("\nTesting configuration...")
    
    try:
        from src.config import Config
        
        # Test directory creation
        Config.ensure_directories()
        print("✓ Directories created successfully")
        
        # Test config values
        print(f"  Chunk size: {Config.CHUNK_SIZE}")
        print(f"  Chunk overlap: {Config.CHUNK_OVERLAP}")
        print(f"  ChromaDB path: {Config.CHROMA_PERSIST_DIRECTORY}")
        print(f"  Embedding model: {Config.EMBEDDING_MODEL}")
        
        return True
        
    except Exception as e:
        print(f"✗ Configuration test failed: {e}")
        return False

def test_pdf_processor():
    """Test PDF processor initialization"""
    print("\nTesting PDF processor...")
    
    try:
        from src.pdf_processor import PDFProcessor
        
        processor = PDFProcessor()
        print("✓ PDFProcessor initialized successfully")
        print(f"  Supported extensions: {processor.supported_extensions}")
        
        return True
        
    except Exception as e:
        print(f"✗ PDF processor test failed: {e}")
        return False

def test_text_chunker():
    """Test text chunker"""
    print("\nTesting text chunker...")
    
    try:
        from src.text_chunker import TextChunker
        
        chunker = TextChunker(chunk_size=500, chunk_overlap=100)
        print("✓ TextChunker initialized successfully")
        print(f"  Chunk size: {chunker.chunk_size}")
        print(f"  Chunk overlap: {chunker.chunk_overlap}")
        
        # Test chunking
        test_text = "This is a test document. " * 50  # Create a long text
        chunks = chunker.chunk_text(test_text)
        print(f"  Test chunking: {len(chunks)} chunks created")
        
        if chunks:
            stats = chunker.get_chunking_stats(chunks)
            print(f"  Average chunk length: {stats['average_chunk_length']:.0f} chars")
        
        return True
        
    except Exception as e:
        print(f"✗ Text chunker test failed: {e}")
        return False

def test_embedding_manager():
    """Test embedding manager"""
    print("\nTesting embedding manager...")
    
    try:
        from src.embedding_manager import EmbeddingManager
        
        # This might take a while as it downloads the model
        print("  Loading embedding model (this may take a few minutes)...")
        embedding_manager = EmbeddingManager()
        print("✓ EmbeddingManager initialized successfully")
        
        # Test embedding generation
        test_text = "This is a test sentence for embedding."
        embedding = embedding_manager.get_embedding(test_text)
        print(f"  Test embedding generated: {len(embedding)} dimensions")
        
        # Test batch embedding
        test_texts = ["First sentence.", "Second sentence.", "Third sentence."]
        embeddings = embedding_manager.get_embeddings_batch(test_texts)
        print(f"  Batch embeddings generated: {len(embeddings)} embeddings")
        
        # Test similarity
        if len(embeddings) >= 2:
            similarity = embedding_manager.similarity(embeddings[0], embeddings[1])
            print(f"  Similarity test: {similarity:.4f}")
        
        return True
        
    except Exception as e:
        print(f"✗ Embedding manager test failed: {e}")
        print(f"  This might be due to missing dependencies or compilation issues")
        return False

def test_vector_store():
    """Test vector store"""
    print("\nTesting vector store...")
    
    try:
        from src.vector_store import VectorStore
        
        vector_store = VectorStore("test_collection")
        print("✓ VectorStore initialized successfully")
        
        # Test collection stats
        stats = vector_store.get_collection_stats()
        print(f"  Collection stats: {stats.get('total_documents', 0)} documents")
        
        # Clean up test collection
        vector_store.reset_collection()
        print("  Test collection reset")
        
        # Close vector store (handle gracefully)
        try:
            vector_store.close()
        except Exception as e:
            print(f"  Warning: Could not close vector store: {e}")
        
        return True
        
    except Exception as e:
        print(f"✗ Vector store test failed: {e}")
        return False

def test_document_manager():
    """Test document manager"""
    print("\nTesting document manager...")
    
    try:
        from src.document_manager import DocumentManager
        
        doc_manager = DocumentManager("test_collection")
        print("✓ DocumentManager initialized successfully")
        
        # Test collection stats
        stats = doc_manager.get_collection_stats()
        print(f"  Collection stats: {stats.get('total_documents', 0)} documents")
        
        # Clean up
        doc_manager.reset_collection()
        
        # Close document manager (handle gracefully)
        try:
            doc_manager.close()
        except Exception as e:
            print(f"  Warning: Could not close document manager: {e}")
        
        print("  Test collection cleaned up")
        
        return True
        
    except Exception as e:
        print(f"✗ Document manager test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("IntelliDocs System Test")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_config,
        test_pdf_processor,
        test_text_chunker,
        test_embedding_manager,
        test_vector_store,
        test_document_manager
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"✗ Test {test.__name__} crashed: {e}")
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The system is ready to use.")
        return 0
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
