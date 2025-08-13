import chromadb
from chromadb.config import Settings
from typing import List, Dict, Optional, Tuple
import logging
from config import Config

logger = logging.getLogger(__name__)

class VectorStore:
    """Manages document storage and retrieval using ChromaDB"""
    
    def __init__(self, collection_name: str = "intellidocs"):
        """
        Initialize vector store with ChromaDB
        
        Args:
            collection_name: Name of the collection to store documents
        """
        self.collection_name = collection_name
        self.client = None
        self.collection = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize ChromaDB client and collection"""
        try:
            # Initialize ChromaDB client with persistent storage
            self.client = chromadb.PersistentClient(
                path=Config.CHROMA_PERSIST_DIRECTORY,
                settings=Settings(
                    anonymized_telemetry=False,
                    allow_reset=True
                )
            )
            
            # Get or create collection
            self.collection = self.client.get_or_create_collection(
                name=self.collection_name,
                metadata={
                    "description": "IntelliDocs document collection for semantic search",
                    "chunk_size": Config.CHUNK_SIZE,
                    "chunk_overlap": Config.CHUNK_OVERLAP
                }
            )
            
            logger.info(f"Vector store initialized with collection: {self.collection_name}")
            
        except Exception as e:
            logger.error(f"Failed to initialize vector store: {e}")
            raise
    
    def add_documents(self, chunks: List[Dict[str, any]], embeddings: List[List[float]]) -> bool:
        """
        Add document chunks to the vector store
        
        Args:
            chunks: List of chunk dictionaries from TextChunker
            embeddings: List of embedding vectors for each chunk
            
        Returns:
            True if successful, False otherwise
        """
        if not chunks or not embeddings:
            logger.warning("No chunks or embeddings provided")
            return False
        
        if len(chunks) != len(embeddings):
            logger.error(f"Mismatch between chunks ({len(chunks)}) and embeddings ({len(embeddings)})")
            return False
        
        try:
            # Prepare data for ChromaDB
            ids = [chunk['chunk_id'] for chunk in chunks]
            texts = [chunk['text'] for chunk in chunks]
            
            # Extract metadata for each chunk
            metadatas = []
            for chunk in chunks:
                metadata = {k: v for k, v in chunk.items() if k not in ['text', 'chunk_id']}
                # Ensure all metadata values are strings for ChromaDB compatibility
                metadata = {k: str(v) if v is not None else "" for k, v in metadata.items()}
                metadatas.append(metadata)
            
            # Add to collection
            self.collection.add(
                ids=ids,
                embeddings=embeddings,
                documents=texts,
                metadatas=metadatas
            )
            
            logger.info(f"Successfully added {len(chunks)} chunks to vector store")
            return True
            
        except Exception as e:
            logger.error(f"Failed to add documents to vector store: {e}")
            return False
    
    def search(self, query_embedding: List[float], n_results: int = 5, 
               filter_metadata: Optional[Dict[str, any]] = None) -> List[Dict[str, any]]:
        """
        Search for similar documents using vector similarity
        
        Args:
            query_embedding: Query vector
            n_results: Number of results to return
            filter_metadata: Optional metadata filters
            
        Returns:
            List of search results with documents and metadata
        """
        try:
            # Build where clause for metadata filtering
            where_clause = None
            if filter_metadata:
                where_clause = {}
                for key, value in filter_metadata.items():
                    where_clause[key] = str(value)
            
            # Perform search
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results,
                where=where_clause,
                include=['documents', 'metadatas', 'distances']
            )
            
            # Format results
            formatted_results = []
            if results['documents'] and results['documents'][0]:
                for i in range(len(results['documents'][0])):
                    result = {
                        'document': results['documents'][0][i],
                        'metadata': results['metadatas'][0][i] if results['metadatas'] else {},
                        'distance': results['distances'][0][i] if results['distances'] else 0.0,
                        'rank': i + 1
                    }
                    formatted_results.append(result)
            
            return formatted_results
            
        except Exception as e:
            logger.error(f"Search failed: {e}")
            return []
    
    def get_collection_stats(self) -> Dict[str, any]:
        """Get statistics about the collection"""
        try:
            count = self.collection.count()
            
            # Get sample documents to analyze metadata
            sample_results = self.collection.get(limit=min(100, count))
            
            # Analyze metadata fields
            metadata_fields = set()
            if sample_results['metadatas']:
                for metadata in sample_results['metadatas']:
                    metadata_fields.update(metadata.keys())
            
            return {
                'total_documents': count,
                'collection_name': self.collection_name,
                'metadata_fields': list(metadata_fields),
                'persist_directory': Config.CHROMA_PERSIST_DIRECTORY
            }
            
        except Exception as e:
            logger.error(f"Failed to get collection stats: {e}")
            return {}
    
    def delete_documents(self, document_filename: str) -> bool:
        """
        Delete all chunks for a specific document
        
        Args:
            document_filename: Name of the document to delete
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Find all chunks for this document
            results = self.collection.get(
                where={"document_filename": document_filename}
            )
            
            if results['ids']:
                # Delete the chunks
                self.collection.delete(ids=results['ids'])
                logger.info(f"Deleted {len(results['ids'])} chunks for document: {document_filename}")
                return True
            else:
                logger.info(f"No chunks found for document: {document_filename}")
                return True
                
        except Exception as e:
            logger.error(f"Failed to delete documents: {e}")
            return False
    
    def reset_collection(self) -> bool:
        """Reset the entire collection (use with caution)"""
        try:
            self.client.delete_collection(self.collection_name)
            self._initialize_client()
            logger.info(f"Collection {self.collection_name} has been reset")
            return True
        except Exception as e:
            logger.error(f"Failed to reset collection: {e}")
            return False
    
    def close(self):
        """Close the vector store connection"""
        if hasattr(self.client, 'close'):
            self.client.close()
            logger.info("Vector store connection closed")
        else:
            logger.info("Vector store connection closed (no close method)")
