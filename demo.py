#!/usr/bin/env python3
"""
IntelliDocs Demo Script
Demonstrates the core functionality of the document processing system
"""

import logging
from pathlib import Path
from src.document_manager import DocumentManager

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def demo_basic_functionality():
    """Demonstrate basic document processing and search functionality"""
    print("🚀 IntelliDocs Demo - Basic Functionality")
    print("=" * 60)
    
    # Initialize document manager
    print("Initializing document manager...")
    doc_manager = DocumentManager("demo_collection")
    
    try:
        # Show initial stats
        print("\n📊 Initial Collection Statistics:")
        stats = doc_manager.get_collection_stats()
        print(f"  Total documents: {stats.get('total_documents', 0)}")
        print(f"  Embedding model: {stats.get('embedding_model', 'Unknown')}")
        
        # Create a sample text file for demonstration
        print("\n📝 Creating sample document for demonstration...")
        sample_text = """
        IntelliDocs is an intelligent document analysis system that uses advanced AI techniques
        to process and understand PDF documents. The system combines multiple technologies:
        
        1. PDF Processing: Uses PyMuPDF and PyPDF2 for robust text extraction
        2. Text Chunking: Intelligent chunking with configurable overlap for optimal search
        3. Semantic Embeddings: Uses sentence-transformers for understanding document meaning
        4. Vector Search: ChromaDB for fast similarity-based document retrieval
        
        The system is designed to handle various document types including:
        - Legal documents and contracts
        - Research papers and academic literature
        - Technical specifications and manuals
        - Policy documents and regulations
        
        Key features include:
        - Natural language querying
        - Cross-document comparison
        - High-accuracy retrieval
        - Extensible architecture for specialized tools
        
        This demonstration shows how IntelliDocs can process documents and answer questions
        using semantic understanding rather than simple keyword matching.
        """
        
        # Write sample text to a file
        sample_file = Path("sample_document.txt")
        with open(sample_file, "w") as f:
            f.write(sample_text)
        
        print(f"  Sample document created: {sample_file}")
        
        # Process the sample document
        print("\n🔄 Processing sample document...")
        result = doc_manager.process_document(str(sample_file))
        
        if result['status'] == 'success':
            print(f"  ✓ Document processed successfully!")
            print(f"    Chunks created: {result['total_chunks']}")
            print(f"    File size: {result['file_size']:,} bytes")
        else:
            print(f"  ✗ Document processing failed: {result.get('error', 'Unknown error')}")
            return
        
        # Show updated stats
        print("\n📊 Updated Collection Statistics:")
        stats = doc_manager.get_collection_stats()
        print(f"  Total documents: {stats.get('total_documents', 0)}")
        
        # Demonstrate search functionality
        print("\n🔍 Testing Search Functionality:")
        
        test_queries = [
            "What technologies does IntelliDocs use?",
            "What types of documents can it handle?",
            "How does the chunking system work?",
            "What are the key features?"
        ]
        
        for query in test_queries:
            print(f"\n  Query: '{query}'")
            results = doc_manager.search_documents(query, n_results=3)
            
            if results:
                print(f"    Found {len(results)} relevant results:")
                for i, result in enumerate(results[:2], 1):  # Show top 2 results
                    similarity = result['distance']
                    preview = result['document'][:100] + "..." if len(result['document']) > 100 else result['document']
                    print(f"      {i}. Similarity: {similarity:.4f} | {preview}")
            else:
                print("    No results found")
        
        # Clean up
        print("\n🧹 Cleaning up...")
        sample_file.unlink()  # Delete sample file
        doc_manager.reset_collection()  # Reset demo collection
        
        print("  ✓ Demo completed successfully!")
        
    except Exception as e:
        print(f"  ✗ Demo failed: {e}")
        logging.error(f"Demo error: {e}")
    
    finally:
        doc_manager.close()

def demo_advanced_features():
    """Demonstrate advanced features like metadata filtering and similarity search"""
    print("\n🚀 IntelliDocs Demo - Advanced Features")
    print("=" * 60)
    
    # Initialize document manager
    doc_manager = DocumentManager("advanced_demo")
    
    try:
        # Create multiple sample documents with different metadata
        print("Creating multiple sample documents...")
        
        documents = [
            {
                'filename': 'legal_document.txt',
                'content': 'This is a legal contract discussing terms and conditions for software licensing.',
                'category': 'legal',
                'author': 'Legal Team'
            },
            {
                'filename': 'technical_spec.txt',
                'content': 'Technical specifications for the new API endpoints and database schema.',
                'category': 'technical',
                'author': 'Engineering Team'
            },
            {
                'filename': 'policy_document.txt',
                'content': 'Company policy regarding data privacy and security compliance requirements.',
                'category': 'policy',
                'author': 'Compliance Team'
            }
        ]
        
        # Process each document
        for doc_info in documents:
            doc_path = Path(doc_info['filename'])
            with open(doc_path, 'w') as f:
                f.write(doc_info['content'])
            
            result = doc_manager.process_document(str(doc_path))
            if result['status'] == 'success':
                print(f"  ✓ Processed: {doc_info['filename']}")
            else:
                print(f"  ✗ Failed: {doc_info['filename']}")
            
            # Clean up file
            doc_path.unlink()
        
        # Demonstrate metadata filtering
        print("\n🔍 Testing Metadata Filtering:")
        
        # Search in legal documents only
        print("  Searching in legal documents only:")
        legal_results = doc_manager.search_documents(
            "terms and conditions",
            filter_metadata={'category': 'legal'}
        )
        print(f"    Found {len(legal_results)} legal document results")
        
        # Search in technical documents only
        print("  Searching in technical documents only:")
        tech_results = doc_manager.search_documents(
            "API endpoints",
            filter_metadata={'category': 'technical'}
        )
        print(f"    Found {len(tech_results)} technical document results")
        
        # Demonstrate similarity search
        print("\n🔍 Testing Similarity Search:")
        
        # Get embeddings for comparison
        from src.embedding_manager import EmbeddingManager
        embedding_manager = EmbeddingManager()
        
        query1 = "software licensing terms"
        query2 = "data privacy policy"
        
        emb1 = embedding_manager.get_embedding(query1)
        emb2 = embedding_manager.get_embedding(query2)
        
        similarity = embedding_manager.similarity(emb1, emb2)
        print(f"  Similarity between '{query1}' and '{query2}': {similarity:.4f}")
        
        # Clean up
        print("\n🧹 Cleaning up...")
        doc_manager.reset_collection()
        print("  ✓ Advanced demo completed!")
        
    except Exception as e:
        print(f"  ✗ Advanced demo failed: {e}")
        logging.error(f"Advanced demo error: {e}")
    
    finally:
        doc_manager.close()

def main():
    """Run the demo"""
    print("🎯 Welcome to IntelliDocs!")
    print("This demo will show you the core capabilities of the system.")
    print()
    
    try:
        # Run basic demo
        demo_basic_functionality()
        
        # Run advanced demo
        demo_advanced_features()
        
        print("\n🎉 Demo completed successfully!")
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Copy env.example to .env and configure your settings")
        print("3. Test with real PDF documents using: python src/cli.py")
        print("4. Explore the code in the src/ directory")
        
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user")
    except Exception as e:
        print(f"\n\nDemo failed with error: {e}")
        logging.error(f"Main demo error: {e}")

if __name__ == "__main__":
    main()
