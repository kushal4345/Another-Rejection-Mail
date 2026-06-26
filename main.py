from jobcopilot.gmailService.getGmailService import fetch_emails
from jobcopilot.chains.email_classifier import classify_email
import sys

# Reconfigure stdout/stderr on Windows to gracefully handle Unicode character encoding errors
if sys.platform.startswith('win'):
    try:
        sys.stdout.reconfigure(errors='replace')
        sys.stderr.reconfigure(errors='replace')
    except AttributeError:
        pass

if __name__ == "__main__":
    emails = fetch_emails(max_results=5)
    
    print("\n--- Classified Emails ---")
    for idx, email in enumerate(emails, 1):
        # Classify email using its subject and snippet
        classification = classify_email(email['subject'], email['snippet'])
        
        print(f"\n[{idx}] From: {email['from']}")
        print(f"    Subject: {email['subject']}")
        print(f"    Date: {email['date']}")
        print(f"    Snippet: {email['snippet']}")
        print(f"    Classification: {classification}")
        