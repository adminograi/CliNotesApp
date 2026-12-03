"""Shared Google sign-in for the `task` and `calendar` commands.

The one-time sign-in opens a browser; after that the saved token in
~/.config/google-cli/token.json is refreshed automatically.
"""
import os
import sys
from pathlib import Path

from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

CONFIG_DIR = Path.home() / ".config" / "google-cli"
CLIENT_FILE = CONFIG_DIR / "credentials.json"
TOKEN_FILE = CONFIG_DIR / "token.json"
SCOPES = [
    "https://www.googleapis.com/auth/tasks",
    "https://www.googleapis.com/auth/calendar.events",
]


def _sign_in():
    if not CLIENT_FILE.exists():
        sys.exit(
            "\n  Google isn't set up yet on this computer.\n"
            f"  The file {CLIENT_FILE} is missing.\n"
            "  See the 'Google setup' section at https://github.com/OGRAi/notes\n"
            "  or ask Claude for help.\n"
        )
    print("\n  Opening your web browser so you can sign in to Google...")
    print("  (Pick your account, then click Continue / Allow.)\n")
    flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_FILE), SCOPES)
    creds = flow.run_local_server(
        port=0,
        success_message="All set! You can close this browser tab and go back to the terminal.",
    )
    print("  Signed in to Google.\n")
    return creds


def _save(creds):
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    TOKEN_FILE.write_text(creds.to_json())
    os.chmod(TOKEN_FILE, 0o600)


def get_credentials(force_sign_in=False):
    creds = None
    if TOKEN_FILE.exists() and not force_sign_in:
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
    if creds and creds.valid:
        return creds
    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
            _save(creds)
            return creds
        except RefreshError:
            print("\n  Google needs you to sign in again (this happens occasionally).")
    creds = _sign_in()
    _save(creds)
    return creds


def service(name, version):
    return build(name, version, credentials=get_credentials(), cache_discovery=False)
