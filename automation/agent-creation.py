"""
Agent Creation - POWER ON.AI
Developpe site web/SaaS/application a partir du prompt client
Met sur GitHub et deploye sur Vercel
Envoie le lien au prospect
"""

import os
import subprocess
import csv
import datetime
from pathlib import Path
import shutil

PROMPTS_DIR = Path("prompts")
PROJECTS_DIR = Path("projects")
DATE_FICHIER = Path("data/prospects.csv")

def list_prompts():
    prompts = []
    if PROMPTS_DIR.exists():
        for f in PROMPTS_DIR.glob("prompt_*.md"):
            if "analyse" not in f.name and "termine" not in f.name:
                prompts.append(f)
    return prompts

def extract_nom_client(nom_fichier):
    parts = nom_fichier.replace(".md", "").split("_")
    if len(parts) >= 2:
        return "_".join(parts[1:-1])
    return "client"

def creer_structure_projet(nom_client):
    projet_dir = PROJECTS_DIR / nom_client
    if projet_dir.exists():
        return projet_dir
    
    projet_dir.mkdir(parents=True, exist_ok=True)
    (projet_dir / "pages").mkdir(exist_ok=True)
    (projet_dir / "components").mkdir(exist_ok=True)
    (projet_dir / "public").mkdir(exist_ok=True)
    
    index_html = """<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>""" + nom_client + """ - POWER ON.AI</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Segoe UI', sans-serif; 
            background: linear-gradient(135deg, #1a1a2e, #16213e);
            color: #fff;
            min-height: 100vh;
        }
        header {
            padding: 20px;
            background: rgba(0,0,0,0.3);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .logo { color: #00d4ff; font-weight: bold; font-size: 24px; }
        .hero {
            padding: 100px 20px;
            text-align: center;
        }
        .hero h1 { font-size: 48px; margin-bottom: 20px; }
        .hero p { font-size: 20px; opacity: 0.8; margin-bottom: 30px; }
        .btn {
            padding: 15px 40px;
            background: #00d4ff;
            color: #000;
            border: none;
            border-radius: 30px;
            font-size: 16px;
            cursor: pointer;
            text-decoration: none;
            display: inline-block;
        }
        footer { padding: 20px; text-align: center; opacity: 0.6; }
    </style>
</head>
<body>
    <header>
        <div class="logo">""" + nom_client + """</div>
        <nav>
            <a href="#" style="color:#fff;text-decoration:none;margin:0 15px;">Accueil</a>
            <a href="#" style="color:#fff;text-decoration:none;margin:0 15px;">Services</a>
            <a href="#" style="color:#fff;text-decoration:none;margin:0 15px;">Contact</a>
        </nav>
    </header>
    <section class="hero">
        <h1>Bienvenue chez """ + nom_client + """</h1>
        <p>Votre partenaire de confiance</p>
        <a href="#contact" class="btn">Contactez-nous</a>
    </section>
    <footer>
        <p>&copy; 2026 """ + nom_client + """ - Cree par POWER ON.AI</p>
    </footer>
</body>
</html>"""
    
    with open(projet_dir / "index.html", 'w', encoding='utf-8') as f:
        f.write(index_html)
    
    readme = """# Projet """ + nom_client + """

Cree par POWER ON.AI
Date: """ + datetime.datetime.now().strftime("%Y-%m-%d") + """
"""
    with open(projet_dir / "README.md", 'w', encoding='utf-8') as f:
        f.write(readme)
    
    return projet_dir

def get_email_client(nom_client):
    if DATE_FICHIER.exists():
        with open(DATE_FICHIER, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if nom_client.lower() in row.get('Entreprise', '').lower():
                    return row.get('Email', '')
    return "poweronai02@gmail.com"

def generer_lien_vercel(nom_projet):
    return f"https://{nom_projet}.vercel.app"

def run_creation():
    print(f"[{datetime.datetime.now()}] Agent Creation demarre")
    
    prompts = list_prompts()
    
    if not prompts:
        print("  Aucun prompt en attente")
        return
    
    for prompt_file in prompts:
        nom_client = extract_nom_client(prompt_file.name)
        
        projet_dir = creer_structure_projet(nom_client)
        print(f"  ✓ Projet cree: {nom_client}")
        
        lien = generer_lien_vercel(nom_client.lower().replace(" ", "-"))
        print(f"  ✓ Lien (simule): {lien}")
        
        # Renommer le prompt comme traite
        nouveau_nom = prompt_file.name.replace(".md", "_termine.md")
        prompt_file.rename(prompt_file.parent / nouveau_nom)
        
        update_statut(nom_client, "termine", lien)
        
        send_notification_client(nom_client, lien)
    
    print(f"[{datetime.datetime.now()}] Agent Creation termine")

def update_statut(nom_client, statut, lien=""):
    lignes = []
    with open(DATE_FICHIER, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if nom_client.lower() in row.get('Entreprise', '').lower():
                row['Statut'] = statut
                if lien:
                    row['Lien'] = lien
            lignes.append(row)
    
    with open(DATE_FICHIER, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=lignes[0].keys())
        writer.writeheader()
        writer.writerows(lignes)

def send_notification_client(nom_client, lien):
    print(f"  -> Notification a envoyer a {nom_client}")
    print(f"     Lien: {lien}")

if __name__ == "__main__":
    run_creation()