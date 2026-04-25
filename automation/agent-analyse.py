"""
Agent Analyse - POWER ON.AI
Recherche approfondie sur les prospects interessés
Cree un prompt detaille pour le developpement
"""
import csv
import datetime
import logging
import os
from pathlib import Path

try:
    from docx import Document
except ImportError:
    logger.warning("python-docx non installe - installation en cours...")
    os.system("pip install python-docx")
    from docx import Document

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

from config import PROSPECTS_INTERESSES_FILE, PROMPTS_DIR, init_dirs


def get_prospects_a analyser():
    prospects = []
    if PROSPECTS_INTERESSES_FILE.exists():
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get('Statut', '').strip() != 'analyse':
                    prospects.append(row)
    return prospects


def analyser_prospect(prospect):
    entreprise = prospect.get('Entreprise', 'Entreprise')
    email = prospect.get('Email', '')
    telephone = prospect.get('Telephone', '')
    exigences = prospect.get('Exigences', '')

    logger.info(f"Analyse de: {entreprise}")

    prompt_data = {
        'entreprise': entreprise,
        'secteur': 'Services' ,
        'localisation': prospect.get('Adresse', 'Togo'),
        'exigences': exigences or 'Site webvitrine',
        'budget': 'Non defini',
        'timeline': '7 jours',
        'fonctionnalites': [
            'Page d\'accueil',
            'Page a propos',
            'Page services',
            'Formulaire de contact',
            'Design responsive'
        ],
        'style': 'Moderne et professionnel',
        'couleurs': 'Bleu et blanc',
        'objectifs': [
            'Augmenter la visibilite en ligne',
            'Generer des leads',
            'Presenterger les services'
        ]
    }

    return prompt_data


def creer_prompt_client(prompt_data):
    entreprise = prompt_data['entreprise']
    prompt_file = PROMPTS_DIR / f"prompt_{entreprise.lower().replace(' ', '_')}.docx"
    
    doc = Document()
    doc.add_heading(f'Prompt Client - {entreprise}', 0)
    
    doc.add_heading('Entreprise', level=1)
    doc.add_paragraph(f"- Nom: {prompt_data['entreprise']}")
    doc.add_paragraph(f"- Secteur: {prompt_data['secteur']}")
    doc.add_paragraph(f"- Localisation: {prompt_data['localisation']}")
    
    doc.add_heading('Besoins', level=1)
    for exigence in prompt_data['exigences'].split(','):
        doc.add_paragraph(f"- {exigence.strip()}")
    
    doc.add_heading('Contraintes', level=1)
    doc.add_paragraph(f"- Budget: {prompt_data['budget']}")
    doc.add_paragraph(f"- Timeline: {prompt_data['timeline']}")
    
    doc.add_heading('Fonctionnalites Requises', level=1)
    for i, func in enumerate(prompt_data['fonctionnalites'], 1):
        doc.add_paragraph(f"{i}. {func}")
    
    doc.add_heading('Design', level=1)
    doc.add_paragraph(f"- Style prefere: {prompt_data['style']}")
    doc.add_paragraph(f"- Couleurs: {prompt_data['couleurs']}")
    
    doc.add_heading('Objectifs', level=1)
    for obj in prompt_data['objectifs']:
        doc.add_paragraph(f"- {obj}")
    
    doc.save(prompt_file)
    return prompt_file


def mettre_a_jour_statut(entreprise, nouveau_statut):
    lignes = []
    if PROSPECTS_INTERESSES_FILE.exists():
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get('Entreprise', '').strip() == entreprise:
                    row['Statut'] = nouveau_statut
                lignes.append(row)
        
        with open(PROSPECTS_INTERESSES_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=lignes[0].keys())
            writer.writeheader()
            writer.writerows(lignes)


def run_analyse() -> None:
    init_dirs()
    logger.info("Agent Analyse demarre")

    prospects = get_prospects_a analyser()
    logger.info(f"{len(prospects)} prospects a analyser")

    for prospect in prospects:
        entreprise = prospect.get('Entreprise', '')

        prompt_data = analyser_prospect(prospect)
        prompt_file = creer_prompt_client(prompt_data)

        mettre_a_jour_statut(entreprise, 'analyse')
        logger.info(f"Prompt cree: {prompt_file.name}")

    logger.info("Agent Analyse termine")


if __name__ == "__main__":
    run_analyse()