"""
Templates Modernes - POWER ON.AI
Sites web avec animations et design moderne
Inspire de web-skills et modernes UI patterns
"""

from pathlib import Path

FONTS = {
    "primary": "'Outfit', 'Segoe UI', sans-serif",
    "accent": "'Playfair Display', serif"
}

COLORS = {
    "restaurant": {"primary": "#e74c3c", "secondary": "#c0392b", "accent": "#f39c12", "bg": "#fafafa"},
    "boutique": {"primary": "#9b59b6", "secondary": "#8e44ad", "accent": "#e91e63", "bg": "#fafafa"},
    "coiffure": {"primary": "#ff6b6b", "secondary": "#ee5a5a", "accent": "#ffd93d", "bg": "#fff5f5"},
    "saas": {"primary": "#4f46e5", "secondary": "#3730a3", "accent": "#06b6d4", "bg": "#f8fafc"},
    "default": {"primary": "#4f46e5", "secondary": "#3730a3", "accent": "#06b6d4", "bg": "#fafafa"}
}


def get_modern_css(type_projet="default"):
    colors = COLORS.get(type_projet, COLORS["default"])
    
    return f"""
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');

* {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}}

:root {{
    --primary: {colors["primary"]};
    --secondary: {colors["secondary"]};
    --accent: {colors["accent"]};
    --dark: #1a1a2e;
    --light: #fafafa;
    --gray: #6b7280;
    --white: #ffffff;
}}

html {{
    scroll-behavior: smooth;
}}

body {{
    font-family: 'Outfit', 'Segoe UI', sans-serif;
    background: {colors.get("bg", "#fafafa")};
    color: var(--dark);
    line-height: 1.6;
    overflow-x: hidden;
}}

/* Loading Animation */
.loader {{
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: var(--white);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 9999;
    transition: opacity 0.5s, visibility 0.5s;
}}

.loader.hidden {{
    opacity: 0;
    visibility: hidden;
}}

.loader-spinner {{
    width: 50px;
    height: 50px;
    border: 4px solid #f3f3f3;
    border-top: 4px solid var(--primary);
    border-radius: 50%;
    animation: spin 1s linear infinite;
}}

@keyframes spin {{
    0% {{ transform: rotate(0deg); }}
    100% {{ transform: rotate(360deg); }}
}}

/* Header */
header {{
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(10px);
    z-index: 1000;
    transition: all 0.3s ease;
    box-shadow: 0 2px 20px rgba(0, 0, 0, 0.08);
}}

header.scrolled {{
    padding: 0.5rem 0;
    box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
}}

.nav-container {{
    max-width: 1200px;
    margin: 0 auto;
    padding: 1rem 2rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
}}

.logo {{
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--primary);
    text-decoration: none;
    transition: transform 0.3s;
}}

.logo:hover {{
    transform: scale(1.05);
}}

.nav-links {{
    display: flex;
    gap: 2rem;
    list-style: none;
}}

.nav-links a {{
    color: var(--dark);
    text-decoration: none;
    font-weight: 500;
    position: relative;
    transition: color 0.3s;
}}

.nav-links a::after {{
    content: '';
    position: absolute;
    bottom: -4px;
    left: 0;
    width: 0;
    height: 2px;
    background: var(--primary);
    transition: width 0.3s ease;
}}

.nav-links a:hover {{
    color: var(--primary);
}}

.nav-links a:hover::after {{
    width: 100%;
}}

/* Hero Section */
.hero {{
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 6rem 2rem 4rem;
    position: relative;
    overflow: hidden;
}}

.hero::before {{
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(135deg, rgba(79, 70, 229, 0.1), rgba(156, 39, 176, 0.1));
    z-index: 0;
}}

.hero-content {{
    position: relative;
    z-index: 1;
    max-width: 800px;
}}

.hero h1 {{
    font-size: clamp(2.5rem, 8vw, 4.5rem);
    font-weight: 700;
    margin-bottom: 1rem;
    opacity: 0;
    transform: translateY(30px);
    animation: fadeInUp 0.8s ease forwards;
}}

.hero p {{
    font-size: 1.25rem;
    color: var(--gray);
    margin-bottom: 2rem;
    opacity: 0;
    transform: translateY(30px);
    animation: fadeInUp 0.8s ease 0.2s forwards;
}}

@keyframes fadeInUp {{
    to {{
        opacity: 1;
        transform: translateY(0);
    }}
}}

.cta-button {{
    display: inline-block;
    padding: 1rem 2.5rem;
    background: linear-gradient(135deg, var(--primary), var(--secondary));
    color: white;
    text-decoration: none;
    border-radius: 50px;
    font-weight: 600;
    font-size: 1.1rem;
    transition: all 0.3s ease;
    box-shadow: 0 10px 30px rgba(79, 70, 229, 0.3);
    opacity: 0;
    transform: translateY(30px);
    animation: fadeInUp 0.8s ease 0.4s forwards;
}}

.cta-button:hover {{
    transform: translateY(-3px);
    box-shadow: 0 15px 40px rgba(79, 70, 229, 0.4);
}}

/* Sections */
section {{
    padding: 5rem 2rem;
}}

.section-container {{
    max-width: 1200px;
    margin: 0 auto;
}}

.section-title {{
    font-size: 2.5rem;
    font-weight: 700;
    text-align: center;
    margin-bottom: 3rem;
    position: relative;
}}

.section-title::after {{
    content: '';
    display: block;
    width: 60px;
    height: 4px;
    background: var(--primary);
    margin: 1rem auto 0;
    border-radius: 2px;
}}

/* Reveal Animation */
.reveal {{
    opacity: 0;
    transform: translateY(50px);
    transition: all 0.8s ease;
}}

.reveal.active {{
    opacity: 1;
    transform: translateY(0);
}}

/* Cards */
.card-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 2rem;
}}

.card {{
    background: var(--white);
    border-radius: 20px;
    overflow: hidden;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.08);
    transition: all 0.4s ease;
}}

.card:hover {{
    transform: translateY(-10px);
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
}}

/* Button */
.btn {{
    display: inline-block;
    padding: 0.75rem 1.5rem;
    background: var(--primary);
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s ease;
}}

.btn:hover {{
    background: var(--secondary);
    transform: translateY(-2px);
}}

/* Contact */
.contact {{
    background: linear-gradient(135deg, var(--dark), #16213e);
    color: white;
}}

.contact-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 3rem;
    max-width: 1000px;
    margin: 0 auto;
}}

.contact-item {{
    text-align: center;
}}

.contact-item h3 {{
    font-size: 1.25rem;
    margin-bottom: 1rem;
    color: var(--accent);
}}

.contact-item p {{
    color: rgba(255, 255, 255, 0.8);
}}

/* Form */
.contact-form {{
    max-width: 600px;
    margin: 0 auto;
}}

.form-group {{
    margin-bottom: 1.5rem;
}}

.form-group input,
.form-group textarea {{
    width: 100%;
    padding: 1rem;
    border: 2px solid transparent;
    border-radius: 10px;
    background: rgba(255, 255, 255, 0.1);
    color: white;
    font-size: 1rem;
    transition: all 0.3s ease;
}}

.form-group input:focus,
.form-group textarea:focus {{
    outline: none;
    border-color: var(--primary);
    background: rgba(255, 255, 255, 0.15);
}}

.form-group textarea {{
    min-height: 150px;
    resize: vertical;
}}

.form-group input::placeholder,
.form-group textarea::placeholder {{
    color: rgba(255, 255, 255, 0.5);
}}

/* Footer */
footer {{
    background: var(--dark);
    color: white;
    text-align: center;
    padding: 2rem;
}}

footer p {{
    opacity: 0.7;
}}

/* Mobile Menu */
.menu-toggle {{
    display: none;
    flex-direction: column;
    gap: 5px;
    cursor: pointer;
    padding: 0.5rem;
}}

.menu-toggle span {{
    width: 25px;
    height: 2px;
    background: var(--dark);
    transition: all 0.3s;
}}

@media (max-width: 768px) {{
    .nav-links {{
        position: fixed;
        top: 0;
        right: -100%;
        width: 70%;
        height: 100vh;
        background: white;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        gap: 2rem;
        transition: right 0.3s ease;
        box-shadow: -10px 0 30px rgba(0, 0, 0, 0.1);
    }}
    
    .nav-links.active {{
        right: 0;
    }}
    
    .menu-toggle {{
        display: flex;
    }}
    
    .hero h1 {{
        font-size: 2.5rem;
    }}
    
    section {{
        padding: 3rem 1rem;
    }}
}}
"""


def get_animations_js():
    return """
<script>
// Loading Animation
window.addEventListener('load', function() {
    const loader = document.querySelector('.loader');
    if (loader) {
        setTimeout(() => {
            loader.classList.add('hidden');
        }, 1000);
    }
});

// Header Scroll Effect
window.addEventListener('scroll', function() {
    const header = document.querySelector('header');
    if (window.scrollY > 50) {
        header.classList.add('scrolled');
    } else {
        header.classList.remove('scrolled');
    }
});

// Reveal Animation on Scroll
const revealElements = document.querySelectorAll('.reveal');

const revealOnScroll = () => {
    const windowHeight = window.innerHeight;
    const revealPoint = 150;
    
    revealElements.forEach(element => {
        const elementTop = element.getBoundingClientRect().top;
        if (elementTop < windowHeight - revealPoint) {
            element.classList.add('active');
        }
    });
};

window.addEventListener('scroll', revealOnScroll);
window.addEventListener('load', revealOnScroll);

// Mobile Menu Toggle
const menuToggle = document.querySelector('.menu-toggle');
const navLinks = document.querySelector('.nav-links');

if (menuToggle && navLinks) {
    menuToggle.addEventListener('click', () => {
        navLinks.classList.toggle('active');
    });
}

// Smooth Scroll for Links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});

// Form Validation
const form = document.querySelector('.contact-form');
if (form) {
    form.addEventListener('submit', function(e) {
        e.preventDefault();
        const inputs = form.querySelectorAll('input, textarea');
        let valid = true;
        
        inputs.forEach(input => {
            if (!input.value.trim()) {
                valid = false;
                input.style.borderColor = '#e74c3c';
            } else {
                input.style.borderColor = '#4f46e5';
            }
        });
        
        if (valid) {
            alert('Merci! Nous vous contacterons bientôt.');
            form.reset();
        }
    });
}
</script>
"""


def creer_site_restauration_moderne(nom, services, projet_dir):
    projet_dir.mkdir(parents=True, exist_ok=True)
    """Cree un site restaurant moderne avec animations"""
    colors = COLORS["restaurant"]
    phone = "+228 XX XX XX XX"
    
    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nom} - Restaurant</title>
    <meta name="description" content="{nom} - Restaurant a Lome, Togo. Cuisine authentique, produits frais.">
    <style>
{get_modern_css("restaurant")}
    .hero {{
        background: linear-gradient(135deg, rgba(231, 76, 60, 0.95), rgba(192, 57, 43, 0.9)),
                    url('https://images.unsplash.com/photo-1517248135467-4c77a4b5f7d2?w=1920') center/cover;
    }}
    .menu-item {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1.5rem;
        background: white;
        border-radius: 15px;
        margin-bottom: 1rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.05);
        transition: all 0.3s ease;
    }}
    .menu-item:hover {{
        transform: translateX(10px);
        box-shadow: 0 8px 30px rgba(0,0,0,0.1);
    }}
    .menu-item-name {{
        font-weight: 600;
        font-size: 1.2rem;
    }}
    .menu-item-desc {{
        color: #6b7280;
        font-size: 0.9rem;
        margin-top: 0.25rem;
    }}
    .menu-item-price {{
        font-size: 1.3rem;
        font-weight: 700;
        color: #e74c3c;
    }}
    .features {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 2rem;
        margin-top: 2rem;
    }}
    .feature {{
        text-align: center;
        padding: 2rem;
        background: white;
        border-radius: 20px;
        transition: all 0.3s ease;
    }}
    .feature:hover {{
        transform: translateY(-5px);
    }}
    .feature-icon {{
        font-size: 3rem;
        margin-bottom: 1rem;
    }}
    </style>
</head>
<body>
    <div class="loader">
        <div class="loader-spinner"></div>
    </div>
    
    <header>
        <div class="nav-container">
            <a href="#" class="logo">{nom}</a>
            <ul class="nav-links">
                <li><a href="#accueil">Accueil</a></li>
                <li><a href="#menu">Menu</a></li>
                <li><a href="#services">Services</a></li>
                <li><a href="#contact">Contact</a></li>
            </ul>
            <div class="menu-toggle">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    </header>
    
    <section class="hero" id="accueil">
        <div class="hero-content">
            <h1>{nom}</h1>
            <p>Cuisine authentique, produits frais, saveur inegalee</p>
            <a href="#menu" class="cta-button">Decouvrir notre menu</a>
        </div>
    </section>
    
    <section id="services">
        <div class="section-container">
            <h2 class="section-title reveal">Nos Services</h2>
            <div class="features">
                <div class="feature reveal">
                    <div class="feature-icon">🍽️</div>
                    <h3>Salle</h3>
                    <p>Ambiance chaleure et cadre agreable</p>
                </div>
                <div class="feature reveal">
                    <div class="feature-icon">🚚</div>
                    <h3>Livraison</h3>
                    <p>Commande a emporter et livraison</p>
                </div>
                <div class="feature reveal">
                    <div class="feature-icon">🎉</div>
                    <h3>Evenements</h3>
                    <p>Privatisation pour vos soirees</p>
                </div>
            </div>
        </div>
    </section>
    
    <section id="menu" style="background: #fafafa;">
        <div class="section-container">
            <h2 class="section-title reveal">Notre Menu</h2>
            <div class="menu-item reveal">
                <div>
                    <div class="menu-item-name">Plat du jour</div>
                    <div class="menu-item-desc">chang, sauce arachide, legume</div>
                </div>
                <div class="menu-item-price">3.000</div>
            </div>
            <div class="menu-item reveal">
                <div>
                    <div class="menu-item-name">Grillade Speciale</div>
                    <div class="menu-item-desc">Viande grillee, frites, sauces maison</div>
                </div>
                <div class="menu-item-price">5.000</div>
            </div>
            <div class="menu-item reveal">
                <div>
                    <div class="menu-item-name">Poulet DG</div>
                    <div class="menu-item-desc">Poulet fume, frites, legumes</div>
                </div>
                <div class="menu-item-price">4.000</div>
            </div>
            <div class="menu-item reveal">
                <div>
                    <div class="menu-item-name">Kedjenou</div>
                    <div class="menu-item-desc">Poulet baton, Aubergine, pikeli</div>
                </div>
                <div class="menu-item-price">4.500</div>
            </div>
        </div>
    </section>
    
    <section class="contact" id="contact">
        <div class="section-container">
            <h2 class="section-title" style="color: white;">Contactez-nous</h2>
            <div class="contact-grid">
                <div class="contact-item">
                    <h3>Telephone</h3>
                    <p>{phone}</p>
                </div>
                <div class="contact-item">
                    <h3>Horaires</h3>
                    <p>Lundi - Samedi: 8h - 22h<br>Dimanche: 10h - 21h</p>
                </div>
                <div class="contact-item">
                    <h3>Adresse</h3>
                    <p>Lome, Togo</p>
                </div>
            </div>
        </div>
    </section>
    
    <footer>
        <p>&copy; 2024 {nom}. Tous droits reserves.</p>
    </footer>
    
{get_animations_js()}
</body>
</html>"""
    
    (projet_dir / "index.html").write_text(html, encoding='utf-8')
    return projet_dir


def creer_site_boutique_moderne(nom, services, projet_dir):
    projet_dir.mkdir(parents=True, exist_ok=True)
    """Cree un site boutique moderne avec animations"""
    colors = COLORS["boutique"]
    phone = "+228 XX XX XX XX"
    
    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nom} - Boutique</title>
    <meta name="description" content="{nom} - Votre boutique au Togo. Produits de qualite.">
    <style>
{get_modern_css("boutique")}
    .hero {{
        background: linear-gradient(135deg, rgba(155, 89, 182, 0.95), rgba(142, 68, 173, 0.9)),
                    url('https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=1920') center/cover;
    }}
    .product-card {{
        background: white;
        border-radius: 20px;
        overflow: hidden;
        box-shadow: 0 10px 40px rgba(0,0,0,0.08);
        transition: all 0.4s ease;
    }}
    .product-card:hover {{
        transform: translateY(-15px);
        box-shadow: 0 20px 60px rgba(0,0,0,0.15);
    }}
    .product-image {{
        width: 100%;
        height: 280px;
        object-fit: cover;
    }}
    .product-info {{
        padding: 1.5rem;
    }}
    .product-title {{
        font-size: 1.2rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }}
    .product-price {{
        font-size: 1.5rem;
        font-weight: 700;
        color: #9b59b6;
    }}
    .badge {{
        display: inline-block;
        padding: 0.25rem 0.75rem;
        background: #e91e63;
        color: white;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }}
    </style>
</head>
<body>
    <div class="loader">
        <div class="loader-spinner"></div>
    </div>
    
    <header>
        <div class="nav-container">
            <a href="#" class="logo">{nom}</a>
            <ul class="nav-links">
                <li><a href="#accueil">Accueil</a></li>
                <li><a href="#produits">Produits</a></li>
                <li><a href="#contact">Contact</a></li>
            </ul>
            <div class="menu-toggle">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    </header>
    
    <section class="hero" id="accueil">
        <div class="hero-content">
            <h1>{nom}</h1>
            <p>Les meilleures tendances a votre portee</p>
            <a href="#produits" class="cta-button">Découvrir</a>
        </div>
    </section>
    
    <section id="produits">
        <div class="section-container">
            <h2 class="section-title reveal">Nos Produits</h2>
            <div class="card-grid">
                <div class="product-card reveal">
                    <div class="card-image-wrapper">
                        <img src="https://images.unsplash.com/photo-1523275335684-37898b6baf29?w=400" alt="Produit 1" class="product-image">
                    </div>
                    <div class="product-info">
                        <span class="badge">Nouveau</span>
                        <h3 class="product-title">Montre Connectee</h3>
                        <p class="product-price">15.000 F</p>
                    </div>
                </div>
                <div class="product-card reveal">
                    <div class="card-image-wrapper">
                        <img src="https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400" alt="Produit 2" class="product-image">
                    </div>
                    <div class="product-info">
                        <span class="badge">Populaire</span>
                        <h3 class="product-title">Casque Audio</h3>
                        <p class="product-price">25.000 F</p>
                    </div>
                </div>
                <div class="product-card reveal">
                    <div class="card-image-wrapper">
                        <img src="https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=400" alt="Produit 3" class="product-image">
                    </div>
                    <div class="product-info">
                        <span class="badge">-20%</span>
                        <h3 class="product-title">Lunettes Soleil</h3>
                        <p class="product-price">8.000 F</p>
                    </div>
                </div>
            </div>
        </div>
    </section>
    
    <section class="contact" id="contact">
        <div class="section-container">
            <h2 class="section-title" style="color: white;">Contactez-nous</h2>
            <div class="contact-grid">
                <div class="contact-item">
                    <h3>Telephone</h3>
                    <p>{phone}</p>
                </div>
                <div class="contact-item">
                    <h3>Email</h3>
                    <p>contact@{nom.lower().replace(' ', '')}.com</p>
                </div>
                <div class="contact-item">
                    <h3>Adresse</h3>
                    <p>Lome, Togo</p>
                </div>
            </div>
        </div>
    </section>
    
    <footer>
        <p>&copy; 2024 {nom}. Tous droits reserves.</p>
    </footer>
    
{get_animations_js()}
</body>
</html>"""
    
    (projet_dir / "index.html").write_text(html, encoding='utf-8')
    return projet_dir


def creer_site_vitrine_moderne(nom, services, projet_dir):
    projet_dir.mkdir(parents=True, exist_ok=True)
    """Cree un site vitrine moderne"""
    type_projet = services[0] if services else "default"
    colors = COLORS.get(type_projet, COLORS["default"])
    
    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nom}</title>
    <style>
{get_modern_css("default")}
    </style>
</head>
<body>
    <div class="loader">
        <div class="loader-spinner"></div>
    </div>
    
    <header>
        <div class="nav-container">
            <a href="#" class="logo">{nom}</a>
            <ul class="nav-links">
                <li><a href="#accueil">Accueil</a></li>
                <li><a href="#services">Services</a></li>
                <li><a href="#contact">Contact</a></li>
            </ul>
            <div class="menu-toggle">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    </header>
    
    <section class="hero" id="accueil">
        <div class="hero-content">
            <h1>Bienvenue chez {nom}</h1>
            <p>Des solutions professionnelles pour votre entreprise</p>
            <a href="#contact" class="cta-button">Contactez-nous</a>
        </div>
    </section>
    
    <section id="services">
        <div class="section-container">
            <h2 class="section-title reveal">Nos Services</h2>
            <div class="card-grid">
                <div class="card reveal">
                    <div class="card-content">
                        <h3 class="card-title">Service 1</h3>
                        <p class="card-description">Description du service propose</p>
                    </div>
                </div>
                <div class="card reveal">
                    <div class="card-content">
                        <h3 class="card-title">Service 2</h3>
                        <p class="card-description">Description du service propose</p>
                    </div>
                </div>
                <div class="card reveal">
                    <div class="card-content">
                        <h3 class="card-title">Service 3</h3>
                        <p class="card-description">Description du service propose</p>
                    </div>
                </div>
            </div>
        </div>
    </section>
    
    <section class="contact" id="contact">
        <div class="section-container">
            <h2 class="section-title" style="color: white;">Contactez-nous</h2>
            <div class="contact-form">
                <div class="form-group">
                    <input type="text" placeholder="Votre nom" required>
                </div>
                <div class="form-group">
                    <input type="email" placeholder="Votre email" required>
                </div>
                <div class="form-group">
                    <textarea placeholder="Votre message" required></textarea>
                </div>
                <button type="submit" class="btn" style="width: 100%;">Envoyer</button>
            </div>
        </div>
    </section>
    
    <footer>
        <p>&copy; 2024 {nom}. Tous droits reserves.</p>
    </footer>
    
{get_animations_js()}
</body>
</html>"""
    
    (projet_dir / "index.html").write_text(html, encoding='utf-8')
    return projet_dir