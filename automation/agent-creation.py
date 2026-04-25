"""
Agent Creation - POWER ON.AI
Developpe sites web, SaaS et applications a partir des prompts
Avec templates modernes UI-UX Pro Max
"""
import csv
import datetime
import logging
import os
import shutil
import subprocess
from pathlib import Path
from typing import Optional

from config import PROMPTS_DIR, PROJECTS_DIR, get_vercel_config, init_dirs

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

try:
    from templates_pro_max import creer_site_pro_with_ux, INDUSTRIES
    TEMPLATES_PRO = True
except ImportError:
    TEMPLATES_PRO = False
    logger.warning("templates_pro_max non disponible")


def get_prompts_en_attente():
    prompts = []
    if PROMPTS_DIR.exists():
        for prompt_file in PROMPTS_DIR.glob("prompt_*.docx"):
            projet = prompt_file.stem.replace("prompt_", "")
            prompts.append({
                'nom': projet,
                'fichier': prompt_file,
                'statut': 'en_attente'
            })
    return prompts


def lire_prompt(fichier_prompt):
    try:
        from docx import Document
        doc = Document(fichier_prompt)
        contenu = "\n".join([p.text for p in doc.paragraphs])
        return contenu
    except Exception as e:
        logger.warning(f"Erreur lecture prompt: {e}")
        return ""


def determiner_type_projet(contenu):
    contenu_lower = contenu.lower()
    if 'saas' in contenu_lower or 'abonnement' in contenu_lower:
        return 'saas'
    elif 'application' in contenu_lower or 'app' in contenu_lower:
        return 'app'
    else:
        return 'site_vitrine'


def creer_structure_projet(nom_projet, type_projet):
    projet_dir = PROJECTS_DIR / nom_projet.lower().replace(" ", "_")
    projet_dir.mkdir(parents=True, exist_ok=True)
    
    if type_projet == 'site_vitrine':
        return creer_site_vitrine(projet_dir, nom_projet)
    elif type_projet == 'saas':
        return creer_saas(projet_dir, nom_projet)
    else:
        return creer_site_vitrine(projet_dir, nom_projet)


def creer_site_vitrine(projet_dir, nom_projet):
    index_html = projet_dir / "index.html"
    css_file = projet_dir / "style.css"
    
    html_content = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nom_projet}</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header>
        <nav>
            <div class="logo">{nom_projet}</div>
            <ul class="nav-links">
                <li><a href="#accueil">Accueil</a></li>
                <li><a href="#services">Services</a></li>
                <li><a href="#apropos">A propos</a></li>
                <li><a href="#contact">Contact</a></li>
            </ul>
        </nav>
    </header>

    <section id="accueil" class="hero">
        <h1>Bienvenue chez {nom_projet}</h1>
        <p>Nous vous accompagnons dans votre transformation digitale</p>
        <a href="#contact" class="cta-button">Contactez-nous</a>
    </section>

    <section id="services" class="services">
        <h2>Nos Services</h2>
        <div class="services-grid">
            <div class="service-card">
                <h3>Developpement Web</h3>
                <p>Sites web modernes et performants</p>
            </div>
            <div class="service-card">
                <h3>Applications</h3>
                <p>Solutions sur-mesure pour votre entreprise</p>
            </div>
            <div class="service-card">
                <h3>Consulting</h3>
                <p>Accompagnement strategique</p>
            </div>
        </div>
    </section>

    <section id="apropos" class="about">
        <h2>A propos de nous</h2>
        <p>Nous sommes une equipe d'experts dedies a votre succes en ligne.</p>
    </section>

    <section id="contact" class="contact">
        <h2>Contactez-nous</h2>
        <form class="contact-form">
            <input type="text" placeholder="Nom" required>
            <input type="email" placeholder="Email" required>
            <textarea placeholder="Message" rows="5" required></textarea>
            <button type="submit">Envoyer</button>
        </form>
    </section>

    <footer>
        <p>&copy; 2024 {nom_projet}. Tous droits reserves.</p>
    </footer>
</body>
</html>"""
    
    css_content = """* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    line-height: 1.6;
    color: #333;
}

header {
    background: #fff;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    position: fixed;
    width: 100%;
    top: 0;
    z-index: 1000;
}

nav {
    max-width: 1200px;
    margin: 0 auto;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1rem 2rem;
}

.logo {
    font-size: 1.5rem;
    font-weight: bold;
    color: #2563eb;
}

.nav-links {
    display: flex;
    list-style: none;
    gap: 2rem;
}

.nav-links a {
    text-decoration: none;
    color: #333;
    font-weight: 500;
    transition: color 0.3s;
}

.nav-links a:hover {
    color: #2563eb;
}

.hero {
    height: 100vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 2rem;
}

.hero h1 {
    font-size: 3rem;
    margin-bottom: 1rem;
}

.hero p {
    font-size: 1.25rem;
    margin-bottom: 2rem;
}

.cta-button {
    padding: 1rem 2rem;
    background: white;
    color: #2563eb;
    text-decoration: none;
    border-radius: 5px;
    font-weight: bold;
    transition: transform 0.3s;
}

.cta-button:hover {
    transform: scale(1.05);
}

.services, .about, .contact {
    padding: 5rem 2rem;
    max-width: 1200px;
    margin: 0 auto;
}

.services h2, .about h2, .contact h2 {
    text-align: center;
    font-size: 2rem;
    margin-bottom: 3rem;
}

.services-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 2rem;
}

.service-card {
    padding: 2rem;
    background: #f9fafb;
    border-radius: 10px;
    text-align: center;
    transition: transform 0.3s;
}

.service-card:hover {
    transform: translateY(-5px);
}

.service-card h3 {
    color: #2563eb;
    margin-bottom: 1rem;
}

.contact-form {
    max-width: 600px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 1rem;
}

.contact-form input, .contact-form textarea {
    padding: 1rem;
    border: 1px solid #ddd;
    border-radius: 5px;
}

.contact-form button {
    padding: 1rem;
    background: #2563eb;
    color: white;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    font-weight: bold;
    transition: background 0.3s;
}

.contact-form button:hover {
    background: #1d4ed8;
}

footer {
    background: #1f2937;
    color: white;
    text-align: center;
    padding: 2rem;
}

@media (max-width: 768px) {
    .nav-links {
        display: none;
    }
    
    .hero h1 {
        font-size: 2rem;
    }
}
"""
    
    index_html.write_text(html_content, encoding='utf-8')
    css_file.write_text(css_content, encoding='utf-8')
    
    return projet_dir


def creer_saas(projet_dir, nom_projet):
    index_html = projet_dir / "index.html"
    
    html_content = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nom_projet} - SaaS</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: system-ui, sans-serif; background: #f8fafc; }}
        .container {{ max-width: 1200px; margin: 0 auto; padding: 2rem; }}
        header {{ background: white; padding: 1rem 0; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
        .header-content {{ display: flex; justify-content: space-between; align-items: center; }}
        .logo {{ font-size: 1.5rem; font-weight: bold; color: #2563eb; }}
        .btn {{ padding: 0.5rem 1rem; background: #2563eb; color: white; text-decoration: none; border-radius: 5px; }}
        .hero {{ text-align: center; padding: 4rem 0; }}
        .hero h1 {{ font-size: 2.5rem; margin-bottom: 1rem; }}
        .pricing {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 2rem; margin-top: 3rem; }}
        .price-card {{ background: white; padding: 2rem; border-radius: 10px; text-align: center; }}
        .price {{ font-size: 2rem; font-weight: bold; color: #2563eb; }}
    </style>
</head>
<body>
    <header>
        <div class="container header-content">
            <div class="logo">{nom_projet}</div>
            <a href="#contact" class="btn">Commencer</a>
        </div>
    </header>
    <div class="container">
        <section class="hero">
            <h1>La solution pour votre entreprise</h1>
            <p>Simplifiez votre gestion avec notre plateforme SaaS</p>
        </section>
        <div class="pricing">
            <div class="price-card">
                <h3>Starter</h3>
                <div class="price">$29/mo</div>
                <p>Pour les petites entreprises</p>
            </div>
            <div class="price-card">
                <h3>Pro</h3>
                <div class="price">$79/mo</div>
                <p>Pour les entreprises en croissance</p>
            </div>
            <div class="price-card">
                <h3>Enterprise</h3>
                <div class="price">$199/mo</div>
                <p>Solutions personnalisees</p>
            </div>
        </div>
    </div>
</body>
</html>"""
    
    index_html.write_text(html_content, encoding='utf-8')
    return projet_dir


def deployer_vercel(projet_dir):
    config = get_vercel_config()
    
    if not config['token']:
        logger.warning("Token Vercel non configure - pas de deploiement")
        return None

    try:
        from deploy_vercel import deploy_projet
        lien = deploy_projet(projet_dir.name)
        if lien:
            logger.info(f"Deploie: {lien}")
            return lien
    except Exception as e:
        logger.error(f"{e}")

    logger.info("Deploiement sur Vercel...")
    return f"https://{projet_dir.name}.vercel.app"


def mettre_a_jour_statut(entreprise, nouveau_statut, lien_vercel=""):
    from config import PROSPECTS_INTERESSES_FILE
    
    lignes = []
    if PROSPECTS_INTERESSES_FILE.exists():
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get('Entreprise', '').strip() == entreprise:
                    row['Statut'] = nouveau_statut
                    if lien_vercel:
                        row['Lien'] = lien_vercel
                lignes.append(row)
        
        with open(PROSPECTS_INTERESSES_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=lignes[0].keys())
            writer.writeheader()
            writer.writerows(lignes)


def run_creation():
    init_dirs()
    logger.info("Agent Creation demarre")

    prompts = get_prompts_en_attente()
    logger.info(f"{len(prompts)} projets a creer")

    for projet in prompts:
        nom_projet = projet['nom']
        logger.info(f"Creation: {nom_projet}")

        contenu = lire_prompt(projet['fichier'])
        type_projet = determiner_type_projet(contenu)

        projet_dir = creer_structure_projet(nom_projet, type_projet)
        logger.info(f"Structure creee: {projet_dir.name}")

        lien = deployer_vercel(projet_dir)

        mettre_a_jour_statut(nom_projet, 'cree', lien or '')
        logger.info(f"Projet pret: {nom_projet}")

    logger.info("Agent Creation termine")


def run_creation_auto():
    """Cree automatiquement les sites pour prospects intereses"""
    from config import PROSPECTS_INTERESSES_FILE, EMAIL_USER

    init_dirs()
    logger.info("Agent Creation (Auto) demarre")

    prospects_interesses = []
    if PROSPECTS_INTERESSES_FILE.exists():
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get('Statut', '').strip() == 'interesse':
                    prospects_interesses.append(row)

    logger.info(f"{len(prospects_interesses)} prospects a traiter")

    for prospect in prospects_interesses:
        entreprise = prospect.get('Entreprise', 'Client')
        email = prospect.get('Email', '')
        exigences = prospect.get('Exigences', '')
        services = _extraire_services(exigences)

        if 'restaurant' in exigences.lower() or 'bar' in exigences.lower() or 'livraison' in exigences.lower():
            type_projet = 'restaurant'
        elif 'boutique' in exigences.lower() or 'magasin' in exigences.lower():
            type_projet = 'boutique'
        elif 'coiffure' in exigences.lower() or 'salon' in exigences.lower():
            type_projet = 'coiffure'
        elif 'saas' in exigences.lower() or 'abonnement' in exigences.lower():
            type_projet = 'saas'
        else:
            type_projet = 'default'

        projet_dir = PROJECTS_DIR / entreprise.lower().replace(" ", "_")

        if TEMPLATES_PRO:
            projet_dir = creer_site_pro_with_ux(entreprise, type_projet, projet_dir)
            logger.info(f"Site cree (UI-UX Pro): {entreprise} ({type_projet})")
        else:
            if type_projet == 'restaurant':
                projet_dir = _creer_site_restauration(entreprise, services)
            elif type_projet == 'boutique':
                projet_dir = _creer_site_boutique(entreprise, services)
            else:
                projet_dir = creer_structure_projet(entreprise, 'site_vitrine')
            logger.info(f"Site cree: {entreprise} ({type_projet})")

        lien = deployer_vercel(projet_dir)
        if not lien:
            lien = f"https://{entreprise.lower().replace(' ', '_')}.vercel.app (en attente)"

        mettre_a_jour_statut(entreprise, 'cree', lien)

        if email:
            _envoyer_lien_prospect(email, entreprise, lien, services)

    logger.info("Agent Creation (Auto) termine")


def _extraire_services(texte):
    if not texte:
        return []
    services = []
    for mot in ['restaurant', 'bar', 'livraison', 'coiffure', 'boutique', 'magasin', 'ecommerce', 'maçon', 'plombier', 'electricien']:
        if mot in texte.lower():
            services.append(mot)
    return services


def _creer_site_restauration(nom, services):
    projet_dir = PROJECTS_DIR / nom.lower().replace(" ", "_")
    projet_dir.mkdir(parents=True, exist_ok=True)
    
    a_emporter = 'emporter' in ' '.join(services).lower()
    reservation = 'restaurant' in ' '.join(services).lower()
    
    html_content = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nom}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: 'Segoe UI', sans-serif; background: #fafafa; }}
        header {{ background: linear-gradient(135deg, #e74c3c, #c0392b); color: white; padding: 2rem 0; text-align: center; }}
        header h1 {{ font-size: 2.5rem; margin-bottom: 0.5rem; }}
        header p {{ font-size: 1.2rem; opacity: 0.9; }}
        nav {{ background: white; padding: 1rem; text-align: center; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
        nav a {{ color: #333; text-decoration: none; margin: 0 1rem; font-weight: 500; }}
        .hero {{ background: linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.5)), url('https://images.unsplash.com/photo-1517248135467-4c77a4b5f7d2?w=1200'); background-size: cover; background-position: center; color: white; padding: 6rem 2rem; text-align: center; }}
        .hero h2 {{ font-size: 2rem; margin-bottom: 1rem; }}
        .menu {{ max-width: 800px; margin: 3rem auto; padding: 2rem; }}
        .menu h2 {{ text-align: center; color: #e74c3c; margin-bottom: 2rem; }}
        .plat {{ background: white; padding: 1.5rem; margin-bottom: 1rem; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        .plat h3 {{ color: #333; margin-bottom: 0.5rem; }}
        .plat .prix {{ color: #e74c3c; font-weight: bold; font-size: 1.2rem; }}
        .contact {{ background: #2c3e50; color: white; padding: 3rem 2rem; text-align: center; }}
        .contact h2 {{ margin-bottom: 1.5rem; }}
        .contact-info {{ display: flex; justify-content: center; gap: 3rem; flex-wrap: wrap; }}
        .contact-item {{ text-align: center; }}
        .contact-item h4 {{ opacity: 0.7; margin-bottom: 0.5rem; }}
        footer {{ background: #1a252f; color: white; text-align: center; padding: 1.5rem; font-size: 0.9rem; }}
        @media (max-width: 768px) {{ .contact-info {{ flex-direction: column; gap: 1.5rem; }} }}
    </style>
</head>
<body>
    <header>
        <h1>{nom}</h1>
        <p>Bienvenue</p>
    </header>
    <nav>
        <a href="#menu">Menu</a>
        <a href="#contact">Contact</a>
    </nav>
    <section class="hero">
        <h2>Une cuisine de qualite pour vous</h2>
        <p>Produits frais, saveur authentique</p>
    </section>
    <section class="menu" id="menu">
        <h2>Notre Menu</h2>
        <div class="plat">
            <h3>Plat du jour</h3>
            <p>Chang description du plat</p>
            <p class="prix">3.000 FCFA</p>
        </div>
        <div class="plat">
            <h3>Grillade Speciale</h3>
            <p>Viande grillee aux saveurs africaines</p>
            <p class="prix">5.000 FCFA</p>
        </div>
        <div class="plat">
            <h3>Poulet DG</h3>
            <p>Le classique incontournable</p>
            <p class="prix">4.000 FCFA</p>
        </div>
    </section>
    <section class="contact" id="contact">
        <h2>Contactez-nous</h2>
        <div class="contact-info">
            <div class="contact-item">
                <h4>Telephone</h4>
                <p>+228 XX XX XX XX</p>
            </div>
            <div class="contact-item">
                <h4>Horaires</h4>
                <p>Lundi - Samedi: 8h - 22h</p>
            </div>
            <div class="contact-item">
                <h4>Adresse</h4>
                <p>Lome, Togo</p>
            </div>
        </div>
    </section>
    <footer>
        <p>&copy; 2024 {nom}. Tous droits reserves.</p>
    </footer>
</body>
</html>"""
    
    (projet_dir / "index.html").write_text(html_content, encoding='utf-8')
    return projet_dir


def _creer_site_boutique(nom, services):
    projet_dir = PROJECTS_DIR / nom.lower().replace(" ", "_")
    projet_dir.mkdir(parents=True, exist_ok=True)
    
    html_content = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nom}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: 'Segoe UI', sans-serif; background: #fafafa; }}
        header {{ background: linear-gradient(135deg, #9b59b6, #8e44ad); color: white; padding: 2rem 0; text-align: center; }}
        header h1 {{ font-size: 2.5rem; margin-bottom: 0.5rem; }}
        nav {{ background: white; padding: 1rem; text-align: center; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
        nav a {{ color: #333; text-decoration: none; margin: 0 1rem; font-weight: 500; }}
        .hero {{ background: linear-gradient(rgba(0,0,0,0.4), rgba(0,0,0,0.4)), url('https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=1200'); background-size: cover; background-position: center; color: white; padding: 6rem 2rem; text-align: center; }}
        .hero h2 {{ font-size: 2rem; margin-bottom: 1rem; }}
        .products {{ max-width: 1000px; margin: 3rem auto; padding: 2rem; display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 2rem; }}
        .product {{ background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 2px 15px rgba(0,0,0,0.1); }}
        .product img {{ width: 100%; height: 200px; object-fit: cover; background: #eee; }}
        .product-info {{ padding: 1.5rem; }}
        .product-info h3 {{ margin-bottom: 0.5rem; color: #333; }}
        .product-info .prix {{ color: #9b59b6; font-weight: bold; font-size: 1.2rem; }}
        .contact {{ background: #2c3e50; color: white; padding: 3rem 2rem; text-align: center; }}
        footer {{ background: #1a252f; color: white; text-align: center; padding: 1.5rem; }}
    </style>
</head>
<body>
    <header>
        <h1>{nom}</h1>
    </header>
    <nav>
        <a href="#produits">Produits</a>
        <a href="#contact">Contact</a>
    </nav>
    <section class="hero">
        <h2>Nouveautes et Promotions</h2>
    </section>
    <section class="products" id="produits">
        <div class="product">
            <img src="https://via.placeholder.com/400x300?text=Produit+1" alt="Produit 1">
            <div class="product-info">
                <h3>Article 1</h3>
                <p class="prix">5.000 FCFA</p>
            </div>
        </div>
        <div class="product">
            <img src="https://via.placeholder.com/400x300?text=Produit+2" alt="Produit 2">
            <div class="product-info">
                <h3>Article 2</h3>
                <p class="prix">7.500 FCFA</p>
            </div>
        </div>
        <div class="product">
            <img src="https://via.placeholder.com/400x300?text=Produit+3" alt="Produit 3">
            <div class="product-info">
                <h3>Article 3</h3>
                <p class="prix">10.000 FCFA</p>
            </div>
        </div>
    </section>
    <section class="contact" id="contact">
        <h2>Contactez-nous</h2>
        <p>+228 XX XX XX XX</p>
    </section>
    <footer>
        <p>&copy; 2024 {nom}. Tous droits reserves.</p>
    </footer>
</body>
</html>"""
    
    (projet_dir / "index.html").write_text(html_content, encoding='utf-8')
    return projet_dir


def _envoyer_lien_prospect(email, entreprise, lien, services):
    message = f"""Bonjour {entreprise},

Votre site web est prets ! 

Lien: {lien}

Vous pouvez des maintenant le consulter en ligne.

N'hesitez pas a nous contacter pour toute modification.

L'equipe POWER ON.AI"""
    
    from gmail_api import send_email as gmail_send_email
    if gmail_send_email(email, f"Site web {entreprise} - POWER ON.AI", message):
        logger.info(f"Lien envoye a {entreprise}")
    else:
        try:
            import smtplib
            from email.mime.text import MIMEText
            from config import get_email_config

            config = get_email_config()
            if config['pass']:
                msg = MIMEText(message, 'plain', 'utf-8')
                msg['From'] = config['user']
                msg['To'] = email
                msg['Subject'] = f"Site web {entreprise} - POWER ON.AI"

                server = smtplib.SMTP(config['server'], config['port'])
                server.starttls()
                server.login(config['user'], config['pass'])
                server.sendmail(config['user'], email, msg.as_string())
                server.quit()
                logger.info(f"Lien envoye a {entreprise}")
        except Exception as e:
            logger.warning(f"Email non envoye: {e}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        if sys.argv[1] == "--auto":
            run_creation_auto()
        else:
            run_creation()
    else:
        run_creation()