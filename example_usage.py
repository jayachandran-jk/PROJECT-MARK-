#!/usr/bin/env python3
"""
Example usage of the Student Marks Email Distribution System
"""

from marks_email_system import MarksEmailSystem
import logging

def example_usage():
    """Demonstrate how to use the marks email system."""
    
    # Set up logging to see what's happening
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    
    print("Student Marks Email Distribution System - Example Usage")
    print("=" * 60)
    
    # Initialize the system
    system = MarksEmailSystem("email_config.json")
    
    # Example 1: Extract marks from PDF only
    print("\n1. Extracting marks from PDF...")
    try:
        # Replace 'your_marks.pdf' with your actual PDF file
        pdf_file = "your_marks.pdf"  # Update this path
        students_data = system.extract_marks_from_pdf(pdf_file)
        
        print(f"Found {len(students_data)} students:")
        for student in students_data[:5]:  # Show first 5
            print(f"  - {student['name']}: {student['mark']}")
        
    except FileNotFoundError:
        print("  PDF file not found. Please update the pdf_file path.")
    except Exception as e:
        print(f"  Error: {e}")
    
    # Example 2: Load email database
    print("\n2. Loading email database...")
    try:
        email_file = "sample_student_emails.csv"  # Using the sample file we created
        email_dict = system.load_email_database(email_file)
        
        print(f"Loaded {len(email_dict)} email addresses:")
        for name, email in list(email_dict.items())[:3]:  # Show first 3
            print(f"  - {name}: {email}")
        
    except Exception as e:
        print(f"  Error: {e}")
    
    # Example 3: Complete process (preview mode)
    print("\n3. Running complete process (preview mode)...")
    try:
        pdf_file = "your_marks.pdf"  # Update this path
        email_file = "sample_student_emails.csv"
        
        # This will run the complete process but won't send emails
        system.run_complete_process(pdf_file, email_file, send_emails=False)
        
    except FileNotFoundError:
        print("  Files not found. Please update the file paths.")
    except Exception as e:
        print(f"  Error: {e}")
    
    print("\n" + "=" * 60)
    print("Example completed!")
    print("\nTo use with your own files:")
    print("1. Update the PDF file path in this script")
    print("2. Create your student email CSV/Excel file")
    print("3. Configure your email settings in email_config.json")
    print("4. Run: python marks_email_system.py your_marks.pdf your_emails.csv")

def create_sample_pdf_data():
    """Create a sample text file showing expected PDF format."""
    sample_content = """
Student Marks Report
====================

Name: John Doe, Mark: 85
Name: Jane Smith, Mark: 92
Name: Michael Johnson, Mark: 78
Name: Sarah Wilson, Mark: 88
Name: David Brown, Mark: 76

Alternative Format:
John Doe - 85
Jane Smith - 92
Michael Johnson - 78

Tabular Format:
Student Name        Mark
John Doe           85
Jane Smith         92
Michael Johnson    78
    """
    
    with open("New.pdf", "w") as f:
        f.write(sample_content)
    
    print("Created sample_pdf_format.txt showing expected PDF formats")

if __name__ == "__main__":
    # Run the example
    example_usage()
    
    # Create sample format file
    print("\n" + "=" * 60)
    create_sample_pdf_data()
