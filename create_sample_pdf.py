#!/usr/bin/env python3
"""
Create a sample PDF file with student marks for testing
"""

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import os

def create_sample_marks_pdf(filename="sample_marks.pdf"):
    """Create a sample PDF with student marks."""
    
    # Sample data matching your email database
    students_data = [
        {"name": "jayachandran s", "mark": 85},
        {"name": "kabitha devi rp", "mark": 92},
        # Add some extra students for testing
        {"name": "John Doe", "mark": 78},
        {"name": "Jane Smith", "mark": 88}
    ]
    
    # Create PDF
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Student Marks Report")
    c.drawString(50, height - 70, "=" * 30)
    
    # Add marks in different formats to test parsing
    y_position = height - 120
    
    c.setFont("Helvetica", 12)
    c.drawString(50, y_position, "Format 1: Name: Student, Mark: Score")
    y_position -= 30
    
    for student in students_data[:2]:  # First 2 students
        text = f"Name: {student['name']}, Mark: {student['mark']}"
        c.drawString(70, y_position, text)
        y_position -= 20
    
    y_position -= 20
    c.drawString(50, y_position, "Format 2: Student - Score")
    y_position -= 30
    
    for student in students_data[2:]:  # Remaining students
        text = f"{student['name']} - {student['mark']}"
        c.drawString(70, y_position, text)
        y_position -= 20
    
    # Save the PDF
    c.save()
    print(f"Sample PDF created: {filename}")
    return filename

def create_simple_text_pdf():
    """Create a simple text-based 'PDF' for testing without reportlab."""
    filename = "sample_marks.txt"
    
    content = """Student Marks Report
====================

Name: jayachandran s, Mark: 85
Name: kabitha devi rp, Mark: 92

Alternative Format:
John Doe - 78
Jane Smith - 88

Tabular Format:
Student Name        Mark
jayachandran s      85
kabitha devi rp     92
"""
    
    with open(filename, 'w') as f:
        f.write(content)
    
    print(f"Sample text file created: {filename}")
    return filename

if __name__ == "__main__":
    print("Creating sample marks file...")
    
    try:
        # Try to create a real PDF
        import reportlab
        pdf_file = create_sample_marks_pdf()
        print(f"✓ Created PDF file: {pdf_file}")
    except ImportError:
        print("reportlab not installed, creating text file instead...")
        txt_file = create_simple_text_pdf()
        print(f"✓ Created text file: {txt_file}")
        print("Note: You can test the parsing logic with this text file")
        print("For a real PDF, install reportlab: pip install reportlab")
