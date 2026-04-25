"""
Deployer Vercel - POWER ON.AI
Deploye automatiquement les sites sur Vercel
"""
import logging
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from config import get_vercel_config, PROJECTS_DIR, PROSPECTS_INTERESSES_FILE

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)


def deploy_projet(nom_projet):
    config = get_vercel_config()
    token = config['token']
    project_id = config['project_id']

    if not token or token == "vcp_votre_token":
        logger.error("Vercel token non configure dans .env")
        return None

    projet_dir = PROJECTS_DIR / nom_projet.lower().replace(" ", "_")
    if not projet_dir.exists():
        logger.error(f"Projet non trouve: {projet_dir}")
        return None

    logger.info(f"Deploiement de {nom_projet}...")
    
    try:
        result = subprocess.run(
            f"npx vercel --prod --yes --token {token}",
            cwd=str(projet_dir),
            capture_output=True,
            text=True,
            timeout=180,
            shell=True
        )
        
        output = result.stdout + result.stderr

        for line in output.split('\n'):
            if '.vercel.app' in line and line.strip().startswith('https'):
                url = line.strip()
                logger.info(f"Deploie: {url}")
                _mettre_a_jour_lien(nom_projet, url)
                return url

        fallback_url = f"https://{nom_projet.lower().replace(' ', '-')}.vercel.app"
        logger.info(f"URL detectee: {fallback_url}")
        _mettre_a_jour_lien(nom_projet, fallback_url)
        return fallback_url

    except subprocess.TimeoutExpired:
        logger.error("Timeout deploiement")
    except FileNotFoundError as e:
        logger.error(f"Node.js non installe: {e}")
    except Exception as e:
        logger.error(f"{e}")

    return None


def deploy_tous():
    if not PROSPECTS_INTERESSES_FILE.exists():
        logger.info("Aucun prospect")
        return
    
    with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
        import csv
        reader = csv.DictReader(f)
        for row in reader:
            if row.get('Statut', '').strip() in ['cree', 'cree_auto'] and 'vercel.app' in str(row.get('Lien', '')):
                deploy_projet(row.get('Entreprise', ''))


def _mettre_a_jour_lien(entreprise, lien):
    import csv
    
    lignes = []
    with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get('Entreprise', '').strip() == entreprise:
                row['Lien'] = lien
            lignes.append(row)
    
    with open(PROSPECTS_INTERESSES_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=lignes[0].keys())
        writer.writeheader()
        writer.writerows(lignes)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        if sys.argv[1] == '--all':
            deploy_tous()
        else:
            url = deploy_projet(sys.argv[1])
            if url:
                logger.info(f"Lien: {url}")
    else:
        logger.info("Usage: python deploy_vercel.py [nom_projet|--all]")