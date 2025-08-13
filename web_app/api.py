from fastapi import FastAPI, File, UploadFile, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import List, Dict, Optional
import uvicorn
import logging
from pathlib import Path
import shutil
import os

# Import IntelliDocs components
import sys
sys.path.append(str(Path(__file__).parent.parent / "src"))

from document_manager import DocumentManager
from config import Config

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="IntelliDocs API",
    description="AI-powered document processing and search API",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize document manager
doc_manager = DocumentManager("web_collection")

# Ensure upload directory exists
UPLOAD_DIR = Path("web_uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "IntelliDocs API is running!", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        stats = doc_manager.get_collection_stats()
        return {
            "status": "healthy",
            "collection_stats": stats,
            "total_documents": stats.get('total_documents', 0)
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {"status": "unhealthy", "error": str(e)}

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """Upload and process a document"""
    try:
        # Validate file type
        if not file.filename.lower().endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are supported")
        
        # Save file temporarily
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Process document
        logger.info(f"Processing uploaded document: {file.filename}")
        result = doc_manager.process_document(str(file_path))
        
        # Clean up temporary file
        os.remove(file_path)
        
        if result['status'] == 'success':
            return {
                "success": True,
                "message": f"Document '{file.filename}' processed successfully",
                "result": result
            }
        else:
            raise HTTPException(status_code=500, detail=result.get('error', 'Processing failed'))
            
    except Exception as e:
        logger.error(f"Upload failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/search")
async def search_documents(
    query: str = Query(..., description="Search query"),
    n_results: int = Query(5, description="Number of results to return"),
    filter_document: Optional[str] = Query(None, description="Filter by document filename"),
    intelligent: bool = Query(False, description="Use intelligent search with LLaMA analysis")
):
    """Search documents using natural language query"""
    try:
        # Build filter metadata if document filter is specified
        filter_metadata = None
        if filter_document:
            filter_metadata = {"document_filename": filter_document}
        
        if intelligent:
            # Use intelligent search with LLaMA
            results = doc_manager.intelligent_search(query, n_results=n_results, filter_metadata=filter_metadata)
            return {
                "success": True,
                "query": query,
                "intelligent": True,
                "llm_analysis": results.get('llm_analysis', {}),
                "search_results": results.get('search_results', []),
                "total_results": results.get('total_results', 0)
            }
        else:
            # Perform regular search
            results = doc_manager.search_documents(query, n_results=n_results, filter_metadata=filter_metadata)
            return {
                "success": True,
                "query": query,
                "intelligent": False,
                "results": results,
                "total_results": len(results)
            }
        
    except Exception as e:
        logger.error(f"Search failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/documents")
async def list_documents():
    """Get list of all processed documents"""
    try:
        stats = doc_manager.get_collection_stats()
        
        # Get sample documents to extract metadata
        if stats.get('total_documents', 0) > 0:
            # This is a simplified approach - in production you'd want a proper document registry
            return {
                "success": True,
                "total_documents": stats.get('total_documents', 0),
                "collection_info": stats
            }
        else:
            return {
                "success": True,
                "total_documents": 0,
                "documents": []
            }
            
    except Exception as e:
        logger.error(f"Failed to list documents: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/documents/{filename}")
async def delete_document(filename: str):
    """Delete a document and all its chunks"""
    try:
        success = doc_manager.delete_document(filename)
        if success:
            return {
                "success": True,
                "message": f"Document '{filename}' deleted successfully"
            }
        else:
            raise HTTPException(status_code=500, detail="Failed to delete document")
            
    except Exception as e:
        logger.error(f"Delete failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/reset")
async def reset_collection():
    """Reset the entire document collection"""
    try:
        success = doc_manager.reset_collection()
        if success:
            return {
                "success": True,
                "message": "Collection reset successfully"
            }
        else:
            raise HTTPException(status_code=500, detail="Failed to reset collection")
            
    except Exception as e:
        logger.error(f"Reset failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/stats")
async def get_stats():
    """Get collection statistics"""
    try:
        stats = doc_manager.get_collection_stats()
        return {
            "success": True,
            "stats": stats
        }
        
    except Exception as e:
        logger.error(f"Stats failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
