import re

def detect_phishing(email_content):
    suspicious_patterns = [
        r'http[s]?://[^\s]+',  # URLs
        r'login',               # login prompts
        r'verify your account', # common phishing phrase
        r'password'             # asking for password
    ]
    
    for pattern in suspicious_patterns:
        if re.search(pattern, email_content, re.IGNORECASE):
            print(f"⚠ Suspicious pattern found: {pattern}")
    print("Analysis complete.")

# Example usage
sample_email = """
Hello,
Please verify your account by clicking this link: http://fake-login.com
Thank you.
"""
detect_phishing(sample_email)
