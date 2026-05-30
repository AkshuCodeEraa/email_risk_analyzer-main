import re

def analyze_email(email_content):
    risk_score = 0
    flags = []

    urgent_words = [
        "urgent", "immediately", "act now", "limited time",
        "verify now", "account suspended", "final warning"
    ]

    sensitive_words = [
        "password", "otp", "pin", "bank details",
        "credit card", "login details", "cvv"
    ]

    suspicious_links = re.findall(r"http[s]?://\S+", email_content)

    for word in urgent_words:
        if word.lower() in email_content.lower():
            risk_score += 1
            flags.append(f"Urgent request detected: {word}")

    for word in sensitive_words:
        if word.lower() in email_content.lower():
            risk_score += 1
            flags.append(f"Sensitive information request detected: {word}")

    if suspicious_links:
        risk_score += 1
        flags.append("Unknown or suspicious link detected")

    if risk_score >= 3:
        risk_level = "High Risk"
    elif risk_score == 2:
        risk_level = "Medium Risk"
    elif risk_score == 1:
        risk_level = "Low Risk"
    else:
        risk_level = "Safe"

    print("\nEmail Risk Level:", risk_level)

    if flags:
        print("\nWarning Flags:")
        for flag in flags:
            print("-", flag)
    else:
        print("No suspicious patterns found.")


email = input("Enter email content: ")
analyze_email(email)