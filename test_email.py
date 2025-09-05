#!/usr/bin/env python3
"""
Test email configuration before sending to all students
"""

import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def test_email_config():
    """Test if email configuration works."""
    
    # Load config
    try:
        with open('email_config.json', 'r') as f:
            config = json.load(f)
    except Exception as e:
        print(f"❌ Error loading config: {e}")
        return False
    
    # Check if credentials are set
    if not config['sender_email'] or config['sender_email'] == "YOUR_EMAIL@gmail.com":
        print("❌ Please update sender_email in email_config.json")
        return False
    
    if not config['sender_password'] or config['sender_password'] == "YOUR_APP_PASSWORD":
        print("❌ Please update sender_password in email_config.json")
        return False
    
    print(f"📧 Testing email configuration...")
    print(f"   Email: {config['sender_email']}")
    print(f"   SMTP Server: {config['smtp_server']}:{config['smtp_port']}")
    
    try:
        # Test SMTP connection
        print("🔗 Connecting to SMTP server...")
        server = smtplib.SMTP(config['smtp_server'], config['smtp_port'])
        server.starttls()
        
        print("🔐 Authenticating...")
        server.login(config['sender_email'], config['sender_password'])
        
        print("✅ Email configuration is working!")
        
        # Ask if user wants to send a test email
        test_email = input("📨 Send a test email to yourself? (y/n): ").lower()
        
        if test_email == 'y':
            send_test_email(server, config)
        
        server.quit()
        return True
        
    except smtplib.SMTPAuthenticationError:
        print("❌ Authentication failed!")
        print("   For Gmail: Make sure you're using an App Password, not your regular password")
        print("   Steps: Google Account → Security → App passwords → Generate")
        return False
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

def send_test_email(server, config):
    """Send a test email to the sender."""
    
    try:
        # Create test message
        msg = MIMEMultipart()
        msg['From'] = config['sender_email']
        msg['To'] = config['sender_email']  # Send to yourself
        msg['Subject'] = "🧪 Test Email - Marks Distribution System"
        
        body = """
Hi there!

This is a test email from your Student Marks Distribution System.

If you're reading this, your email configuration is working perfectly! 🎉

You can now send marks to your classmates with confidence.

Best regards,
Your Marks Distribution System
        """.strip()
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Send email
        text = msg.as_string()
        server.sendmail(config['sender_email'], config['sender_email'], text)
        
        print("✅ Test email sent successfully!")
        print(f"   Check your inbox: {config['sender_email']}")
        
    except Exception as e:
        print(f"❌ Failed to send test email: {e}")

def main():
    """Main function."""
    print("=" * 60)
    print("📧 EMAIL CONFIGURATION TEST")
    print("=" * 60)
    
    if test_email_config():
        print("\n🎉 Your email is ready!")
        print("\nNext steps:")
        print("1. Run: python marks_email_system.py your_marks.pdf sample_student_emails.csv --send")
        print("2. Confirm when prompted")
        print("3. Watch the emails get sent! 📨")
    else:
        print("\n❌ Please fix the email configuration and try again.")
        print("\nQuick setup for Gmail:")
        print("1. Enable 2-factor authentication")
        print("2. Generate App Password: Google Account → Security → App passwords")
        print("3. Update email_config.json with your email and app password")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
