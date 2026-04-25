"""
Module API Gmail - POWER ON.AI
Permet d'envoyer, lire et répondre aux emails
"""
import datetime
import json
import logging
import os
from pathlib import Path
from typing import Optional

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


def get_credentials():
    creds = None
    
    if TOKEN_FILE.exists():
        try:
            creds = Credentials.from_authorized_user_info(
                json.loads(TOKEN_FILE.read_text(encoding='utf-8')), 
                SCOPES
            )
        except Exception:
            TOKEN_FILE.unlink()
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except Exception:
                if not CREDENTIALS_FILE.exists():
                    return None
                flow = InstalledAppFlow.from_client_secrets_file(
                    str(CREDENTIALS_FILE), SCOPES
                )
                creds = flow.run_local_server(port=0, prompt='consent')
        else:
            if not CREDENTIALS_FILE.exists():
                return None
            
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE), SCOPES
            )
            creds = flow.run_local_server(port=0, prompt='consent')
        
        if creds and creds.token:
            TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
            TOKEN_FILE.write_text(
                json.dumps({
                    'token': creds.token,
                    'refresh_token': creds.refresh_token or '',
                    'token_uri': creds.token_uri,
                    'client_id': creds.client_id,
                    'client_secret': creds.client_secret,
                    'scopes': list(creds.scopes)
                }),
                encoding='utf-8'
            )
    
    return creds


def get_service():
    creds = get_credentials()
    if not creds:
        return None
    return build('gmail', 'v1', credentials=creds)


def send_email(to_email: str, subject: str, body: str) -> bool:
    from base64 import urlsafe_b64encode

    service = get_service()
    if not service:
        logger.error("Impossible de se connecter a Gmail API")
        return False

    try:
        message = f"To: {to_email}\r\nSubject: {subject}\r\n\r\n{body}"
        encoded = urlsafe_b64encode(message.encode('utf-8')).decode('utf-8')

        service.users().messages().send(
            userId='me',
            body={'raw': encoded}
        ).execute()

        return True
    except Exception as e:
        logger.error(f"Erreur envoi email: {e}")
        return False


def get_unread_emails(max_results=10):
    service = get_service()
    if not service:
        return []
    
    try:
        results = service.users().messages().list(
            userId='me',
            labelIds=['INBOX', 'UNREAD'],
            maxResults=max_results
        ).execute()
        
        messages = results.get('messages', [])
        emails = []
        
        for msg in messages:
            email_data = service.users().messages().get(
                userId='me', 
                id=msg['id']
            ).execute()
            
            headers = email_data['payload']['headers']
            subject = next((h['value'] for h in headers if h['name'] == 'Subject'), '')
            from_email = next((h['value'] for h in headers if h['name'] == 'From'), '')
            
            emails.append({
                'id': msg['id'],
                'subject': subject,
                'from': from_email,
                'snippet': email_data['snippet']
            })
        
        return emails
    except Exception as e:
        logger.error(f"Erreur lecture emails: {e}")
        return []


def reply_to_email(original_message_id, reply_body):
    from base64 import urlsafe_b64encode
    
    service = get_service()
    if not service:
        return False
    
    try:
        original = service.users().messages().get(
            userId='me',
            id=original_message_id
        ).execute()
        
        headers = original['payload']['headers']
        from_email = next((h['value'] for h in headers if h['name'] == 'From'), '')
        
        message = f"From: me\nTo: {from_email}\nSubject: Re: {next((h['value'] for h in headers if h['name'] == 'Subject'), '')}\n\n{reply_body}"
        encoded = urlsafe_b64encode(message.encode('utf-8')).decode('utf-8')
        
        service.users().messages().send(
            userId='me',
            body={'raw': encoded}
        ).execute()
        
        service.users().messages().modify(
            userId='me',
            id=original_message_id,
            body={'removeLabelIds': ['UNREAD']}
        ).execute()
        
        return True
    except Exception as e:
        logger.error(f"Erreur reponse: {e}")
        return False


def mark_as_read(message_id):
    service = get_service()
    if not service:
        return False
    
    try:
        service.users().messages().modify(
            userId='me',
            id=message_id,
            body={'removeLabelIds': ['UNREAD']}
        ).execute()
        return True
    except Exception:
        return False


def check_for_responses():
    emails = get_unread_emails()
    responses = []
    
    for email in emails:
        snippet = email['snippet'].lower()
        
        if any(word in snippet for word in ['interesse', 'oui', 'ok', 'je veux', 'interested', 'yes']):
            responses.append({
                'id': email['id'],
                'from': email['from'],
                'subject': email['subject'],
                'message': email['snippet']
            })
    
    return responses


if __name__ == "__main__":
    logger.info("Gmail API - POWER ON.AI")
    logger.info("1. Va sur https://console.cloud.google.com/")
    logger.info("2. Cree un projet")
    logger.info("3. Active l'API Gmail")
    logger.info("4. Cree des identifiants OAuth 2.0")
    logger.info("5. Telecharge credentials.json et place-le dans data/")

    if CREDENTIALS_FILE.exists():
        logger.info("Connexion a Gmail...")
        service = get_service()
        if service:
            logger.info("✓ Connecte a Gmail")
            emails = get_unread_emails(3)
            logger.info(f"{len(emails)} emails non lus")
        else:
            logger.error("✗ Erreur de connexion")
    else:
        logger.info("Fichiers requis: data/credentials.json")