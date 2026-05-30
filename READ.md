# Email Risk Analyzer

## Description
This is a Python-based Email Risk Analyzer project that scans email content and identifies potentially unsafe or suspicious messages.

The system detects:
- Urgent or threatening language
- Suspicious links
- Requests for sensitive information
- Possible phishing attempts

Based on these checks, the email is classified into different risk levels.

---

## Features
- Detects urgent scam phrases
- Identifies suspicious URLs
- Detects sensitive information requests
- Provides warning messages
- Beginner-friendly Python project

---

## Technologies Used
- Python
- Regular Expressions (re module)

---

## How It Works
The program analyzes email text using predefined suspicious keywords and pattern matching techniques.

It flags:
- Urgent requests
- Fake verification messages
- Password or banking detail requests
- Unknown links

---

## How to Run

1. Install Python
2. Open terminal in project folder
3. Run the command:

```bash
python email_risk_analyzer.py
```

---

## Example

Input:
```text
Urgent! Your account suspended. Verify now at http://fake-login.com and enter your password.
```

Output:
```text
Email Risk Level: High Risk

Warning Flags:
- Urgent request detected
- Sensitive information request detected
- Suspicious link detected
```

---

## Project Structure

```text
Email-Risk-Analyzer/
│
├── email_risk_analyzer.py
└── README.md
```

---

## Real-World Applications
- Email security systems
- Phishing detection
- Cybersecurity awareness tools
- Spam filtering systems

---

## Author
Akash Singh