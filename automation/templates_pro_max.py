"""
Templates UI-UX Pro Max - POWER ON.AI
Design System Intelligent pour chaque industrie
Inspire de ui-ux-pro-max-skill (69.5k stars)
"""

from pathlib import Path

INDUSTRIES = {
    "restaurant": {
        "pattern": "Hero-Centric + Social Proof",
        "style": "Soft UI Evolution",
        "colors": {
            "primary": "#D35400",      # Burnt Orange
            "secondary": "#2C3E50",    # Dark Blue
            "accent": "#F39C12",      # Gold
            "background": "#FDF2E9",  # Warm White
            "text": "#1a1a1a"
        },
        "fonts": ("Playfair Display", "Lato"),
        "effects": ["soft shadows", "smooth transitions", "glassmorphism"],
        "anti_patterns": ["neon colors", "harsh animations"]
    },
    "boutique": {
        "pattern": "Bento Box + Product Showcase",
        "style": "Glassmorphism",
        "colors": {
            "primary": "#8E44AD",      # Purple
            "secondary": "#2C3E50",    # Dark Blue  
            "accent": "#E74C3C",      # Red
            "background": "#F8F9FA",  # Light Gray
            "text": "#1a1a1a"
        },
        "fonts": ("Montserrat", "Open Sans"),
        "effects": ["bento grid", "hover scale", "gradient mesh"],
        "anti_patterns": ["skeuomorphism", "too many colors"]
    },
    "coiffure": {
        "pattern": "Hero-Centric + Booking",
        "style": "Claymorphism",
        "colors": {
            "primary": "#E91E63",       # Pink
            "secondary": "#212121",     # Black
            "accent": "#FFD700",       # Gold
            "background": "#FFF5F5",  # Pink White
            "text": "#1a1a1a"
        },
        "fonts": ("Cormorant Garamond", "Montserrat"),
        "effects": ["clay effect", "soft shadows", "curved corners"],
        "anti_patterns": ["brutalism", "dark mode default"]
    },
    "saas": {
        "pattern": "Feature-Rich + Conversion",
        "style": "Neumorphism",
        "colors": {
            "primary": "#4F46E5",      # Indigo
            "secondary": "#1E293B",    # Slate
            "accent": "#06B6D4",       # Cyan
            "background": "#F8FAFC",   # Light
            "text": "#1a1a1a"
        },
        "fonts": ("Inter", "Roboto"),
        "effects": ["neumorphic shadows", "smooth scroll", "parallax"],
        "anti_patterns": ["complicated navigation", "too much text"]
    },
    "default": {
        "pattern": "Minimal + Direct",
        "style": "Minimalism",
        "colors": {
            "primary": "#4F46E5",      # Indigo 
            "secondary": "#6B7280",     # Gray
            "accent": "#10B981",        # Green
            "background": "#FFFFFF",     # White
            "text": "#1a1a1a"
        },
        "fonts": ("Inter", "Segoe UI"),
        "effects": ["clean lines", "ample whitespace", "subtle transitions"],
        "anti_patterns": ["cluttered layout", "too many fonts"]
    }
}


def generate_design_system(nom, type_industrie="default"):
    """Genere un design system complet pour l'industrie"""
    
    industry = INDUSTRIES.get(type_industrie, INDUSTRIES["default"])
    
    return {
        "nom": nom,
        "industrie": type_industrie,
        "pattern": industry["pattern"],
        "style": industry["style"],
        "colors": industry["colors"],
        "fonts": industry["fonts"],
        "effects": industry["effects"],
        "anti_patterns": industry["anti_patterns"]
    }


def get_pro_css(design_system):
    """Genere le CSS base avec design system"""
    colors = design_system["colors"]
    fonts = design_system["fonts"]
    primary = colors["primary"]
    secondary = colors["secondary"]
    accent = colors["accent"]
    bg = colors["background"]
    text = colors["text"]
    
    font_import = f"@import url('https://fonts.googleapis.com/css2?family={fonts[0].replace(' ', '+')}:wght@300;400;500;600;700&family={fonts[1].replace(' ', '+')}:wght@300;400;500;600;700&display=swap');"
    
    return f"""
{font_import}

:root {{
    --primary: {primary};
    --secondary: {secondary};
    --accent: {accent};
    --background: {bg};
    --text: {text};
    --white: #ffffff;
    --gray: #6b7280;
    --light: #f3f4f6;
}}

* {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}}

html {{
    scroll-behavior: smooth;
}}

body {{
    font-family: '{fonts[1]}', sans-serif;
    background: var(--background);
    color: var(--text);
    line-height: 1.6;
    -webkit-font-smoothing: antialiased;
}}

h1, h2, h3, h4 {{
    font-family: '{fonts[0]}', serif;
    font-weight: 600;
    line-height: 1.2;
}}

a {{
    text-decoration: none;
    color: inherit;
    cursor: pointer;
}}

button {{
    cursor: pointer;
    border: none;
    font-family: inherit;
}}

/* Loader */
.loader {{
    position: fixed;
    inset: 0;
    background: var(--white);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 9999;
    transition: opacity 0.5s, visibility 0.5s;
}}

.loader.hidden {{
    opacity: 0;
    visibility: hidden;
}}

.loader-ring {{
    width: 50px;
    height: 50px;
    border: 3px solid var(--light);
    border-top-color: var(--primary);
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
}}

@keyframes spin {{
    to {{ transform: rotate(360deg); }}
}}

/* Header */
.header {{
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    background: rgba(255,255,255,0.85);
    backdrop-filter: blur(20px);
    z-index: 1000;
    transition: all 0.3s ease;
    box-shadow: 0 1px 0 rgba(0,0,0,0.05);
}}

.header-content {{
    max-width: 1200px;
    margin: 0 auto;
    padding: 1rem 2rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
}}

.logo {{
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--primary);
}}

.nav {{
    display: flex;
    gap: 2rem;
}}

.nav a {{
    font-weight: 500;
    color: var(--text);
    position: relative;
    padding: 0.5rem 0;
}}

.nav a::after {{
    content: '';
    position: absolute;
    bottom: 0;
    left: 0;
    width: 0;
    height: 2px;
    background: var(--primary);
    transition: width 0.3s ease;
}}

.nav a:hover::after,
.nav a.active::after {{
    width: 100%;
}}

/* Hero */
.hero {{
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 8rem 2rem 4rem;
    position: relative;
    overflow: hidden;
}}

.hero::before {{
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
    opacity: 0.05;
    z-index: 0;
}}

.hero-content {{
    position: relative;
    z-index: 1;
    max-width: 800px;
}}

.hero h1 {{
    font-size: clamp(2.5rem, 7vw, 4.5rem);
    margin-bottom: 1rem;
    color: var(--text);
}}

.hero p {{
    font-size: 1.25rem;
    color: var(--gray);
    margin-bottom: 2rem;
}}

/* Buttons */
.btn {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 0.875rem 2rem;
    font-weight: 600;
    border-radius: 50px;
    transition: all 0.3s ease;
}}

.btn-primary {{
    background: var(--primary);
    color: white;
    box-shadow: 0 4px 15px var(--primary);
    opacity: 0;
    transform: translateY(20px);
    animation: fadeUp 0.6s ease forwards;
}}

.btn-primary:hover {{
    transform: translateY(-2px);
    box-shadow: 0 8px 25px var(--primary);
}}

@keyframes fadeUp {{
    to {{
        opacity: 1;
        transform: translateY(0);
    }}
}}

/* Sections */
.section {{
    padding: 5rem 2rem;
    max-width: 1200px;
    margin: 0 auto;
}}

.section-title {{
    font-size: 2.5rem;
    text-align: center;
    margin-bottom: 3rem;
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

/* Cards */
.grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 2rem;
}}

.card {{
    background: var(--white);
    border-radius: 20px;
    overflow: hidden;
    box-shadow: 0 10px 40px rgba(0,0,0,0.08);
    transition: all 0.4s ease;
}}

.card:hover {{
    transform: translateY(-10px);
    box-shadow: 0 20px 60px rgba(0,0,0,0.12);
}}

/* Features */
.features {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 2rem;
}}

.feature {{
    padding: 2rem;
    background: var(--white);
    border-radius: 16px;
    text-align: center;
    transition: all 0.3s ease;
}}

.feature:hover {{
    transform: translateY(-5px);
}}

.feature-icon {{
    font-size: 2.5rem;
    margin-bottom: 1rem;
}}

/* Menu Items */
.menu-item {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1.5rem;
    background: var(--white);
    border-radius: 12px;
    margin-bottom: 1rem;
    transition: all 0.3s ease;
}}

.menu-item:hover {{
    transform: translateX(10px);
    box-shadow: 0 4px 20px rgba(0,0,0,0.08);
}}

/* Contact Form */
.contact-section {{
    background: var(--secondary);
    color: white;
    padding: 5rem 2rem;
}}

.contact-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 3rem;
    max-width: 1000px;
    margin: 0 auto;
    text-align: center;
}}

.form-container {{
    max-width: 500px;
    margin: 0 auto;
}}

.form-group {{
    margin-bottom: 1rem;
}}

.form-input {{
    width: 100%;
    padding: 1rem;
    border: 2px solid rgba(255,255,255,0.1);
    border-radius: 10px;
    background: rgba(255,255,255,0.1);
    color: white;
    font-size: 1rem;
    transition: all 0.3s ease;
}}

.form-input:focus {{
    outline: none;
    border-color: var(--accent);
    background: rgba(255,255,255,0.15);
}}

.form-input::placeholder {{
    color: rgba(255,255,255,0.5);
}}

/* Footer */
.footer {{
    background: var(--text);
    color: white;
    padding: 3rem 2rem;
    text-align: center;
}}

.footer p {{
    opacity: 0.7;
}}

/* Responsive */
@media (max-width: 768px) {{
    .nav {{
        display: none;
    }}
    
    .hero h1 {{
        font-size: 2.5rem;
    }}
    
    .section {{
        padding: 3rem 1rem;
    }}
}}
"""


def get_animations_js():
    return """
<script>
// Loader
window.addEventListener('load', () => {
    setTimeout(() => {
        document.querySelector('.loader')?.classList.add('hidden');
    }, 800);
});

// Header scroll
window.addEventListener('scroll', () => {
    const header = document.querySelector('.header');
    if (window.scrollY > 50) {
        header?.classList.add('scrolled');
    } else {
        header?.classList.remove('scrolled');
    }
});

// Smooth scroll
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        target?.scrollIntoView({ behavior: 'smooth' });
    });
});

// Form validation
const form = document.querySelector('form');
if (form) {
    form.addEventListener('submit', (e) => {
        e.preventDefault();
        const inputs = form.querySelectorAll('input, textarea');
        let valid = true;
        inputs.forEach(input => {
            if (!input.value.trim()) {
                valid = false;
                input.style.borderColor = '#e74c3c';
            } else {
                input.style.borderColor = '';
            }
        });
        if (valid) {
            alert('Merci! Nous vous contacterons sous 24h.');
            form.reset();
        }
    });
}
</script>
"""


def creer_site_pro_with_ux(nom, type_industrie, projet_dir):
    """Cree un site professionnel avec design system"""
    projet_dir.mkdir(parents=True, exist_ok=True)
    
    ds = generate_design_system(nom, type_industrie)
    css = get_pro_css(ds)
    js = get_animations_js()
    
    phone = "+228 XX XX XX XX"
    
    if type_industrie == "restaurant":
        return creer_restaurant_pro(nom, ds, css, js, phone, projet_dir)
    elif type_industrie == "boutique":
        return creer_boutique_pro(nom, ds, css, js, phone, projet_dir)
    elif type_industrie == "coiffure":
        return creer_coiffure_pro(nom, ds, css, js, phone, projet_dir)
    else:
        return creer_vitrine_pro(nom, ds, css, js, phone, projet_dir)


def creer_restaurant_pro(nom, ds, css, js, phone, projet_dir):
    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nom} - Restaurant</title>
    <meta name="description" content="{nom} - Restaurant a Lome. Cuisine authentique.">
    <style>{css}</style>
</head>
<body>
    <div class="loader"><div class="loader-ring"></div></div>
    
    <header class="header">
        <div class="header-content">
            <a href="#" class="logo">{nom}</a>
            <nav class="nav">
                <a href="#accueil">Accueil</a>
                <a href="#menu">Menu</a>
                <a href="#services">Services</a>
                <a href="#contact">Contact</a>
            </nav>
        </div>
    </header>
    
    <section class="hero" id="accueil">
        <div class="hero-content">
            <h1>{nom}</h1>
            <p>Cuisine authentique, produits frais</p>
            <a href="#menu" class="btn btn-primary">Notre Menu</a>
        </div>
    </section>
    
    <section class="section" id="services">
        <h2 class="section-title">Nos Services</h2>
        <div class="features">
            <div class="feature">
                <div class="feature-icon">🍽️</div>
                <h3>Salle</h3>
                <p>Ambiance chaleure</p>
            </div>
            <div class="feature">
                <div class="feature-icon">🚚</div>
                <h3>Livraison</h3>
                <p>A emporter & livraison</p>
            </div>
            <div class="feature">
                <div class="feature-icon">🎉</div>
                <h3>Evenements</h3>
                <p>Privatisation</p>
            </div>
        </div>
    </section>
    
    <section class="section" id="menu" style="background: var(--light);">
        <h2 class="section-title">Notre Menu</h2>
        <div class="menu-item">
            <div>
                <h3>Plat du jour</h3>
                <p style="color: var(--gray);">chang, sauce, legume</p>
            </div>
            <div style="font-weight: 700; color: var(--primary);">3.000 XOF</div>
        </div>
        <div class="menu-item">
            <div>
                <h3>Grillade Speciale</h3>
                <p style="color: var(--gray);">Viande grillee, frites</p>
            </div>
            <div style="font-weight: 700; color: var(--primary);">5.000 XOF</div>
        </div>
        <div class="menu-item">
            <div>
                <h3>Poulet DG</h3>
                <p style="color: var(--gray);">Poulet fume, frites</p>
            </div>
            <div style="font-weight: 700; color: var(--primary);">4.000 XOF</div>
        </div>
    </section>
    
    <section class="contact-section" id="contact">
        <div class="contact-grid">
            <div>
                <h3>Telephone</h3>
                <p>{phone}</p>
            </div>
            <div>
                <h3>Horaires</h3>
                <p>Lundi - Samedi: 8h-22h</p>
            </div>
            <div>
                <h3>Adresse</h3>
                <p>Lome, Togo</p>
            </div>
        </div>
    </section>
    
    <footer class="footer">
        <p>&copy; 2024 {nom}. Tous droits reserves.</p>
    </footer>
    
    {js}
</body>
</html>"""
    
    (projet_dir / "index.html").write_text(html, encoding='utf-8')
    return projet_dir


def creer_boutique_pro(nom, ds, css, js, phone, projet_dir):
    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nom} - Boutique</title>
    <meta name="description" content="{nom} - Votre boutique au Togo.">
    <style>{css}</style>
</head>
<body>
    <div class="loader"><div class="loader-ring"></div></div>
    
    <header class="header">
        <div class="header-content">
            <a href="#" class="logo">{nom}</a>
            <nav class="nav">
                <a href="#accueil">Accueil</a>
                <a href="#produits">Produits</a>
                <a href="#contact">Contact</a>
            </nav>
        </div>
    </header>
    
    <section class="hero" id="accueil">
        <div class="hero-content">
            <h1>{nom}</h1>
            <p>Les meilleures tendances</p>
            <a href="#produits" class="btn btn-primary">Decouvrir</a>
        </div>
    </section>
    
    <section class="section" id="produits">
        <h2 class="section-title">Nos Produits</h2>
        <div class="grid">
            <div class="card">
                <div style="height: 200px; background: var(--light);"></div>
                <div style="padding: 1.5rem;">
                    <h3>Produit 1</h3>
                    <p style="color: var(--gray); margin: 0.5rem 0;">Description</p>
                    <p style="font-weight: 700; color: var(--primary);">15.000 XOF</p>
                </div>
            </div>
            <div class="card">
                <div style="height: 200px; background: var(--light);"></div>
                <div style="padding: 1.5rem;">
                    <h3>Produit 2</h3>
                    <p style="color: var(--gray); margin: 0.5rem 0;">Description</p>
                    <p style="font-weight: 700; color: var(--primary);">25.000 XOF</p>
                </div>
            </div>
            <div class="card">
                <div style="height: 200px; background: var(--light);"></div>
                <div style="padding: 1.5rem;">
                    <h3>Produit 3</h3>
                    <p style="color: var(--gray); margin: 0.5rem 0;">Description</p>
                    <p style="font-weight: 700; color: var(--primary);">10.000 XOF</p>
                </div>
            </div>
        </div>
    </section>
    
    <section class="contact-section" id="contact">
        <div class="contact-grid">
            <div><h3>Telephone</h3><p>{phone}</p></div>
            <div><h3>Email</h3><p>contact@{nom.lower()}.com</p></div>
            <div><h3>Adresse</h3><p>Lome, Togo</p></div>
        </div>
    </section>
    
    <footer class="footer">
        <p>&copy; 2024 {nom}. Tous droits reserves.</p>
    </footer>
    
    {js}
</body>
</html>"""
    
    (projet_dir / "index.html").write_text(html, encoding='utf-8')
    return projet_dir


def creer_coiffure_pro(nom, ds, css, js, phone, projet_dir):
    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nom} - Coiffure</title>
    <meta name="description" content="{nom} - Salon de coiffure a Lome.">
    <style>{css}</style>
</head>
<body>
    <div class="loader"><div class="loader-ring"></div></div>
    
    <header class="header">
        <div class="header-content">
            <a href="#" class="logo">{nom}</a>
            <nav class="nav">
                <a href="#accueil">Accueil</a>
                <a href="#services">Services</a>
                <a href="#contact">Contact</a>
            </nav>
        </div>
    </header>
    
    <section class="hero" id="accueil">
        <div class="hero-content">
            <h1>{nom}</h1>
            <p>Beaute et style</p>
            <a href="#contact" class="btn btn-primary">Prendre RDV</a>
        </div>
    </section>
    
    <section class="section" id="services">
        <h2 class="section-title">Nos Services</h2>
        <div class="features">
            <div class="feature">
                <h3>Coupe</h3>
                <p>5.000 XOF</p>
            </div>
            <div class="feature">
                <h3>Coloration</h3>
                <p>15.000 XOF</p>
            </div>
            <div class="feature">
                <h3>Brushing</h3>
                <p>3.000 XOF</p>
            </div>
        </div>
    </section>
    
    <section class="contact-section" id="contact">
        <div class="contact-grid">
            <div><h3>Telephone</h3><p>{phone}</p></div>
            <div><h3>Horaires</h3><p>Lundi - Samedi: 9h-19h</p></div>
            <div><h3>Adresse</h3><p>Lome, Togo</p></div>
        </div>
    </section>
    
    <footer class="footer">
        <p>&copy; 2024 {nom}. Tous droits reserves.</p>
    </footer>
    
    {js}
</body>
</html>"""
    
    (projet_dir / "index.html").write_text(html, encoding='utf-8')
    return projet_dir


def creer_vitrine_pro(nom, ds, css, js, phone, projet_dir):
    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nom}</title>
    <style>{css}</style>
</head>
<body>
    <div class="loader"><div class="loader-ring"></div></div>
    
    <header class="header">
        <div class="header-content">
            <a href="#" class="logo">{nom}</a>
            <nav class="nav">
                <a href="#accueil">Accueil</a>
                <a href="#services">Services</a>
                <a href="#contact">Contact</a>
            </nav>
        </div>
    </header>
    
    <section class="hero" id="accueil">
        <div class="hero-content">
            <h1>Bienvenue chez {nom}</h1>
            <p>Des solutions professionnelles</p>
            <a href="#contact" class="btn btn-primary">Contactez-nous</a>
        </div>
    </section>
    
    <section class="section" id="services">
        <h2 class="section-title">Nos Services</h2>
        <div class="grid">
            <div class="card">
                <div style="padding: 1.5rem;">
                    <h3>Service 1</h3>
                    <p style="color: var(--gray); margin-top: 0.5rem;">Description du service</p>
                </div>
            </div>
            <div class="card">
                <div style="padding: 1.5rem;">
                    <h3>Service 2</h3>
                    <p style="color: var(--gray); margin-top: 0.5rem;">Description du service</p>
                </div>
            </div>
            <div class="card">
                <div style="padding: 1.5rem;">
                    <h3>Service 3</h3>
                    <p style="color: var(--gray); margin-top: 0.5rem;">Description du service</p>
                </div>
            </div>
        </div>
    </section>
    
    <section class="contact-section" id="contact">
        <div class="form-container">
            <h2 style="text-align: center; margin-bottom: 2rem;">Contactez-nous</h2>
            <form>
                <div class="form-group">
                    <input type="text" class="form-input" placeholder="Votre nom" required>
                </div>
                <div class="form-group">
                    <input type="email" class="form-input" placeholder="Votre email" required>
                </div>
                <div class="form-group">
                    <textarea class="form-input" placeholder="Votre message" rows="5" required></textarea>
                </div>
                <button type="submit" class="btn btn-primary" style="width: 100%;">Envoyer</button>
            </form>
        </div>
    </section>
    
    <footer class="footer">
        <p>&copy; 2024 {nom}. Tous droits reserves.</p>
    </footer>
    
    {js}
</body>
</html>"""
    
    (projet_dir / "index.html").write_text(html, encoding='utf-8')
    return projet_dir