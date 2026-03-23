"""
EMAIL BOMBER V1.0.0

Author: Underscore000_

Description: A secure email automation tool with anti-detection features, logging capabilities, and human-like behavior simulation.
             Can be used for legitimate email campaigns, testing, or notification systems.

DISCLAIMER: This tool is intended for educational purposes and legitimate use only.
           Sending unsolicited bulk emails (spam) is illegal in most countries and violates terms of service.
           The author assumes no responsibility for misuse of this software.
           Always comply with:
           - CAN-SPAM Act (USA)
           - GDPR (Europe)
           - CASL (Canada)
           - Your email provider's terms of service
           
Features:
- Secure credential management via .env file
- Comprehensive logging with file rotation
- Human behavior simulation to avoid detection
- Input validation and error handling
- SMTP with TLS encryption
- Configurable delays between messages
- Progress tracking and detailed reporting

Requirements:
- Python 3.7+
- Gmail account with App Password enabled
- python-dotenv package

Usage:
1. Create .env file with EMAIL and EMAIL_PASSWORD
2. Run: python email_sender.py
3. Follow interactive prompts
"""





import smtplib
import time
import logging
import random
import re
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pathlib import Path
from typing import Optional, Tuple
import sys
from datetime import datetime
import os
from dotenv import load_dotenv

def setup_logging():
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    log_file = log_dir / f"email_sender_{datetime.now().strftime('%Y%m%d')}.log"
    
    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setFormatter(formatter)
    
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger

class SecureEmailSender:
    
    def __init__(self):
        self.logger = setup_logging()
        self.load_configuration()
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36",
        ]
        
    def load_configuration(self):
        env_file = Path(".env")
        
        if not env_file.exists():
            self.logger.error(".env file not found!")
            print("\n❌ Error: .env file not found!")
            print("Create a .env file with the following content:")
            print("EMAIL=your_email@gmail.com")
            print("EMAIL_PASSWORD=your_app_password")
            sys.exit(1)
        
        load_dotenv()
        
        self.sender_email = os.getenv("EMAIL")
        self.sender_password = os.getenv("EMAIL_PASSWORD")
        
        if not self.sender_email or not self.sender_password:
            self.logger.error("Credentials not found in .env file")
            print("\n❌ Error: Credentials not found in .env file!")
            print("Make sure the file contains:")
            print("EMAIL=your_email@gmail.com")
            print("EMAIL_PASSWORD=your_app_password")
            sys.exit(1)
    
    def validate_email(self, email: str) -> bool:
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def validate_input(self, prompt: str, validation_func=None, error_msg: str = None) -> str:
        while True:
            value = input(prompt).strip()
            if validation_func and not validation_func(value):
                print(error_msg or "Invalid input. Try again.")
                continue
            if not value:
                print("This field cannot be empty. Try again.")
                continue
            return value
    
    def get_positive_int(self, prompt: str) -> int:
        while True:
            try:
                value = int(input(prompt))
                if value > 0:
                    return value
                print("❌ Value must be positive. Try again.")
            except ValueError:
                print("❌ Enter a valid number. Try again.")
    
    def get_float(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                if value >= 0:
                    return value
                print("❌ Value must be >= 0. Try again.")
            except ValueError:
                print("❌ Enter a valid number. Try again.")
    
    def simulate_human_behavior(self):
        time.sleep(random.uniform(0.5, 2))
        
        if random.random() < 0.1:
            self.logger.debug("Simulated human behavior pattern")
    
    def send_email(self, recipient: str, subject: str, body: str, delay: float) -> Tuple[bool, str]:
        try:
            self.simulate_human_behavior()
            
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = recipient
            msg['Subject'] = subject
            
            msg['X-Mailer'] = random.choice(self.user_agents)
            msg['Message-ID'] = f"<{datetime.now().timestamp()}.{random.randint(1000,9999)}@{self.sender_email.split('@')[1]}>"
            
            msg.attach(MIMEText(body, 'plain', 'utf-8'))
            
            with smtplib.SMTP('smtp.gmail.com', 587) as server:
                server.set_debuglevel(False)
                server.ehlo()
                server.starttls()
                server.ehlo()
                server.login(self.sender_email, self.sender_password)
                server.send_message(msg)
            
            self.logger.info(f"✓ Email sent successfully to {recipient}")
            return True, "Sent successfully"
            
        except smtplib.SMTPAuthenticationError:
            error_msg = "Authentication error. Check email and app password in .env file"
            self.logger.error(error_msg)
            return False, error_msg
        except smtplib.SMTPException as e:
            error_msg = f"SMTP error: {str(e)}"
            self.logger.error(error_msg)
            return False, error_msg
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            self.logger.error(error_msg)
            return False, error_msg
    
    def run(self):
        print("\n" + "="*50)
        print("📧 EMAIL BOMBER - WORKING VERSION")
        print("Made By Underscore000_")
        print("="*50)
        
        self.logger.info("Starting new email send")
        
        try:
            print("\n📝 Enter email details:")
            recipient = self.validate_input(
                "📧 Recipient email: ",
                self.validate_email,
                "❌ Invalid email format. Example: name@domain.com"
            )
            
            subject = self.validate_input(
                "📌 Subject: ",
                None,
                None
            )
            
            print("✏️ Message (press Enter twice to finish):")
            lines = []
            while True:
                line = input()
                if line == "":
                    if lines and lines[-1] == "":
                        lines.pop()
                        break
                lines.append(line)
            body = "\n".join(lines)
            
            if not body.strip():
                print("❌ Message cannot be empty!")
                return
            
            count = self.get_positive_int("\n🔢 Number of emails to send: ")
            delay = self.get_float("⏱️ Delay between emails (seconds): ")
            
            print("\n" + "="*50)
            print("📊 SUMMARY:")
            print(f"  Recipient: {recipient}")
            print(f"  Subject: {subject}")
            print(f"  Number of emails: {count}")
            print(f"  Delay: {delay} seconds")
            print("="*50)
            
            confirm = input("\n✅ Confirm sending? (y/n): ").lower()
            if confirm != 'y':
                print("❌ Sending cancelled.")
                self.logger.info("Sending cancelled by user")
                return
            
            self.logger.info(f"Starting to send {count} emails to {recipient}")
            print("\n📤 Sending in progress...\n")
            
            success_count = 0
            for i in range(count):
                print(f"\n--- Email {i+1}/{count} ---")
                
                success, message = self.send_email(recipient, subject, body, delay)
                
                if success:
                    success_count += 1
                    print(f"✓ {message}")
                else:
                    print(f"❌ {message}")
                
                if i < count - 1:
                    print(f"⏳ Waiting {delay} seconds...")
                    time.sleep(delay)
            
            print("\n" + "="*50)
            print("📊 FINAL REPORT:")
            print(f"  ✓ Successfully sent: {success_count}/{count}")
            print(f"  ❌ Failed: {count - success_count}/{count}")
            print("="*50)
            
            self.logger.info(f"Sending completed: {success_count}/{count} emails sent successfully")
            
        except KeyboardInterrupt:
            print("\n\n⚠️ Operation interrupted by user")
            self.logger.warning("Operation interrupted by user")
        except Exception as e:
            print(f"\n❌ Unexpected error: {str(e)}")
            self.logger.error(f"Unexpected error: {str(e)}", exc_info=True)

def main():
    sender = SecureEmailSender()
    sender.run()

if __name__ == "__main__":
    main()