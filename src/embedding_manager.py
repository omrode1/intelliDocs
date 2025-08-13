from sentence_transformers import SentenceTransformer
from typing import List, Dict, Optional
import numpy as np
import logging
from config import Config

logger = logging.getLogger(__name__)

class EmbeddingManager:
    """Manages text embeddings using sentence-transformers"""
    
    def __init__(self, model_name: Optional[str] = None):
        """
        Initialize embedding manager
        
        Args:
            model_name: Name of the sentence transformer model to use
        """
        self.model_name = model_name or Config.EMBEDDING_MODEL
        self.model = None
        self._load_model()
    
    def _load_model(self):
        """Load the sentence transformer model"""
        try:
            logger.info(f"Loading embedding model: {self.model_name}")
            self.model = SentenceTransformer(self.model_name)
            
            # Test the model with a simple sentence
            test_embedding = self.model.encode("test")
            embedding_dim = len(test_embedding)
            
            logger.info(f"Model loaded successfully. Embedding dimension: {embedding_dim}")
            
        except Exception as e:
            logger.error(f"Failed to load embedding model {self.model_name}: {e}")
            raise
    
    def get_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for a single text
        
        Args:
            text: Text to embed
            
        Returns:
            List of float values representing the embedding
        """
        if not text.strip():
            logger.warning("Empty text provided for embedding")
            return []
        
        try:
            # Normalize text
            normalized_text = self._normalize_text(text)
            
            # Generate embedding
            embedding = self.model.encode(normalized_text)
            
            # Convert to list of floats
            return embedding.tolist()
            
        except Exception as e:
            logger.error(f"Failed to generate embedding: {e}")
            raise
    
    def get_embeddings_batch(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts (more efficient than individual calls)
        
        Args:
            texts: List of texts to embed
            
        Returns:
            List of embeddings
        """
        if not texts:
            return []
        
        try:
            # Filter out empty texts
            valid_texts = [text for text in texts if text.strip()]
            
            if not valid_texts:
                logger.warning("No valid texts provided for batch embedding")
                return []
            
            # Normalize texts
            normalized_texts = [self._normalize_text(text) for text in valid_texts]
            
            # Generate embeddings in batch
            embeddings = self.model.encode(normalized_texts)
            
            # Convert to list of lists
            return embeddings.tolist()
            
        except Exception as e:
            logger.error(f"Failed to generate batch embeddings: {e}")
            raise
    
    def get_embeddings_for_chunks(self, chunks: List[Dict[str, any]]) -> List[List[float]]:
        """
        Generate embeddings for document chunks
        
        Args:
            chunks: List of chunk dictionaries from TextChunker
            
        Returns:
            List of embeddings corresponding to each chunk
        """
        if not chunks:
            return []
        
        # Extract text from chunks
        texts = [chunk['text'] for chunk in chunks]
        
        # Generate embeddings
        return self.get_embeddings_batch(texts)
    
    def similarity(self, embedding1: List[float], embedding2: List[float]) -> float:
        """
        Calculate cosine similarity between two embeddings
        
        Args:
            embedding1: First embedding vector
            embedding2: Second embedding vector
            
        Returns:
            Similarity score between 0 and 1
        """
        try:
            # Convert to numpy arrays
            vec1 = np.array(embedding1)
            vec2 = np.array(embedding2)
            
            # Calculate cosine similarity
            dot_product = np.dot(vec1, vec2)
            norm1 = np.linalg.norm(vec1)
            norm2 = np.linalg.norm(vec2)
            
            if norm1 == 0 or norm2 == 0:
                return 0.0
            
            similarity = dot_product / (norm1 * norm2)
            return float(similarity)
            
        except Exception as e:
            logger.error(f"Failed to calculate similarity: {e}")
            return 0.0
    
    def find_most_similar(self, query_embedding: List[float], 
                          candidate_embeddings: List[List[float]], 
                          top_k: int = 5) -> List[Dict[str, any]]:
        """
        Find the most similar embeddings to a query
        
        Args:
            query_embedding: Query embedding
            candidate_embeddings: List of candidate embeddings
            top_k: Number of top results to return
            
        Returns:
            List of dictionaries with index and similarity score
        """
        if not candidate_embeddings:
            return []
        
        try:
            similarities = []
            
            for i, candidate in enumerate(candidate_embeddings):
                sim_score = self.similarity(query_embedding, candidate)
                similarities.append({
                    'index': i,
                    'similarity': sim_score
                })
            
            # Sort by similarity (descending)
            similarities.sort(key=lambda x: x['similarity'], reverse=True)
            
            # Return top_k results
            return similarities[:top_k]
            
        except Exception as e:
            logger.error(f"Failed to find most similar embeddings: {e}")
            return []
    
    def _normalize_text(self, text: str) -> str:
        """Normalize text for better embedding quality"""
        # Remove excessive whitespace
        text = ' '.join(text.split())
        
        # Truncate if too long (some models have token limits)
        max_length = 512  # Conservative limit
        if len(text) > max_length:
            text = text[:max_length] + "..."
        
        return text
    
    def get_model_info(self) -> Dict[str, any]:
        """Get information about the loaded model"""
        if not self.model:
            return {'error': 'Model not loaded'}
        
        try:
            # Get model info
            model_info = {
                'model_name': self.model_name,
                'max_seq_length': getattr(self.model, 'max_seq_length', 'Unknown'),
                'embedding_dimension': self.model.get_sentence_embedding_dimension()
            }
            
            # Test embedding to get actual dimension
            test_embedding = self.model.encode("test")
            model_info['actual_embedding_dimension'] = len(test_embedding)
            
            return model_info
            
        except Exception as e:
            logger.error(f"Failed to get model info: {e}")
            return {'error': str(e)}
