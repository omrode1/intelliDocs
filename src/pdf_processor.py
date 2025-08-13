import logging
from pathlib import Path
from typing import List, Dict, Optional

try:
    import fitz  # PyMuPDF
    PYMUPDF_AVAILABLE = True
except ImportError:
    try:
        import PyMuPDF as fitz
        PYMUPDF_AVAILABLE = True
    except ImportError:
        PYMUPDF_AVAILABLE = False
        logging.warning("PyMuPDF not available, will use PyPDF2 only")

import PyPDF2

logger = logging.getLogger(__name__)

class PDFProcessor:
    """Handles PDF document processing with multiple fallback methods"""
    
    def __init__(self):
        self.supported_extensions = {'.pdf'}
    
    def extract_text(self, file_path: str) -> Dict[str, any]:
        """
        Extract text from PDF using multiple methods for robustness
        
        Args:
            file_path: Path to the PDF file
            
        Returns:
            Dictionary containing text, metadata, and processing info
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"PDF file not found: {file_path}")
        
        if file_path.suffix.lower() not in self.supported_extensions:
            raise ValueError(f"Unsupported file type: {file_path.suffix}")
        
        # Try PyMuPDF first if available (better text extraction)
        if PYMUPDF_AVAILABLE:
            try:
                return self._extract_with_pymupdf(file_path)
            except Exception as e:
                logger.warning(f"PyMuPDF failed for {file_path}: {e}")
        
        # Fallback to PyPDF2
        try:
            return self._extract_with_pypdf2(file_path)
        except Exception as e2:
            logger.error(f"PyPDF2 also failed for {file_path}: {e2}")
            raise RuntimeError(f"Failed to extract text from {file_path} with all methods")
    
    def _extract_with_pymupdf(self, file_path: Path) -> Dict[str, any]:
        """Extract text using PyMuPDF (fitz)"""
        doc = fitz.open(file_path)
        
        text_content = []
        page_info = []
        
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text = page.get_text()
            text_content.append(text)
            
            page_info.append({
                'page_number': page_num + 1,
                'text_length': len(text),
                'bbox': page.rect
            })
        
        doc.close()
        
        return {
            'text': '\n'.join(text_content),
            'pages': page_info,
            'total_pages': len(doc),
            'method': 'pymupdf',
            'file_size': file_path.stat().st_size,
            'metadata': {
                'filename': file_path.name,
                'path': str(file_path)
            }
        }
    
    def _extract_with_pypdf2(self, file_path: Path) -> Dict[str, any]:
        """Extract text using PyPDF2 as fallback"""
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            
            text_content = []
            page_info = []
            
            for page_num, page in enumerate(reader.pages):
                text = page.extract_text()
                text_content.append(text)
                
                page_info.append({
                    'page_number': page_num + 1,
                    'text_length': len(text),
                    'bbox': page.mediabox
                })
            
            metadata = reader.metadata
            
            return {
                'text': '\n'.join(text_content),
                'pages': page_info,
                'total_pages': len(reader.pages),
                'method': 'pypdf2',
                'file_size': file_path.stat().st_size,
                'metadata': {
                    'filename': file_path.name,
                    'path': str(file_path),
                    'pdf_metadata': metadata
                }
            }
    
    def get_document_info(self, file_path: str) -> Dict[str, any]:
        """Get basic document information without full text extraction"""
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"PDF file not found: {file_path}")
        
        # Try PyMuPDF first if available
        if PYMUPDF_AVAILABLE:
            try:
                doc = fitz.open(file_path)
                info = {
                    'filename': file_path.name,
                    'file_size': file_path.stat().st_size,
                    'total_pages': len(doc),
                    'creation_date': doc.metadata.get('creationDate'),
                    'modification_date': doc.metadata.get('modDate'),
                    'title': doc.metadata.get('title'),
                    'author': doc.metadata.get('author'),
                    'subject': doc.metadata.get('subject')
                }
                doc.close()
                return info
            except Exception as e:
                logger.warning(f"Could not get metadata with PyMuPDF: {e}")
        
        # Fallback to basic file info
        try:
            # Use PyPDF2 for basic info
            with open(file_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                info = {
                    'filename': file_path.name,
                    'file_size': file_path.stat().st_size,
                    'total_pages': len(reader.pages),
                    'method': 'pypdf2_fallback'
                }
                return info
        except Exception as e:
            logger.warning(f"Could not get metadata with PyPDF2: {e}")
            return {
                'filename': file_path.name,
                'file_size': file_path.stat().st_size,
                'error': str(e)
            }
