import base64
import os
import sys

# Support running directly or importing from parent directories
try:
    from auth import get_gmail_service
except ImportError:
    try:
        from jobcopilot.gmailService.auth import get_gmail_service
    except ImportError:
        # Add current directory to path just in case
        sys.path.append(os.path.dirname(os.path.abspath(__file__)))
        from auth import get_gmail_service


def fetch_emails(max_results=5):
    """
    Fetches the recent emails from the authenticated user's inbox.
    """
    service = get_gmail_service()
    
    print(f"Fetching the last {max_results} emails...")
    results = service.users().messages().list(
        userId="me",
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])
    
    if not messages:
        print("No emails found.")
        return []

    emails = []
    for msg in messages:
        try:
            message_detail = service.users().messages().get(
                userId="me",
                id=msg["id"],
                format="full"
            ).execute()
            
            headers = message_detail.get("payload", {}).get("headers", [])
            
            email_info = {
                "id": msg["id"],
                "subject": "No Subject",
                "from": "Unknown Sender",
                "date": "Unknown Date",
                "snippet": message_detail.get("snippet", "")
            }
            
            for header in headers:
                name = header.get("name", "").lower()
                value = header.get("value", "")
                if name == "subject":
                    email_info["subject"] = value
                elif name == "from":
                    email_info["from"] = value
                elif name == "date":
                    email_info["date"] = value
                    
            emails.append(email_info)
        except Exception as e:
            print(f"Error fetching message {msg['id']}: {e}")
            
    return emails


if __name__ == "__main__":
    # Reconfigure stdout/stderr on Windows to gracefully handle Unicode character encoding errors
    if sys.platform.startswith('win'):
        try:
            sys.stdout.reconfigure(errors='replace')
            sys.stderr.reconfigure(errors='replace')
        except AttributeError:
            pass
            
    recent_emails = fetch_emails(max_results=5)
    
    print("\n--- Recent Emails ---")
    for idx, email in enumerate(recent_emails, 1):
        print(f"\n[{idx}] Email Details:")
        print(f"    From:    {email['from']}")
        print(f"    Subject: {email['subject']}")
        print(f"    Date:    {email['date']}")
        print(f"    Snippet: {email['snippet']}")