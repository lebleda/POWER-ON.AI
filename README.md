# POWER ON.AI - Platforme d'Automatisation Commerciale

> Solution d'automatisation pour la prospection commerciale et la gestion des leads avec IA.

## Fonctionnalites

- **Prospection automatique** - Envoi d'emails aux prospects depuis un fichier CSV
- **Gestion des reponses** - Detection et reponse automatique aux emails recemment
- **Qualification des leads** - Extraction automatique des informations des reponses
- **Creation de sites** - Generation de sites web automatiquement pour les prospects interssidess
- **Suivi commercial** - Relances automatiques aux prospects
- **Analytics** - Analyse des performances commerciales

## Installation

```bash
# Cloner le projet
git clone https://github.com/your-repo/power-on-ai.git
cd power-on-ai

# Creer l'environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# Installer les dependances
pip install -e .
```

## Configuration

Copiez `.env.example` vers `.env` et complettez les variables:

```bash
cp .env.example .env
```

Variables obligatoires:
- `GMAIL_CLIENT_ID` - Client ID Google OAuth
- `GMAIL_CLIENT_SECRET` - Client Secret Google OAuth
- `EMAIL_USER` - Votre email Gmail

## Structure du Projet

```
power-on-ai/
├── automation/          # Scripts d'automatisation
│   ├── agent-commercial.py   # Agent de prospection
│   ├── agent-admin.py       # Agent admin
│   ├── gmail_api.py        # API Gmail
│   └── ...
├── agents/             # Prompts des agents
├── data/               # Donnees (prospects, etc.)
├── emails/             # Templates d'emails
├── site/               # Sites web generes
├── tests/              # Tests unitaires
└── pyproject.toml      # Configuration Python
```

## Utilisation

### Agent Commercial (Prospection)

```bash
python -m automation.agent-commercial
```

### Verifier les reponses

```bash
python -m automation.agent-commercial --check
```

### Agent Administratif

```bash
python -m automation.agent-admin
```

### agent Recherche

```bash
python -m automation.agent-recherche --query "restaurants Paris"
```

### Agent Analyse

```bash
python -m automation.agent-analyse
```

## Developpement

### Lancer les tests

```bash
pytest
```

### Verifier les types

```bash
ruff check .
```

### Formater le code

```bash
ruff format .
```

## Environment de Production

Deployer sur Vercel:
```bash
python -m automation.deploy_vercel
```

## Licences

MIT