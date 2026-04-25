"""
Configuration - POWER ON.AI
Charge les variables d'environnement depuis .env
"""
import logging
import os
from pathlib import Path
from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

# Chemin vers .env
ENV_FILE = Path(__file__).parent.parent / ".env"

# Charger les variables
if ENV_FILE.exists():
    load_dotenv(ENV_FILE)
else:
    # Utiliser valeurs par defaut si .env absent
    pass

# ===== EMAIL =====
EMAIL_USER = os.getenv("EMAIL_USER", "poweronai02@gmail.com")
EMAIL_PASS = os.getenv("EMAIL_PASS", "")
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))

# ===== SLACK =====
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL", "")
SLACK_TOKEN = os.getenv("SLACK_TOKEN", "")

# ===== VERCEL =====
VERCEL_TOKEN = os.getenv("VERCEL_TOKEN", "")
VERCEL_PROJECT_ID = os.getenv("VERCEL_PROJECT_ID", "")

# ===== STRIPE =====
STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY", "")
STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET", "")

# ===== PATHS =====
DATA_DIR = Path("data")
PROSPECTS_FILE = DATA_DIR / "prospects.csv"
PROSPECTS_INTERESSES_FILE = DATA_DIR / "prospects-interesses.csv"
PROMPTS_DIR = Path("prompts")
PROJECTS_DIR = Path("projects")
LOG_DIR = Path("logs")

def get_email_config():
    return {
        "user": EMAIL_USER,
        "pass": EMAIL_PASS,
        "server": SMTP_SERVER,
        "port": SMTP_PORT
    }

def get_slack_config():
    return {
        "webhook": SLACK_WEBHOOK_URL,
        "token": SLACK_TOKEN
    }

def get_vercel_config():
    return {
        "token": VERCEL_TOKEN,
        "project_id": VERCEL_PROJECT_ID
    }

def init_dirs():
    """Cree les dossiers necessaires"""
    DATA_DIR.mkdir(exist_ok=True)
    PROMPTS_DIR.mkdir(exist_ok=True)
    PROJECTS_DIR.mkdir(exist_ok=True)
    LOG_DIR.mkdir(exist_ok=True)

if __name__ == "__main__":
    logger.info("CONFIG POWER ON.AI")
    logger.info(f"Email: {EMAIL_USER}")
    init_dirs()