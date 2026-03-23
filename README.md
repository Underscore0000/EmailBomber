# ThunderMail - Email Mass Sender

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-red.svg)

**Advanced email automation tool with anti-detection features, logging system, and human-like behavior simulation.**

## ⚠️ DISCLAIMER
**For educational purposes only. Sending unsolicited emails (spam) is illegal. Use only with explicit recipient consent. Author assumes no liability for misuse.**

## 🚀 Features
- 🔐 Secure credential management (`.env`)
- 🤖 Anti-detection engine (random delays, realistic headers)
- 📊 Professional logging with daily rotation
- 🛡️ Input validation & error handling
- ⚡ Configurable delays & batch sending
- 📦 Production-ready OOP architecture

## 🔧 Installation

```bash
git clone https://github.com/underscore000/thundermail.git
cd thundermail
pip install -r requirements.txt
⚙️ Configuration
Create .env file:

env
EMAIL=your-email@gmail.com
EMAIL_PASSWORD=your-app-password
🎯 Usage
bash
python email_sender.py
Follow interactive prompts for recipient, subject, message, count, and delay.

📁 Structure
text
thundermail/
├── email_sender.py      # Main app
├── .env                 # Credentials
├── logs/                # Daily logs
└── requirements.txt     # Dependencies
📜 License
MIT License - Copyright (c) 2026 Underscore000_

⚠️ Use responsibly. Know the law.
