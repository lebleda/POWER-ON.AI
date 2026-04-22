"""
Agent Analyse - POWER ON.AI
Recherche approfondie sur client interesse
Cree prompt_client.md
"""

import csv
import datetime
from pathlib import Path

from config import PROSPECTS_INTERESSES_FILE, PROSPECTS_FILE, PROMPTS_DIR

def get_prospects_interesses():
    prospects = []
    if PROSPECTS_INTERESSES_FILE.exists():
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get('Statut', '').strip() == 'interesse':
                    prospects.append(row)
    return prospects

def generer_prompt_client(nom_entreprise, besoins, contraintes):
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    nom_fichier = f"prompt_{nom_entreprise.replace(' ', '_')}_{date}.md"
    
    prompt_content = f"""# Prompt Client - POWER ON.AI

## Informations Entreprise
- Nom: {nom_entreprise}
- Secteur: [A definir]
- Localisation: [A definir]
- Date: {date}

## Besoins Identifies
{besoins}

## Contraintes
{contraintes}

## Fonctionnalites Requises
1. [Fonctionnalite 1]
2. [Fonctionnalite 2]
3. [Fonctionnalite 3]

## Design
- Style: Moderne, professionnel
- Couleurs: [A definir selon entreprise]
- Responsive: Oui

## Objectifs
- Augmenter la visibilite en ligne
- Automatiser les processus
- Generer des leads/clients

## Livrable Attendu
- Site web / SaaS / Application
- Code source sur GitHub
- Site deploye sur Vercel

---
POWER ON.AI - Generation automatique
"""

    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)
    filepath = PROMPTS_DIR / nom_fichier
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(prompt_content)
    
    return filepath

def update_statut(nom_entreprise, nouveau_statut):
    if PROSPECTS_FILE.exists():
        lignes = []
        with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get('Entreprise', '') == nom_entreprise:
                    row['Statut'] = nouveau_statut
                lignes.append(row)
        
        with open(PROSPECTS_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=lignes[0].keys())
            writer.writeheader()
            writer.writerows(lignes)

def run_analyse():
    print(f"[{datetime.datetime.now()}] Agent Analyse demarre")
    
    prospects = get_prospects_interesses()
    
    if not prospects:
        print("  Aucun prospect interesse - en attente")
        return
    
    for prospect in prospects:
        nom = prospect.get('Entreprise', 'Client')
        besoins = prospect.get('Exigences', 'Site web standard')
        
        filepath = generer_prompt_client(nom, besoins, "Budget: flexible")
        print(f"  ✓ Prompt cree: {filepath.name}")
        
        update_statut(nom, "analyse")
    
    print(f"[{datetime.datetime.now()}] Agent Analyse termine")

if __name__ == "__main__":
    run_analyse()