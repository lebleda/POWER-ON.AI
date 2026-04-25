"""
Agent Apprentissage - POWER ON.AI
Apprend des clients et s'ameliore automatiquement
"""
import csv
import datetime
import json
import logging
from pathlib import Path
from collections import defaultdict

from config import PROSPECTS_INTERESSES_FILE, init_dirs

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

DATA_LEARNING_FILE = Path('data/learning.json')
DATA_PATTERNS_FILE = Path('data/patterns.json')


def init_learning():
    if not DATA_LEARNING_FILE.exists():
        DATA_LEARNING_FILE.write_text(json.dumps({
            'services_demandes': {},
            'reussites': [],
            'echecs': [],
            'services_populaires': {},
            'reformulations': []
        }, indent=2), encoding='utf-8')
    
    if not DATA_PATTERNS_FILE.exists():
        DATA_PATTERNS_FILE.write_text(json.dumps({
            'bienvenue': [
                "Bonjour {nom}, nous avons recu votre demande!",
                "Bienvenue {nom}, nous vous repondons au plus vite!",
                "Bonjour! Merci pour votre interet, nous preparons votre projet."
            ],
            'qualification': [
                "Pour mieux vous aider, quelques infos:",
                "Details supplementaires:",
                "Precisons ensemble votre projet:"
            ],
            'confirmation': [
                "Parfait {nom}! Votre site arrive bientot.",
                "C'est note! Nous commencons maintenant.",
                "Super {nom}! Votre projet est en cours."
            ]
        }, indent=2), encoding='utf-8')


def apprendre_du_client(prospect):
    """Enregistre les infos du client pour apprentissage"""
    init_learning()
    data = json.loads(DATA_LEARNING_FILE.read_text(encoding='utf-8'))
    
    services = prospect.get('Exigences', '').lower()
    
    mots_cles = []
    for mot in ['restaurant', 'bar', 'boutique', 'coiffure', 'livraison', 'saas', 'ecommerce', 'maçon', 'plombier', 'electricien', 'pharmacie', 'clinique']:
        if mot in services:
            mots_cles.append(mot)
            data['services_populaires'][mot] = data['services_populaires'].get(mot, 0) + 1
    
    statut = prospect.get('Statut', '')
    if statut == 'cree' or statut == 'livre':
        data['reussites'].append({
            'date': datetime.datetime.now().isoformat(),
            'services': mots_cles,
            'entreprise': prospect.get('Entreprise', '')
        })
    elif statut == 'echec':
        data['echecs'].append({
            'date': datetime.datetime.now().isoformat(),
            'raison': services[:100]
        })
    
    DATA_LEARNING_FILE.write_text(json.dumps(data, indent=2), encoding='utf-8')


def get_service_learning(secteur):
    """Recupere les patterns appris pour un secteur"""
    init_learning()
    data = json.loads(DATA_LEARNING_FILE.read_text(encoding='utf-8'))
    
    patterns = {
        'elements': [],
        'prix_moyens': {},
        'success_rate': 0
    }
    
    total = len(data['reussites']) + len(data['echecs'])
    if total > 0:
        patterns['success_rate'] = len(data['reussites']) / total * 100
    
    return patterns


def get_secteur_learning(texte):
    """Trouve le meilleur secteur pour un texte"""
    if not texte:
        return 'site_vitrine'
    
    texte_lower = texte.lower()
    
    if 'restaurant' in texte_lower or 'bar' in texte_lower or 'bouffe' in texte_lower or 'cuisine' in texte_lower:
        return 'restaurant'
    elif 'boutique' in texte_lower or 'magasin' in texte_lower or 'vetement' in texte_lower:
        return 'boutique'
    elif 'saas' in texte_lower or 'abonnement' in texte_lower or 'logiciel' in texte_lower:
        return 'saas'
    elif 'livraison' in texte_lower or 'commande' in texte_lower:
        return 'livraison'
    elif 'coiffure' in texte_lower or 'salon' in texte_lower:
        return 'coiffure'
    else:
        return 'site_vitrine'


def analyser_performance():
    """Analyse les performances et suggestions d'amelioration"""
    init_learning()
    data = json.loads(DATA_LEARNING_FILE.read_text(encoding='utf-8'))
    
    analyse = f"""
=== ANALYSE PERFORMANCE ===

Services populaires:
"""
    for service, count in sorted(data['services_populaires'].items(), key=lambda x: x[1], reverse=True)[:5]:
        analyse += f"  • {service}: {count} demandes\n"
    
    total = len(data['reussites']) + len(data['echecs'])
    taux = len(data['reussites']) / max(total, 1) * 100
    
    analyse += f"""
Taux de reussite: {taux:.1f}%
Clients satisfaits: {len(data['reussites'])}
"""

    suggestions = []
    if taux < 50:
        suggestions.append("Taux de conversion bas - revoir le script de qualification")
    
    services_counts = defaultdict(int)
    for service in data['services_populaires']:
        services_counts[service] += data['services_populaires'][service]
    
    return analyse


def get_template(type_msg, **kwargs):
    """Recupere un template aleatoire pour un type de message"""
    init_learning()
    patterns = json.loads(DATA_PATTERNS_FILE.read_text(encoding='utf-8'))
    
    if type_msg not in patterns:
        return None
    
    import random
    template = random.choice(patterns[type_msg])
    
    return template.format(**kwargs) if kwargs else template


def ajouter_reformulation(original, reformule):
    """Enregistre une reformulation qui a fonctionne"""
    init_learning()
    data = json.loads(DATA_LEARNING_FILE.read_text(encoding='utf-8'))
    
    data['reformulations'].append({
        'original': original,
        'reformule': reformule,
        'date': datetime.datetime.now().isoformat()
    })
    
    DATA_LEARNING_FILE.write_text(json.dumps(data, indent=2), encoding='utf-8')


def analyser_reponses_clients():
    """Analyse les reponses pour trouver des patterns"""
    init_learning()
    data = json.loads(DATA_LEARNING_FILE.read_text(encoding='utf-8'))
    
    mots_positifs = ['interesse', 'oui', 'ok', 'super', 'parfait', 'merci', 'great']
    mots_negatifs = ['cher', 'trop', 'non', 'revoir', 'peut-etre']
    
    stats = {
        'reponses_positives': 0,
        'reponses_negatives': 0,
        'keywords_efflcace': [],
        'keywords_echoue': []
    }
    
    for reussite in data['reussites']:
        msg = ' '.join(reussite.get('services', [])).lower()
        stats['reponses_positives'] += 1
    
    return stats


if __name__ == "__main__":
    init_learning()
    logger.info(analyser_performance())