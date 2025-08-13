#!/usr/bin/env python3
"""
IntelliDocs CLI - Command line interface for testing document processing
"""

import argparse
import logging
import sys
from pathlib import Path
from document_manager import DocumentManager
from config import Config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def main():
    parser = argparse.ArgumentParser(
        description="IntelliDocs - Intelligent Document Processing CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Process a single PDF
  python src/cli.py process --file document.pdf
  
  # Process multiple PDFs
  python src/cli.py process --files doc1.pdf doc2.pdf doc3.pdf
  
  # Search documents
  python src/cli.py search --query "What are the main requirements?"
  
  # Get collection statistics
  python src/cli.py stats
  
  # Reset collection
  python src/cli.py reset
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Process command
    process_parser = subparsers.add_parser('process', help='Process PDF documents')
    process_parser.add_argument('--file', help='Single PDF file to process')
    process_parser.add_argument('--files', nargs='+', help='Multiple PDF files to process')
    
    # Search command
    search_parser = subparsers.add_parser('search', help='Search documents')
    search_parser.add_argument('--query', required=True, help='Search query')
    search_parser.add_argument('--results', type=int, default=5, help='Number of results (default: 5)')
    
    # Stats command
    subparsers.add_parser('stats', help='Show collection statistics')
    
    # Reset command
    subparsers.add_parser('reset', help='Reset the document collection')
    
    # Info command
    info_parser = subparsers.add_parser('info', help='Get document information')
    info_parser.add_argument('--file', required=True, help='PDF file to get info for')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        # Initialize document manager
        doc_manager = DocumentManager()
        
        if args.command == 'process':
            if args.file:
                # Process single file
                result = doc_manager.process_document(args.file)
                print_result(result)
            elif args.files:
                # Process multiple files
                results = doc_manager.process_multiple_documents(args.files)
                for result in results:
                    print_result(result)
                    print("-" * 50)
            else:
                process_parser.error("Either --file or --files must be specified")
        
        elif args.command == 'search':
            results = doc_manager.search_documents(args.query, n_results=args.results)
            print_search_results(results, args.query)
        
        elif args.command == 'stats':
            stats = doc_manager.get_collection_stats()
            print_stats(stats)
        
        elif args.command == 'reset':
            confirm = input("Are you sure you want to reset the collection? This will delete all documents. (yes/no): ")
            if confirm.lower() == 'yes':
                success = doc_manager.reset_collection()
                if success:
                    print("✓ Collection reset successfully")
                else:
                    print("✗ Failed to reset collection")
            else:
                print("Reset cancelled")
        
        elif args.command == 'info':
            info = doc_manager.get_document_info(args.file)
            print_document_info(info)
        
        # Clean up
        doc_manager.close()
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        logging.error(f"CLI error: {e}")
        sys.exit(1)

def print_result(result):
    """Print processing result in a formatted way"""
    if result['status'] == 'success':
        print(f"✓ Successfully processed: {result['filename']}")
        print(f"  Pages: {result['total_pages']}")
        print(f"  Chunks: {result['total_chunks']}")
        print(f"  File size: {result['file_size']:,} bytes")
        print(f"  Method: {result['extraction_method']}")
        
        if 'chunking_stats' in result:
            stats = result['chunking_stats']
            print(f"  Average chunk size: {stats['average_chunk_length']:.0f} chars")
    else:
        print(f"✗ Failed to process: {result.get('file_path', 'Unknown')}")
        print(f"  Error: {result.get('error', 'Unknown error')}")

def print_search_results(results, query):
    """Print search results in a formatted way"""
    print(f"Search results for: '{query}'")
    print(f"Found {len(results)} results")
    print("=" * 60)
    
    for i, result in enumerate(results, 1):
        print(f"\n{i}. Similarity: {result['distance']:.4f}")
        print(f"   Document: {result['metadata'].get('document_filename', 'Unknown')}")
        print(f"   Page: {result['metadata'].get('page_number', 'Unknown')}")
        print(f"   Text preview: {result['document'][:200]}...")

def print_stats(stats):
    """Print collection statistics"""
    if 'error' in stats:
        print(f"Error getting stats: {stats['error']}")
        return
    
    print("Collection Statistics")
    print("=" * 30)
    print(f"Total documents: {stats.get('total_documents', 0)}")
    print(f"Collection name: {stats.get('collection_name', 'Unknown')}")
    print(f"Embedding model: {stats.get('embedding_model', 'Unknown')}")
    print(f"Chunk size: {stats.get('chunk_size', 'Unknown')}")
    print(f"Chunk overlap: {stats.get('chunk_overlap', 'Unknown')}")
    print(f"Persist directory: {stats.get('persist_directory', 'Unknown')}")
    
    if 'metadata_fields' in stats:
        print(f"Metadata fields: {', '.join(stats['metadata_fields'])}")

def print_document_info(info):
    """Print document information"""
    if 'error' in info:
        print(f"Error getting document info: {info['error']}")
        return
    
    print("Document Information")
    print("=" * 30)
    print(f"Filename: {info.get('filename', 'Unknown')}")
    print(f"File size: {info.get('file_size', 0):,} bytes")
    print(f"Total pages: {info.get('total_pages', 'Unknown')}")
    
    if 'title' in info and info['title']:
        print(f"Title: {info['title']}")
    if 'author' in info and info['author']:
        print(f"Author: {info['author']}")
    if 'subject' in info and info['subject']:
        print(f"Subject: {info['subject']}")

if __name__ == "__main__":
    main()
