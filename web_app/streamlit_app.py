import streamlit as st
import requests
import json
import pandas as pd
from pathlib import Path
import time
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="IntelliDocs - AI Document Intelligence",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .error-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .metric-card {
        background-color: #f8f9fa;
        border: 1px solid #dee2e6;
        border-radius: 10px;
        padding: 1.5rem;
        text-align: center;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# API configuration
API_BASE_URL = "http://localhost:8000"

def check_api_health():
    """Check if the API is running"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        return response.status_code == 200, response.json()
    except:
        return False, {}

def upload_document(file):
    """Upload a document to the API"""
    try:
        files = {"file": file}
        response = requests.post(f"{API_BASE_URL}/upload", files=files, timeout=30)
        return response.status_code == 200, response.json()
    except Exception as e:
        return False, {"error": str(e)}

def search_documents(query, n_results=5, filter_document=None, intelligent=False):
    """Search documents using the API"""
    try:
        params = {"query": query, "n_results": n_results, "intelligent": intelligent}
        if filter_document:
            params["filter_document"] = filter_document
        
        response = requests.get(f"{API_BASE_URL}/search", params=params, timeout=15)
        return response.status_code == 200, response.json()
    except Exception as e:
        return False, {"error": str(e)}

def get_documents():
    """Get list of documents from the API"""
    try:
        response = requests.get(f"{API_BASE_URL}/documents", timeout=10)
        return response.status_code == 200, response.json()
    except Exception as e:
        return False, {"error": str(e)}

def get_stats():
    """Get collection statistics from the API"""
    try:
        response = requests.get(f"{API_BASE_URL}/stats", timeout=10)
        return response.status_code == 200, response.json()
    except Exception as e:
        return False, {"error": str(e)}

def reset_collection():
    """Reset the document collection"""
    try:
        response = requests.post(f"{API_BASE_URL}/reset", timeout=10)
        return response.status_code == 200, response.json()
    except Exception as e:
        return False, {"error": str(e)}

# Main app
def main():
    # Header
    st.markdown('<h1 class="main-header">📚 IntelliDocs</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">AI-Powered Document Intelligence Platform</p>', unsafe_allow_html=True)
    
    # Check API health
    api_healthy, health_data = check_api_health()
    
    if not api_healthy:
        st.error("⚠️ API is not running. Please start the FastAPI server first:")
        st.code("cd web_app && python api.py")
        return
    
    # Sidebar
    st.sidebar.title("🔧 Navigation")
    page = st.sidebar.selectbox(
        "Choose a page:",
        ["🏠 Dashboard", "📤 Upload Documents", "🔍 Search Documents", "📊 Analytics", "⚙️ Settings"]
    )
    
    # Dashboard page
    if page == "🏠 Dashboard":
        show_dashboard(health_data)
    
    # Upload page
    elif page == "📤 Upload Documents":
        show_upload_page()
    
    # Search page
    elif page == "🔍 Search Documents":
        show_search_page()
    
    # Analytics page
    elif page == "📊 Analytics":
        show_analytics_page()
    
    # Settings page
    elif page == "⚙️ Settings":
        show_settings_page()

def show_dashboard(health_data):
    """Show the main dashboard"""
    st.markdown('<h2 class="sub-header">📊 System Overview</h2>', unsafe_allow_html=True)
    
    # Health status
    if health_data.get('status') == 'healthy':
        st.success("✅ System is healthy and running")
    else:
        st.error("❌ System health issues detected")
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h3>📄 Documents</h3>
            <h2>{health_data.get('total_documents', 0)}</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <h3>🔍 Chunks</h3>
            <h2>{health_data.get('collection_stats', {}).get('total_documents', 0)}</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <h3>🧠 Model</h3>
            <h2>384D</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <h3>⚡ Status</h3>
            <h2>Active</h2>
        </div>
        """, unsafe_allow_html=True)
    
    # Recent activity
    st.markdown('<h3>🕒 Recent Activity</h3>', unsafe_allow_html=True)
    
    # Get recent documents
    success, docs_data = get_documents()
    if success and docs_data.get('total_documents', 0) > 0:
        st.info(f"📚 {docs_data['total_documents']} documents processed in the system")
    else:
        st.info("📚 No documents processed yet. Upload your first document to get started!")
    
    # Quick actions
    st.markdown('<h3>🚀 Quick Actions</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📤 Upload Document", use_container_width=True):
            st.info("Use the sidebar to navigate to '📤 Upload Documents'")
    
    with col2:
        if st.button("🔍 Search Documents", use_container_width=True):
            st.info("Use the sidebar to navigate to '🔍 Search Documents'")

def show_upload_page():
    """Show the document upload page"""
    st.markdown('<h2 class="sub-header">📤 Upload Documents</h2>', unsafe_allow_html=True)
    
    # File uploader
    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=['pdf'],
        help="Upload a PDF document to process and add to the search index"
    )
    
    if uploaded_file is not None:
        # Show file info
        file_details = {
            "Filename": uploaded_file.name,
            "File size": f"{uploaded_file.size / 1024:.1f} KB",
            "File type": uploaded_file.type
        }
        
        st.json(file_details)
        
        # Upload button
        if st.button("🚀 Process Document", type="primary"):
            with st.spinner("Processing document... This may take a few minutes."):
                success, result = upload_document(uploaded_file)
                
                if success:
                    st.success(f"✅ Document processed successfully!")
                    
                    # Show processing results
                    if 'result' in result:
                        res = result['result']
                        st.markdown("### Processing Results")
                        
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Pages", res.get('total_pages', 0))
                        with col2:
                            st.metric("Chunks", res.get('total_chunks', 0))
                        with col3:
                            st.metric("File Size", f"{res.get('file_size', 0) / 1024:.1f} KB")
                        
                        # Show chunking stats
                        if 'chunking_stats' in res:
                            stats = res['chunking_stats']
                            st.markdown("### Chunking Statistics")
                            st.json(stats)
                else:
                    st.error(f"❌ Upload failed: {result.get('error', 'Unknown error')}")
    
    # Batch upload section
    st.markdown("---")
    st.markdown('<h3>📦 Batch Upload</h3>', unsafe_allow_html=True)
    
    uploaded_files = st.file_uploader(
        "Choose multiple PDF files",
        type=['pdf'],
        accept_multiple_files=True,
        help="Upload multiple PDF documents at once"
    )
    
    if uploaded_files and st.button("🚀 Process All Documents", type="primary"):
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i, file in enumerate(uploaded_files):
            status_text.text(f"Processing {file.name}...")
            success, result = upload_document(file)
            
            if success:
                st.success(f"✅ {file.name} processed successfully")
            else:
                st.error(f"❌ {file.name} failed: {result.get('error', 'Unknown error')}")
            
            progress_bar.progress((i + 1) / len(uploaded_files))
        
        status_text.text("✅ All documents processed!")
        st.balloons()

def show_search_page():
    """Show the document search page"""
    st.markdown('<h2 class="sub-header">🔍 Search Documents</h2>', unsafe_allow_html=True)
    
    # Search interface
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        # Initialize session state for search query
        if 'search_query' not in st.session_state:
            st.session_state.search_query = ""
        
        query = st.text_input(
            "🔍 Enter your search query",
            value=st.session_state.search_query,
            placeholder="e.g., What is the median salary? What are the key findings?",
            help="Ask questions in natural language about your documents"
        )
        
        # Update session state
        st.session_state.search_query = query
    
    with col2:
        n_results = st.number_input("Results", min_value=1, max_value=20, value=5)
    
    with col3:
        intelligent_search = st.checkbox("🤖 LLaMA Analysis", value=True, help="Use LLaMA 3 for intelligent analysis")
    
    # Document filter
    success, docs_data = get_documents()
    if success and docs_data.get('total_documents', 0) > 0:
        document_names = ["All Documents"] + [f"📄 {docs_data['total_documents']} documents"]
        filter_doc = st.selectbox("Filter by document:", document_names)
        filter_document = None if filter_doc == "All Documents" else filter_doc
    else:
        filter_document = None
    
    # Search button
    if st.button("🔍 Search", type="primary", use_container_width=True) and query:
        with st.spinner("Searching documents..."):
            success, results = search_documents(query, n_results, filter_document, intelligent_search)
            
            if success:
                st.success(f"✅ Found {results.get('total_results', 0)} results")
                
                # Display results
                for i, result in enumerate(results.get('results', []), 1):
                    with st.expander(f"Result {i}: {result.get('metadata', {}).get('document_filename', 'Unknown')} (Page {result.get('metadata', {}).get('page_number', 'Unknown')})"):
                        st.markdown(f"**Similarity Score:** {result.get('distance', 0):.4f}")
                        st.markdown(f"**Document:** {result.get('metadata', {}).get('document_filename', 'Unknown')}")
                        st.markdown(f"**Page:** {result.get('metadata', {}).get('page_number', 'Unknown')}")
                        st.markdown("**Content:**")
                        st.text(result.get('document', 'No content'))
            else:
                st.error(f"❌ Search failed: {results.get('error', 'Unknown error')}")
    
    # Search examples
    st.markdown("---")
    st.markdown('<h3>💡 Search Examples</h3>', unsafe_allow_html=True)
    
    examples = [
        "What is the median salary of Om Rode?",
        "What is Om Rode's gross pay each month?",
        "What are the key findings?",
        "Show me technical specifications",
        "What are the payment terms?"
    ]
    
    cols = st.columns(len(examples))
    for i, example in enumerate(examples):
        with cols[i]:
            if st.button(example, use_container_width=True):
                st.session_state.search_query = example
                # Update the query input with the example
                st.rerun()

def show_analytics_page():
    """Show the analytics page"""
    st.markdown('<h2 class="sub-header">📊 Analytics & Insights</h2>', unsafe_allow_html=True)
    
    # Get statistics
    success, stats_data = get_stats()
    
    if success:
        stats = stats_data.get('stats', {})
        
        # Document overview
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 📈 Document Overview")
            
            # Create a simple chart
            if stats.get('total_documents', 0) > 0:
                fig = go.Figure(data=[
                    go.Bar(x=['Documents', 'Chunks'], 
                           y=[1, stats.get('total_documents', 0)],
                           marker_color=['#1f77b4', '#ff7f0e'])
                ])
                fig.update_layout(title="Document vs Chunks", height=300)
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("### 📊 Collection Statistics")
            st.json(stats)
        
        # Metadata analysis
        if 'metadata_fields' in stats:
            st.markdown("### 🔍 Metadata Fields")
            fields = stats['metadata_fields']
            st.write(f"Available metadata fields: {', '.join(fields)}")
        
        # Performance metrics
        st.markdown("### ⚡ Performance Metrics")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Documents", stats.get('total_documents', 0))
        with col2:
            st.metric("Chunk Size", f"{stats.get('chunk_size', 0)} chars")
        with col3:
            st.metric("Chunk Overlap", f"{stats.get('chunk_overlap', 0)} chars")
    
    else:
        st.error(f"❌ Failed to load analytics: {stats_data.get('error', 'Unknown error')}")

def show_settings_page():
    """Show the settings page"""
    st.markdown('<h2 class="sub-header">⚙️ System Settings</h2>', unsafe_allow_html=True)
    
    # Collection management
    st.markdown("### 🗂️ Collection Management")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔄 Reset Collection", type="secondary", use_container_width=True):
            st.warning("⚠️ This will delete ALL documents and chunks!")
            if st.button("🗑️ Confirm Reset", type="primary"):
                with st.spinner("Resetting collection..."):
                    success, result = reset_collection()
                    if success:
                        st.success("✅ Collection reset successfully")
                        st.rerun()
                    else:
                        st.error(f"❌ Reset failed: {result.get('error', 'Unknown error')}")
    
    with col2:
        if st.button("📊 Refresh Stats", use_container_width=True):
            st.rerun()
    
    # System information
    st.markdown("### ℹ️ System Information")
    
    # Check API health
    api_healthy, health_data = check_api_health()
    
    if api_healthy:
        st.success("✅ API is running and healthy")
        
        # Show API info
        st.json({
            "API Status": "Healthy",
            "Total Documents": health_data.get('total_documents', 0),
            "Collection Name": health_data.get('collection_stats', {}).get('collection_name', 'Unknown'),
            "Embedding Model": health_data.get('collection_stats', {}).get('embedding_model', 'Unknown')
        })
    else:
        st.error("❌ API is not responding")
    
    # Configuration
    st.markdown("### ⚙️ Configuration")
    
    # These would be editable in a real application
    config = {
        "Chunk Size": "1000 characters",
        "Chunk Overlap": "200 characters",
        "Embedding Model": "sentence-transformers/all-MiniLM-L6-v2",
        "Vector Store": "ChromaDB",
        "API Port": "8000"
    }
    
    st.json(config)

if __name__ == "__main__":
    main()
