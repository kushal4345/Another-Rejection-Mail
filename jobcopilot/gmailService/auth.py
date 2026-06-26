import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Gmail Read Only Permission
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

# Get absolute path to the directory containing auth.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CREDENTIALS_PATH = os.path.join(BASE_DIR, "credentials.json")
TOKEN_PATH = os.path.join(BASE_DIR, "token.json")


def get_gmail_service():
    creds = None

    # If token.json already exists
    if os.path.exists(TOKEN_PATH):
        try:
            creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)
        except Exception:
            # If token is corrupted/invalid, we'll just regenerate it
            creds = None

    # If there are no valid credentials
    if not creds or not creds.valid:

        # Refresh token if expired
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except Exception:
                creds = None

        if not creds or not creds.valid:
            # Check if credentials.json is present and has content
            if not os.path.exists(CREDENTIALS_PATH) or os.path.getsize(CREDENTIALS_PATH) == 0:
                raise FileNotFoundError(
                    f"\n[ERROR] '{CREDENTIALS_PATH}' is missing or empty!\n\n"
                    "To fix this, you need to download your OAuth client credentials from the Google Cloud Console:\n"
                    "1. Go to Google Cloud Console (https://console.cloud.google.com)\n"
                    "2. Enable the 'Gmail API' for your project.\n"
                    "3. Go to 'APIs & Services' -> 'Credentials'.\n"
                    "4. Click 'Create Credentials' -> 'OAuth client ID' (Select Application Type: 'Desktop app').\n"
                    "5. Download the JSON file of the created client credentials.\n"
                    f"6. Save/copy that file to: {CREDENTIALS_PATH}\n"
                )

            try:
                flow = InstalledAppFlow.from_client_secrets_file(
                    CREDENTIALS_PATH,
                    SCOPES
                )
                creds = flow.run_local_server(port=0)
            except Exception as e:
                raise RuntimeError(
                    f"\n[ERROR] Failed to load credentials/authenticate: {e}\n"
                    "Please verify that the content of your credentials.json file is a valid Google OAuth Client Secrets JSON.\n"
                )

        # Save token
        with open(TOKEN_PATH, "w") as token:
            token.write(creds.to_json())

    service = build("gmail", "v1", credentials=creds)

    return service