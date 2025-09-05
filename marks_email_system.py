#!/usr/bin/env python3
"""
Student Marks Email Distribution System
Extracts marks from PDF, matches with email addresses, and sends personalized emails.
"""

import PyPDF2
import pandas as pd
import smtplib
import re
import json
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from typing import Dict, List, Tuple, Optional
from pathlib import Path
import getpass

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class MarksEmailSystem:
    def __init__(self, config_file: str = "email_config.json"):
        """Initialize the marks email system."""
        self.config_file = config_file
        self.email_config = self.load_email_config()
        self.students_data = []
        
    def load_email_config(self) -> Dict:
        """Load email configuration from file or create default."""
        config_path = Path(self.config_file)
        
        if config_path.exists():
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # Create default config
            default_config = {
                "smtp_server": "smtp.gmail.com",
                "smtp_port": 587,
                "sender_email": "",
                "sender_password": "",
                "email_subject": "Your Exam Results",
                "email_template": """
Dear {student_name},

I hope this email finds you well. Please find your exam results below:

{marks_details}

If you have any questions about your results, please don't hesitate to contact me.

Best regards,
[Your Name]
[Your Title]
                """.strip()
            }
            
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(default_config, f, indent=4, ensure_ascii=False)
            
            logger.info(f"Created default config file: {config_path}")
            logger.info("Please update the config file with your email credentials.")
            return default_config
    
    def extract_marks_from_pdf(self, pdf_path: str) -> List[Dict]:
        """Extract student names and marks from PDF file."""
        logger.info(f"Extracting marks from PDF: {pdf_path}")
        
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                
                # Extract text from all pages
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
                
            # Parse the extracted text to find student data
            students_data = self.parse_marks_text(text)
            logger.info(f"Extracted data for {len(students_data)} students")
            return students_data
            
        except Exception as e:
            logger.error(f"Error extracting PDF: {str(e)}")
            raise
    
    def parse_marks_text(self, text: str) -> List[Dict]:
        """Parse extracted text to find student names and marks."""
        students = []
        lines = text.split('\n')

        # Common patterns for student data
        # Pattern 1: "Name: John Doe, Mark: 85"
        pattern1 = re.compile(r'(?:Name|Student):\s*([A-Za-z\s]+),?\s*(?:Mark|Score|Grade):\s*(\d+(?:\.\d+)?)', re.IGNORECASE)

        # Pattern 2: "John Doe - 85" or "John Doe: 85"
        pattern2 = re.compile(r'([A-Za-z\s]{2,30})\s*[-:]\s*(\d+(?:\.\d+)?)')

        # Pattern 3: Tabular format detection
        pattern3 = re.compile(r'([A-Za-z\s]{2,30})\s+(\d+(?:\.\d+)?)\s*$')

        # Pattern 4: Tabular format with register numbers and multiple marks
        # Format: "Student Name Register_Number Mark1 Mark2 Mark3"
        pattern4 = re.compile(r'([A-Za-z\s]{2,40})\s+(\d{7})\s+(\d+)\s+(\d+)\s+(\d+)')

        for line in lines:
            line = line.strip()
            if not line or 'Student Name' in line or 'Register' in line:
                continue

            # Try tabular format with register numbers first (most specific)
            match4 = pattern4.search(line)
            if match4:
                name = match4.group(1).strip()
                register_num = match4.group(2)
                asp_mark = int(match4.group(3))
                ai_mark = int(match4.group(4))
                cse_mark = int(match4.group(5))

                # Calculate average or use specific subject
                avg_mark = round((asp_mark + ai_mark + cse_mark) / 3, 1)

                # Validate name
                if len(name.split()) >= 2 and name.replace(' ', '').isalpha():
                    students.append({
                        'name': name,
                        'register_number': register_num,
                        'asp_mark': asp_mark,
                        'ai_mark': ai_mark,
                        'cse_mark': cse_mark,
                        'average_mark': avg_mark,
                        'mark': avg_mark,  # For compatibility
                        'email': None  # To be filled later
                    })
                continue

            # Try other patterns
            match = pattern1.search(line) or pattern2.search(line) or pattern3.search(line)

            if match:
                name = match.group(1).strip()
                mark = float(match.group(2))

                # Validate name (should contain at least first and last name)
                if len(name.split()) >= 2 and name.replace(' ', '').isalpha():
                    students.append({
                        'name': name,
                        'mark': mark,
                        'email': None  # To be filled later
                    })

        return students
    
    def load_email_database(self, email_file: str) -> Dict[str, str]:
        """Load student email addresses from CSV or Excel file."""
        logger.info(f"Loading email database from: {email_file}")
        
        try:
            file_path = Path(email_file)
            
            if file_path.suffix.lower() == '.csv':
                df = pd.read_csv(email_file)
            elif file_path.suffix.lower() in ['.xlsx', '.xls']:
                df = pd.read_excel(email_file)
            else:
                raise ValueError("Email file must be CSV or Excel format")
            
            # Assume columns are 'name' and 'email' (case insensitive)
            df.columns = df.columns.str.lower()
            
            if 'name' not in df.columns or 'email' not in df.columns:
                raise ValueError("Email file must contain 'name' and 'email' columns")
            
            # Create name to email mapping
            email_dict = {}
            for _, row in df.iterrows():
                name = str(row['name']).strip()
                email = str(row['email']).strip()
                if name and email and '@' in email:
                    email_dict[name.lower()] = email
            
            logger.info(f"Loaded {len(email_dict)} email addresses")
            return email_dict
            
        except Exception as e:
            logger.error(f"Error loading email database: {str(e)}")
            raise
    
    def match_students_with_emails(self, students_data: List[Dict], email_dict: Dict[str, str]) -> List[Dict]:
        """Match student names with their email addresses."""
        logger.info("Matching students with email addresses")
        
        matched_students = []
        unmatched_students = []
        
        for student in students_data:
            name = student['name'].lower()
            email = None
            
            # Try exact match first
            if name in email_dict:
                email = email_dict[name]
            else:
                # Try partial matching
                for db_name, db_email in email_dict.items():
                    # Check if all words in student name are in database name
                    student_words = set(name.split())
                    db_words = set(db_name.split())
                    
                    if student_words.issubset(db_words) or db_words.issubset(student_words):
                        email = db_email
                        break
            
            if email:
                student['email'] = email
                matched_students.append(student)
            else:
                unmatched_students.append(student)
        
        logger.info(f"Matched {len(matched_students)} students, {len(unmatched_students)} unmatched")
        
        if unmatched_students:
            logger.warning("Unmatched students:")
            for student in unmatched_students:
                logger.warning(f"  - {student['name']}")
        
        return matched_students
    
    def create_email_content(self, student: Dict) -> Tuple[str, str]:
        """Create personalized email content for a student."""
        subject = self.email_config['email_subject']

        # Format marks details based on available data
        if 'asp_mark' in student:
            # Detailed marks format
            marks_details = f"""Register Number: {student.get('register_number', 'N/A')}

Subject-wise Marks:
- ASP (Advanced Software Programming): {student['asp_mark']}
- AI (Artificial Intelligence): {student['ai_mark']}
- CSE (Computer Science Engineering): {student['cse_mark']}

Average Mark: {student['average_mark']}"""
        else:
            # Simple marks format
            marks_details = f"Mark: {student['mark']}"

        # Use template
        body = self.email_config['email_template'].format(
            student_name=student['name'],
            marks_details=marks_details
        )

        return subject, body
    
    def send_email(self, student: Dict) -> bool:
        """Send email to a single student."""
        max_retries = 3
        for attempt in range(max_retries):
            try:
                subject, body = self.create_email_content(student)

                # Create message
                msg = MIMEMultipart()
                msg['From'] = self.email_config['sender_email']
                msg['To'] = student['email']
                msg['Subject'] = subject

                # Add body
                msg.attach(MIMEText(body, 'plain'))

                # Connect to server and send email
                server = smtplib.SMTP(self.email_config['smtp_server'], self.email_config['smtp_port'])
                server.set_debuglevel(0)  # Disable debug output
                server.starttls()
                server.login(self.email_config['sender_email'], self.email_config['sender_password'])

                text = msg.as_string()
                server.sendmail(self.email_config['sender_email'], student['email'], text)
                server.quit()

                logger.info(f"Email sent successfully to {student['name']} ({student['email']})")
                return True

            except Exception as e:
                logger.warning(f"Attempt {attempt + 1} failed for {student['name']}: {str(e)}")
                if attempt < max_retries - 1:
                    import time
                    time.sleep(2)  # Wait 2 seconds before retry
                else:
                    logger.error(f"Failed to send email to {student['name']} after {max_retries} attempts: {str(e)}")
                    return False
    
    def send_all_emails(self, students: List[Dict]) -> Dict[str, int]:
        """Send emails to all students."""
        logger.info(f"Sending emails to {len(students)} students")
        
        results = {'sent': 0, 'failed': 0}
        
        for student in students:
            if self.send_email(student):
                results['sent'] += 1
            else:
                results['failed'] += 1
        
        logger.info(f"Email sending completed: {results['sent']} sent, {results['failed']} failed")
        return results
    
    def run_complete_process(self, pdf_path: str, email_file: str, send_emails: bool = False):
        """Run the complete marks distribution process."""
        try:
            # Step 1: Extract marks from PDF
            students_data = self.extract_marks_from_pdf(pdf_path)
            
            # Step 2: Load email database
            email_dict = self.load_email_database(email_file)
            
            # Step 3: Match students with emails
            matched_students = self.match_students_with_emails(students_data, email_dict)
            
            # Step 4: Preview what will be sent
            logger.info("\n" + "="*50)
            logger.info("PREVIEW OF EMAILS TO BE SENT:")
            logger.info("="*50)
            
            for student in matched_students[:3]:  # Show first 3 as preview
                subject, body = self.create_email_content(student)
                logger.info(f"\nTo: {student['email']}")
                logger.info(f"Subject: {subject}")
                logger.info(f"Body preview:\n{body[:200]}...")
            
            if len(matched_students) > 3:
                logger.info(f"\n... and {len(matched_students) - 3} more emails")
            
            # Step 5: Send emails if requested
            if send_emails:
                if not self.email_config['sender_email'] or not self.email_config['sender_password']:
                    logger.error("Email credentials not configured. Please update email_config.json")
                    return
                
                confirm = input(f"\nSend emails to {len(matched_students)} students? (yes/no): ")
                if confirm.lower() in ['yes', 'y']:
                    results = self.send_all_emails(matched_students)
                    logger.info(f"Process completed: {results}")
                else:
                    logger.info("Email sending cancelled by user")
            else:
                logger.info("\nTo send emails, run with send_emails=True")
                
        except Exception as e:
            logger.error(f"Process failed: {str(e)}")
            raise

def main():
    """Main function to run the marks email system."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Student Marks Email Distribution System')
    parser.add_argument('pdf_file', help='Path to PDF file containing marks')
    parser.add_argument('email_file', help='Path to CSV/Excel file containing student emails')
    parser.add_argument('--send', action='store_true', help='Actually send emails (default: preview only)')
    parser.add_argument('--config', default='email_config.json', help='Email configuration file')
    
    args = parser.parse_args()
    
    # Create system instance
    system = MarksEmailSystem(args.config)
    
    # Run the process
    system.run_complete_process(args.pdf_file, args.email_file, args.send)

if __name__ == "__main__":
    main()
