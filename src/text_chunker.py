import re
import time
import random
from typing import List, Dict, Optional
from config import Config

class TextChunker:
    """Handles text chunking for optimal vector search performance"""
    
    def __init__(self, chunk_size: Optional[int] = None, chunk_overlap: Optional[int] = None):
        """
        Initialize chunker with configurable parameters
        
        Args:
            chunk_size: Maximum size of each chunk in characters
            chunk_overlap: Overlap between consecutive chunks in characters
        """
        self.chunk_size = chunk_size or Config.CHUNK_SIZE
        self.chunk_overlap = chunk_overlap or Config.CHUNK_OVERLAP
        
        # Ensure overlap is not larger than chunk size
        if self.chunk_overlap >= self.chunk_size:
            self.chunk_overlap = self.chunk_size // 4
    
    def chunk_text(self, text: str, metadata: Optional[Dict] = None) -> List[Dict[str, any]]:
        """
        Split text into overlapping chunks
        
        Args:
            text: Text to chunk
            metadata: Optional metadata to attach to each chunk
            
        Returns:
            List of chunk dictionaries with text and metadata
        """
        if not text.strip():
            return []
        
        # Clean and normalize text
        text = self._clean_text(text)
        
        chunks = []
        start = 0
        
        while start < len(text):
            # Calculate end position for this chunk
            end = start + self.chunk_size
            
            # If this is not the last chunk, try to break at a sentence boundary
            if end < len(text):
                # Look for sentence endings within the last 100 characters of the chunk
                search_start = max(start, end - 100)
                search_text = text[search_start:end]
                
                # Find the last sentence boundary
                sentence_end = self._find_last_sentence_boundary(search_text)
                if sentence_end > 0:
                    end = search_start + sentence_end
            
            # Extract the chunk
            chunk_text = text[start:end].strip()
            
            if chunk_text:
                # Create unique chunk ID with document info and timestamp
                doc_name = metadata.get('document_filename', 'unknown') if metadata else 'unknown'
                doc_name_clean = doc_name.replace('.pdf', '').replace('.txt', '')[:10]  # Limit length
                timestamp = int(time.time() * 1000) % 10000  # Last 4 digits of timestamp
                random_suffix = random.randint(1000, 9999)
                chunk_data = {
                    'text': chunk_text,
                    'start_char': start,
                    'end_char': end,
                    'length': len(chunk_text),
                    'chunk_id': f"{doc_name_clean}_chunk_{len(chunks):04d}_{timestamp}_{random_suffix}"
                }
                
                # Add metadata if provided
                if metadata:
                    chunk_data.update(metadata)
                
                chunks.append(chunk_data)
            
            # Move to next chunk with overlap
            start = end - self.chunk_overlap
            
            # Prevent infinite loop
            if start >= len(text):
                break
        
        return chunks
    
    def chunk_document(self, document_data: Dict[str, any]) -> List[Dict[str, any]]:
        """
        Chunk a complete document with page-level metadata
        
        Args:
            document_data: Output from PDFProcessor.extract_text()
            
        Returns:
            List of chunks with document and page metadata
        """
        chunks = []
        
        # If document has page-level text, chunk each page separately
        if 'pages' in document_data and document_data['pages']:
            for page_info in document_data['pages']:
                page_num = page_info['page_number']
                
                # Get page text (assuming pages are stored separately)
                # For now, we'll use the full text and add page markers
                page_chunks = self.chunk_text(
                    document_data['text'],
                    {
                        'document_filename': document_data['metadata']['filename'],
                        'document_path': document_data['metadata']['path'],
                        'page_number': page_num,
                        'total_pages': document_data['total_pages'],
                        'extraction_method': document_data['method'],
                        'file_size': document_data['file_size']
                    }
                )
                
                # Add page-specific metadata to each chunk
                for chunk in page_chunks:
                    chunk['page_number'] = page_num
                
                chunks.extend(page_chunks)
        else:
            # Fallback: chunk the entire text
            chunks = self.chunk_text(
                document_data['text'],
                {
                    'document_filename': document_data['metadata']['filename'],
                    'document_path': document_data['metadata']['path'],
                    'total_pages': document_data.get('total_pages', 1),
                    'extraction_method': document_data['method'],
                    'file_size': document_data['file_size']
                }
            )
        
        return chunks
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize text for better chunking"""
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove excessive newlines
        text = re.sub(r'\n\s*\n', '\n\n', text)
        
        # Normalize spaces around punctuation
        text = re.sub(r'\s+([.,!?;:])', r'\1', text)
        
        return text.strip()
    
    def _find_last_sentence_boundary(self, text: str) -> int:
        """Find the last sentence boundary in the given text"""
        # Look for sentence endings (., !, ?) followed by whitespace
        sentence_patterns = [
            r'[.!?]\s+',  # Standard sentence endings
            r'[.!?]\n+',  # Sentence endings followed by newlines
            r'[.!?]$'     # Sentence ending at end of text
        ]
        
        last_boundary = -1
        
        for pattern in sentence_patterns:
            matches = list(re.finditer(pattern, text))
            if matches:
                last_match = matches[-1]
                boundary_pos = last_match.end()
                if boundary_pos > last_boundary:
                    last_boundary = boundary_pos
        
        return last_boundary
    
    def get_chunking_stats(self, chunks: List[Dict[str, any]]) -> Dict[str, any]:
        """Get statistics about the chunking process"""
        if not chunks:
            return {}
        
        chunk_lengths = [chunk['length'] for chunk in chunks]
        
        return {
            'total_chunks': len(chunks),
            'total_characters': sum(chunk_lengths),
            'average_chunk_length': sum(chunk_lengths) / len(chunks),
            'min_chunk_length': min(chunk_lengths),
            'max_chunk_length': max(chunk_lengths),
            'chunk_size': self.chunk_size,
            'chunk_overlap': self.chunk_overlap
        }
