#!/usr/bin/env python3
"""
Fix the email_config.json file with proper encoding
"""

import json
import os

def fix_config():
    """Recreate the config file with proper encoding."""
    
    # Remove the corrupted file
    if os.path.exists('email_config.json'):
        os.remove('email_config.json')
        print("Removed corrupted config file")
    
    # Create new config with proper encoding
    config = {
        "smtp_server": "smtp.gmail.com",
        "smtp_port": 587,
        "sender_email": "727724eucy037@skcet.ac.in",
        "sender_password": "Jk@25242524",
        "email_subject": "Guess what, {student_name}? Your Results Just Dropped!",
        "email_template": "Yo {student_name},\n\nSurprise surprise! The exam results have finally landed!\n\nHere's what you scored:\n\n{marks_details}\n\nIf you're happy, awesome! If not, don't worry - even legends have plot twists. Ping me if you wanna talk about it!\n\nStay cool,\nJayachandran\nYour CR (Chief Reminder)"
    }
    
    # Write with proper encoding
    with open('email_config.json', 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=4, ensure_ascii=False)
    
    print("✅ Created new email_config.json with proper encoding")
    
    # Test loading it
    try:
        with open('email_config.json', 'r', encoding='utf-8') as f:
            test_config = json.load(f)
        print("✅ Config file loads successfully")
        print(f"   Email: {test_config['sender_email']}")
        return True
    except Exception as e:
        print(f"❌ Error loading config: {e}")
        return False

if __name__ == "__main__":
    fix_config()
