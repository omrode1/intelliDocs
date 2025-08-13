# IntelliDocs Web Application

A beautiful, modern web interface for IntelliDocs powered by FastAPI and Streamlit.

## 🚀 Features

- **📤 Document Upload**: Drag & drop PDF uploads with batch processing
- **🔍 Real-time Search**: Natural language search with instant results
- **📊 Analytics Dashboard**: System overview and document statistics
- **⚙️ Settings Management**: Collection management and system configuration
- **📱 Responsive Design**: Works on desktop, tablet, and mobile

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Streamlit     │    │   FastAPI       │    │   IntelliDocs   │
│   Frontend      │◄──►│   Backend       │◄──►│   Core Engine   │
│   (Port 8501)   │    │   (Port 8000)   │    │   (ChromaDB)    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🛠️ Installation

### 1. Install Dependencies
```bash
# Activate your virtual environment
source venv/bin/activate

# Install web app dependencies
pip install streamlit fastapi uvicorn python-multipart aiofiles plotly
```

### 2. Start the Web Application
```bash
# Option 1: Use the startup script (recommended)
python web_app/start_web_app.py

# Option 2: Start services manually
# Terminal 1 - Start FastAPI backend
cd web_app && python api.py

# Terminal 2 - Start Streamlit frontend
cd web_app && streamlit run streamlit_app.py
```

## 🌐 Access Points

- **Frontend**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Interactive API**: http://localhost:8000/redoc

## 📱 Usage

### Dashboard
- System health monitoring
- Document and chunk statistics
- Quick action buttons

### Upload Documents
- Single PDF upload with processing
- Batch upload for multiple documents
- Real-time progress tracking
- Processing results and statistics

### Search Documents
- Natural language queries
- Configurable result count
- Document filtering
- Search examples and suggestions

### Analytics
- Document overview charts
- Collection statistics
- Metadata field analysis
- Performance metrics

### Settings
- Collection management
- System information
- Configuration overview
- Reset functionality

## 🔧 API Endpoints

### Document Management
- `POST /upload` - Upload and process PDF documents
- `GET /documents` - List all processed documents
- `DELETE /documents/{filename}` - Delete a specific document
- `POST /reset` - Reset the entire collection

### Search & Analytics
- `GET /search` - Search documents with natural language
- `GET /stats` - Get collection statistics
- `GET /health` - System health check

## 🎨 Customization

### Styling
The app uses custom CSS for a modern, professional look. Modify the CSS in `streamlit_app.py` to change:
- Colors and themes
- Layout and spacing
- Typography and fonts
- Component styling

### Configuration
- API base URL in `streamlit_app.py`
- Server ports in `start_web_app.py`
- Upload directory in `api.py`

## 🚨 Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Check what's using the ports
   lsof -i :8000  # FastAPI
   lsof -i :8501  # Streamlit
   ```

2. **API Connection Failed**
   - Ensure FastAPI server is running
   - Check firewall settings
   - Verify API_BASE_URL in streamlit_app.py

3. **Upload Failures**
   - Check file size limits
   - Verify PDF file format
   - Check disk space

### Debug Mode
```bash
# Start with debug logging
cd web_app
uvicorn api:app --reload --log-level debug
```

## 🔒 Security Notes

- **CORS**: Currently allows all origins (restrict in production)
- **File Uploads**: Only PDF files are accepted
- **Authentication**: No authentication implemented (add for production)

## 🚀 Production Deployment

### Docker (Recommended)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000 8501
CMD ["python", "start_web_app.py"]
```

### Environment Variables
```bash
# Production settings
export INTELLIDOCS_ENV=production
export INTELLIDOCS_HOST=0.0.0.0
export INTELLIDOCS_PORT=8000
export STREAMLIT_PORT=8501
```

## 📈 Performance

- **Upload**: 10-50 pages/minute depending on complexity
- **Search**: <2 seconds for most queries
- **Memory**: ~4GB RAM for embedding models
- **Storage**: ~2GB for ChromaDB and models

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

---

**IntelliDocs Web App** - Making document intelligence accessible through a beautiful interface! 🚀
