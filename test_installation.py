#!/usr/bin/env python3
"""
Test script to verify all dependencies are working correctly
"""

def test_imports():
    """Test if all required packages can be imported."""
    print("Testing package imports...")
    
    try:
        import PyPDF2
        print("✓ PyPDF2 imported successfully")
    except ImportError as e:
        print(f"✗ PyPDF2 import failed: {e}")
        return False
    
    try:
        import pandas as pd
        print("✓ pandas imported successfully")
    except ImportError as e:
        print(f"✗ pandas import failed: {e}")
        return False
    
    try:
        import openpyxl
        print("✓ openpyxl imported successfully")
    except ImportError as e:
        print(f"✗ openpyxl import failed: {e}")
        return False
    
    try:
        import smtplib
        import email
        print("✓ Email libraries imported successfully")
    except ImportError as e:
        print(f"✗ Email libraries import failed: {e}")
        return False
    
    return True

def test_email_database():
    """Test loading the email database."""
    print("\nTesting email database loading...")
    
    try:
        import pandas as pd
        df = pd.read_csv("sample_student_emails.csv")
        print(f"✓ Email database loaded successfully")
        print(f"  Found {len(df)} students:")
        for _, row in df.iterrows():
            print(f"    - {row['name']}: {row['email']}")
        return True
    except Exception as e:
        print(f"✗ Email database loading failed: {e}")
        return False

def test_marks_system():
    """Test the marks email system class."""
    print("\nTesting MarksEmailSystem class...")
    
    try:
        from marks_email_system import MarksEmailSystem
        system = MarksEmailSystem()
        print("✓ MarksEmailSystem class imported and initialized successfully")
        
        # Test email database loading
        email_dict = system.load_email_database("sample_student_emails.csv")
        print(f"✓ Email database loaded: {len(email_dict)} entries")
        
        return True
    except Exception as e:
        print(f"✗ MarksEmailSystem test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("=" * 60)
    print("TESTING STUDENT MARKS EMAIL SYSTEM INSTALLATION")
    print("=" * 60)
    
    all_passed = True
    
    # Test imports
    if not test_imports():
        all_passed = False
    
    # Test email database
    if not test_email_database():
        all_passed = False
    
    # Test main system
    if not test_marks_system():
        all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("🎉 ALL TESTS PASSED! The system is ready to use.")
        print("\nNext steps:")
        print("1. Place your PDF file with marks in this directory")
        print("2. Update email_config.json with your email credentials")
        print("3. Run: python marks_email_system.py your_marks.pdf sample_student_emails.csv")
    else:
        print("❌ SOME TESTS FAILED. Please check the errors above.")
    print("=" * 60)

if __name__ == "__main__":
    main()
