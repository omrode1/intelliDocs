import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for IntelliDocs"""
    
    # LLaMA model settings
    LLAMA_MODEL_PATH = os.getenv("LLAMA_MODEL_PATH", "/path/to/llama-2-7b-chat.gguf")
    
    # ChromaDB settings
    CHROMA_PERSIST_DIRECTORY = os.getenv("CHROMA_PERSIST_DIRECTORY", "./chroma_db")
    
    # Embedding model
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
    
    # Chunking settings
    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1000"))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "200"))
    
    # Server settings
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", "8000"))
    
    # Ensure ChromaDB directory exists
    @classmethod
    def ensure_directories(cls):
        """Ensure necessary directories exist"""
        Path(cls.CHROMA_PERSIST_DIRECTORY).mkdir(parents=True, exist_ok=True)
        Path("uploads").mkdir(exist_ok=True)
        Path("temp").mkdir(exist_ok=True)
