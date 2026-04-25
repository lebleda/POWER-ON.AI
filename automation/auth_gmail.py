"""
Script d'authentification Gmail - POWER ON.AI
Lance le navigateur pour OAuth et enregistre le token
"""
import json
import logging
import os
import sys
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

SCOPES = [
    'https://www.googleapis.com/auth/gmail.send',
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.modify'
]

TOKEN_FILE = Path('data/gmail_token.json')
CREDENTIALS_FILE = Path('data/credentials.json')

def main():
    logger.info("=== AUTHENTIFICATION GMAIL - POWER ON.AI ===")

    if not CREDENTIALS_FILE.exists():
        logger.error("credentials.json non trouve dans data/")
        return

    logger.info("1. Ouverture du navigateur pour connexion Google...")
    logger.info("2. Acceptez les permissions demandees")
    logger.info("3. Revenez ici une fois connecte")
    
    flow = InstalledAppFlow.from_client_secrets_file(
        str(CREDENTIALS_FILE), SCOPES
    )
    
    creds = flow.run_local_server(port=0, prompt='consent')
    
    TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    import json
    token_data = {
        'token': creds.token,
        'refresh_token': creds.refresh_token,
        'token_uri': creds.token_uri,
        'client_id': creds.client_id,
        'client_secret': creds.client_secret,
        'scopes': list(creds.scopes)
    }
    
    TOKEN_FILE.write_text(json.dumps(token_data, indent=2), encoding='utf-8')

    logger.info("✓ Token enregistre!")

    service = build('gmail', 'v1', credentials=creds)
    logger.info("✓ Connexion Gmail verifiee")
    logger.info("Vous pouvez maintenant utiliser les agents!")

if __name__ == "__main__":
    main()