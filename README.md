# Student Marks Email Distribution System

A Python script that extracts student marks from PDF files, matches them with email addresses, and sends personalized emails to each student with their individual results.

## Features

- **PDF Parsing**: Extracts student names and marks from PDF files using multiple pattern recognition methods
- **Email Matching**: Matches student names with email addresses from CSV/Excel files
- **Personalized Emails**: Sends customized emails to each student with their individual marks
- **SMTP Support**: Works with Gmail, Outlook, and other SMTP email services
- **Flexible Configuration**: JSON-based configuration for easy customization
- **Logging**: Comprehensive logging for tracking the process
- **Preview Mode**: Preview emails before sending them

## Installation

1. Install Python 3.7 or higher
2. Install required packages:
```bash
pip install -r requirements.txt
```

## Setup

### 1. Email Configuration

When you first run the script, it will create an `email_config.json` file. Update this file with your email credentials:

```json
{
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587,
    "sender_email": "your-email@gmail.com",
    "sender_password": "your-app-password",
    "email_subject": "Your Exam Results",
    "email_template": "Dear {student_name},\n\nPlease find your exam results below:\n\n{marks_details}\n\nBest regards,\n[Your Name]"
}
```

**Important for Gmail users**: Use an App Password instead of your regular password:
1. Enable 2-factor authentication on your Google account
2. Go to Google Account settings > Security > App passwords
3. Generate an app password for "Mail"
4. Use this app password in the configuration

### 2. Student Email Database

Create a CSV or Excel file with student names and email addresses:

```csv
name,email
John Doe,john.doe@email.com
Jane Smith,jane.smith@email.com
Michael Johnson,michael.johnson@email.com
```

## Usage

### Command Line Usage

```bash
# Preview mode (recommended first run)
python marks_email_system.py marks.pdf student_emails.csv

# Send emails
python marks_email_system.py marks.pdf student_emails.csv --send

# Use custom config file
python marks_email_system.py marks.pdf student_emails.csv --config my_config.json
```

### Python Script Usage

```python
from marks_email_system import MarksEmailSystem

# Create system instance
system = MarksEmailSystem("email_config.json")

# Run complete process (preview mode)
system.run_complete_process("marks.pdf", "student_emails.csv", send_emails=False)

# Send emails
system.run_complete_process("marks.pdf", "student_emails.csv", send_emails=True)
```

## PDF Format Requirements

The script can handle various PDF formats with student marks. It looks for patterns like:

- `Name: John Doe, Mark: 85`
- `John Doe - 85`
- `John Doe: 85`
- Tabular formats with names and marks

### Supported PDF Patterns

1. **Labeled Format**: "Name: John Doe, Mark: 85"
2. **Dash Separated**: "John Doe - 85"
3. **Colon Separated**: "John Doe: 85"
4. **Tabular**: Names and marks in columns

## Email Database Format

### CSV Format
```csv
name,email
John Doe,john.doe@email.com
Jane Smith,jane.smith@email.com
```

### Excel Format
Create an Excel file with columns:
- `name`: Student full name
- `email`: Student email address

## Configuration Options

### Email Template Variables

- `{student_name}`: Student's full name
- `{marks_details}`: Formatted marks information

### SMTP Settings

Common SMTP configurations:

**Gmail**:
- Server: smtp.gmail.com
- Port: 587
- Use App Password

**Outlook/Hotmail**:
- Server: smtp-mail.outlook.com
- Port: 587

**Yahoo**:
- Server: smtp.mail.yahoo.com
- Port: 587

## Troubleshooting

### Common Issues

1. **PDF Parsing Issues**:
   - Ensure PDF contains text (not just images)
   - Check if student names and marks follow recognizable patterns
   - Try different PDF files to test pattern recognition

2. **Email Matching Issues**:
   - Ensure names in PDF match names in email database
   - Check for spelling differences
   - The script performs partial matching for flexibility

3. **Email Sending Issues**:
   - Verify SMTP settings
   - For Gmail, use App Password, not regular password
   - Check firewall/antivirus settings
   - Ensure "Less secure app access" is enabled (if not using App Password)

4. **Authentication Errors**:
   - Double-check email credentials
   - For Gmail, enable 2FA and use App Password
   - Some email providers require specific security settings

### Debug Mode

Add more detailed logging by modifying the logging level:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Security Notes

- Never commit email credentials to version control
- Use App Passwords instead of regular passwords when possible
- Consider using environment variables for sensitive information
- The script creates a local config file - keep it secure

## Example Workflow

1. **Prepare your files**:
   - PDF file with student marks
   - CSV/Excel file with student emails

2. **First run (preview)**:
   ```bash
   python marks_email_system.py marks.pdf emails.csv
   ```

3. **Review the output**:
   - Check matched students
   - Review email preview
   - Verify marks extraction

4. **Send emails**:
   ```bash
   python marks_email_system.py marks.pdf emails.csv --send
   ```

5. **Monitor the logs**:
   - Check for successful sends
   - Review any failed deliveries

## License

This project is open source and available under the MIT License.
"# PROJECT-MARK-" 
