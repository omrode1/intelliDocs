import os
import logging
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from pdf_processor import PDFProcessor
from text_chunker import TextChunker
from embedding_manager import EmbeddingManager
from vector_store import VectorStore
from config import Config

logger = logging.getLogger(__name__)

class DocumentManager:
    """Main orchestrator for document processing and management"""
    
    def __init__(self, collection_name: str = "intellidocs"):
        """
        Initialize document manager with all components
        
        Args:
            collection_name: Name of the vector store collection
        """
        # Ensure directories exist
        Config.ensure_directories()
        
        # Initialize components
        self.pdf_processor = PDFProcessor()
        self.chunker = TextChunker()
        self.embedding_manager = EmbeddingManager()
        self.vector_store = VectorStore(collection_name)
        
        logger.info("Document manager initialized successfully")
    
    def process_document(self, file_path: str) -> Dict[str, any]:
        """
        Process a single PDF document end-to-end
        
        Args:
            file_path: Path to the PDF file
            
        Returns:
            Dictionary with processing results and statistics
        """
        try:
            logger.info(f"Processing document: {file_path}")
            
            # Step 1: Extract text from PDF
            logger.info("Extracting text from PDF...")
            document_data = self.pdf_processor.extract_text(file_path)
            
            # Step 2: Chunk the text
            logger.info("Chunking text...")
            chunks = self.chunker.chunk_document(document_data)
            
            if not chunks:
                raise ValueError("No chunks generated from document")
            
            # Step 3: Generate embeddings
            logger.info("Generating embeddings...")
            embeddings = self.embedding_manager.get_embeddings_for_chunks(chunks)
            
            if len(embeddings) != len(chunks):
                raise ValueError(f"Mismatch between chunks ({len(chunks)}) and embeddings ({len(embeddings)})")
            
            # Step 4: Store in vector database
            logger.info("Storing in vector database...")
            success = self.vector_store.add_documents(chunks, embeddings)
            
            if not success:
                raise RuntimeError("Failed to store documents in vector database")
            
            # Get chunking statistics
            chunk_stats = self.chunker.get_chunking_stats(chunks)
            
            # Prepare results
            results = {
                'status': 'success',
                'file_path': file_path,
                'filename': document_data['metadata']['filename'],
                'total_pages': document_data['total_pages'],
                'total_chunks': len(chunks),
                'file_size': document_data['file_size'],
                'extraction_method': document_data['method'],
                'chunking_stats': chunk_stats,
                'embedding_model': self.embedding_manager.model_name,
                'vector_store_collection': self.vector_store.collection_name
            }
            
            logger.info(f"Successfully processed {file_path}: {len(chunks)} chunks created")
            return results
            
        except Exception as e:
            logger.error(f"Failed to process document {file_path}: {e}")
            return {
                'status': 'error',
                'file_path': file_path,
                'error': str(e)
            }
    
    def process_multiple_documents(self, file_paths: List[str]) -> List[Dict[str, any]]:
        """
        Process multiple PDF documents
        
        Args:
            file_paths: List of PDF file paths
            
        Returns:
            List of processing results for each document
        """
        results = []
        
        for file_path in file_paths:
            try:
                result = self.process_document(file_path)
                results.append(result)
            except Exception as e:
                logger.error(f"Failed to process {file_path}: {e}")
                results.append({
                    'status': 'error',
                    'file_path': file_path,
                    'error': str(e)
                })
        
        return results
    
    def search_documents(self, query: str, n_results: int = 5, 
                        filter_metadata: Optional[Dict[str, any]] = None) -> List[Dict[str, any]]:
        """
        Search documents using natural language query
        
        Args:
            query: Natural language search query
            n_results: Number of results to return
            filter_metadata: Optional metadata filters
            
        Returns:
            List of search results with documents and metadata
        """
        try:
            # Generate embedding for the query
            query_embedding = self.embedding_manager.get_embedding(query)
            
            # Search vector store
            search_results = self.vector_store.search(
                query_embedding, 
                n_results=n_results,
                filter_metadata=filter_metadata
            )
            
            # Add query information to results
            for result in search_results:
                result['query'] = query
                result['query_embedding_dimension'] = len(query_embedding)
            
            logger.info(f"Search completed for query: '{query}' - {len(search_results)} results")
            return search_results
            
        except Exception as e:
            logger.error(f"Search failed for query '{query}': {e}")
            return []
    
    def get_document_info(self, file_path: str) -> Dict[str, any]:
        """Get basic information about a document without processing it"""
        try:
            return self.pdf_processor.get_document_info(file_path)
        except Exception as e:
            logger.error(f"Failed to get document info for {file_path}: {e}")
            return {'error': str(e)}
    
    def delete_document(self, filename: str) -> bool:
        """
        Delete a document and all its chunks from the vector store
        
        Args:
            filename: Name of the document to delete
            
        Returns:
            True if successful, False otherwise
        """
        try:
            success = self.vector_store.delete_documents(filename)
            if success:
                logger.info(f"Successfully deleted document: {filename}")
            return success
        except Exception as e:
            logger.error(f"Failed to delete document {filename}: {e}")
            return False
    
    def get_collection_stats(self) -> Dict[str, any]:
        """Get statistics about the document collection"""
        try:
            stats = self.vector_store.get_collection_stats()
            stats['embedding_model'] = self.embedding_manager.model_name
            stats['chunk_size'] = self.chunker.chunk_size
            stats['chunk_overlap'] = self.chunker.chunk_overlap
            return stats
        except Exception as e:
            logger.error(f"Failed to get collection stats: {e}")
            return {'error': str(e)}
    
    def reset_collection(self) -> bool:
        """Reset the entire document collection (use with caution)"""
        try:
            success = self.vector_store.reset_collection()
            if success:
                logger.info("Document collection has been reset")
            return success
        except Exception as e:
            logger.error(f"Failed to reset collection: {e}")
            return False
    
    def close(self):
        """Clean up resources"""
        try:
            self.vector_store.close()
            logger.info("Document manager closed successfully")
        except Exception as e:
            logging.error(f"Error closing document manager: {e}")
