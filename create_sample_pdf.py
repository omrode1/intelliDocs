#!/usr/bin/env python3
"""
Create a sample PDF for testing IntelliDocs
"""

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import inch

def create_sample_pdf():
    """Create a sample PDF with various content types"""
    
    # Create the PDF document
    doc = SimpleDocTemplate("sample_document.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Create custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        spaceAfter=30,
        alignment=1  # Center alignment
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=12,
        spaceBefore=20
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=6,
        leading=14
    )
    
    # Content for the PDF
    content = []
    
    # Title
    content.append(Paragraph("IntelliDocs Sample Document", title_style))
    content.append(Spacer(1, 20))
    
    # Introduction
    content.append(Paragraph("Introduction", heading_style))
    content.append(Paragraph(
        "This is a sample document created to test the IntelliDocs system. "
        "It contains various types of content including technical specifications, "
        "legal clauses, and policy information to demonstrate the system's "
        "capabilities across different document types.", body_style
    ))
    
    # Technical Section
    content.append(Paragraph("Technical Specifications", heading_style))
    content.append(Paragraph(
        "The IntelliDocs system requires the following technical specifications: "
        "Python 3.8 or higher, minimum 4GB RAM, and 2GB disk space for storage. "
        "The system uses ChromaDB for vector storage and sentence-transformers "
        "for semantic embeddings.", body_style
    ))
    
    content.append(Paragraph(
        "Performance metrics include: document processing speed of 10-50 pages "
        "per minute depending on complexity, search response time under 2 seconds "
        "for most queries, and support for documents up to 100MB in size.", body_style
    ))
    
    # Legal Section
    content.append(Paragraph("Legal and Compliance", heading_style))
    content.append(Paragraph(
        "This document contains confidential information and is subject to "
        "non-disclosure agreements. All intellectual property rights are "
        "reserved by the IntelliDocs development team.", body_style
    ))
    
    content.append(Paragraph(
        "Usage of this system must comply with local data protection regulations "
        "including GDPR, CCPA, and other applicable privacy laws. Users are "
        "responsible for ensuring proper data handling and retention policies.", body_style
    ))
    
    # Policy Section
    content.append(Paragraph("System Policies", heading_style))
    content.append(Paragraph(
        "Access to the IntelliDocs system is restricted to authorized personnel only. "
        "All document processing activities are logged for audit purposes. "
        "Users must not upload sensitive or classified information without proper clearance.", body_style
    ))
    
    content.append(Paragraph(
        "Data retention policies require that all processed documents be stored "
        "for a minimum of 30 days and maximum of 7 years, depending on document type "
        "and regulatory requirements.", body_style
    ))
    
    # Features Section
    content.append(Paragraph("Key Features", heading_style))
    content.append(Paragraph(
        "1. Intelligent PDF Processing: Supports multiple PDF libraries for robust text extraction", body_style
    ))
    content.append(Paragraph(
        "2. Semantic Search: Uses AI-powered embeddings for understanding document meaning", body_style
    ))
    content.append(Paragraph(
        "3. Configurable Chunking: Smart text segmentation with customizable overlap", body_style
    ))
    content.append(Paragraph(
        "4. Vector Storage: ChromaDB integration for fast similarity search", body_style
    ))
    content.append(Paragraph(
        "5. Metadata Management: Comprehensive tracking of document properties and processing history", body_style
    ))
    
    # Conclusion
    content.append(Paragraph("Conclusion", heading_style))
    content.append(Paragraph(
        "This sample document demonstrates the variety of content types that "
        "IntelliDocs can process and analyze. The system is designed to handle "
        "complex documents with mixed content types while maintaining high accuracy "
        "in information retrieval and semantic understanding.", body_style
    ))
    
    content.append(Paragraph(
        "For more information about IntelliDocs capabilities and usage, please "
        "refer to the system documentation and user guides.", body_style
    ))
    
    # Build the PDF
    doc.build(content)
    print("✅ Sample PDF created: sample_document.pdf")

if __name__ == "__main__":
    try:
        create_sample_pdf()
    except ImportError:
        print("❌ ReportLab not installed. Installing...")
        import subprocess
        subprocess.run(["pip", "install", "reportlab"])
        print("✅ ReportLab installed. Creating PDF...")
        create_sample_pdf()
    except Exception as e:
        print(f"❌ Error creating PDF: {e}")
