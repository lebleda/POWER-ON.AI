# POWER ON.AI - Workflow Complete

## Architecture des Agents

```
┌─────────────────────────────────────────────────────────────┐
│                     AGENT PATRON                             │
│                  (Supervision Globale)                      │
└─────────────────────┬───────────────────────────────────────┘
                      │
        ┌─────────────┼─────────────┐
        │             │             │
        ▼             ▼             ▼
┌──────────────┐ ┌──────────┐ ┌──────────────┐
│   RECHERCHE  │ │   SUIVI  │ │   ADMIN     │
│   (Lu-Sa)    │ │          │ │ (katosouka5) │
└──────┬───────┘ └────┬─────┘ └──────┬───────┘
       │              │              │
       ▼              │              ▼
┌──────────────┐     │      ┌──────────┐
│   Google     │     │      │Apprend │
│   Sheets     │     │      └──────────┘
└──────┬───────┘     │
       │             │
       │ Domingo 7h │
       └──────┬──────┘
              ▼
    ┌─────────────────────┐
    │  AGENT COMMERCIAL  │
    │  (Dm 10h - 10 ent)│
    └──────────┬──────────┘
               │
               ▼
        ┌────────────┐
        │ Qualification│
        │ (Auto)      │
        └─────┬──────┘
             │
             ▼
    ┌────────────────┐
    │ AGENT CREATION  │
    │ (Sites Auto)   │
    └───────┬────────┘
           │
           ▼
    ┌────────────────┐
    │ Vercel Deploy  │
    │ (Auto)        │
    └───────┬────────┘
           │
           ▼
    ┌────────────────┐
    │Agent Admin     │
    │ (Rapport)     │
    └───────────────┘
```

## Communication Admin

**Email: katosouka5@gmail.com**

| Commande | Action |
|----------|--------|
| rapport | Rapport complet systeme |
| clients | Liste prospects |
| status | Statut agents |
| creer | Developper sites |
| analyser | Analyse performance |
| deployer | Deployer Vercel |
| contacter | Verifier reponses |

## Schedule Quotidien

| Heure | Agent | Action |
|-------|-------|--------|
| 7h00 | Recherche | Report quotidien |
| 10h00 | Commercial | Debut campaign |
| 14h00 | Admin | Poll emails |
| 17h00 | Patron | Rapport Slack |
| 17h30 | Admin | Rapport email |

## Cycle d'un Client

1. **Decouverte** → Agent Recherche → Google Sheets
2. **Prospection** → Agent Commercial → Email
3. **Qualification** → Agent Commercial → Questions (nom, ville, services)
4. **Apprentissage** → Agent Learn → Patterns
5. **Developpement** → Agent Creation → Site personnalise
6. **Livraison** → Deploy Vercel → Lien client
7. **Notification** → Agent Admin → Rapport proprietaire

## Qualification Intelligente

Questions:
1. Nom entreprise
2. Ville / Quartier
3. Services principaux
4. Besoin exact (site, commande, galerie...)

**Sans budget** - Le client decide selon ses moyens.

## Sites Personnalises

| Secteur | Type de site |
|--------|-------------|
| Restaurant | Menu + Carte + Contact |
| Boutique | Galerie + Produits |
| Coiffure | Services + Horaires |
| SaaS | Abonnements + Tarifs |
| Defaut | Vitrine classique |

## KPIs

- 5 entreprises/jour (Recherche)
- 10 emails/jour (Commercial)
- Taux qualification: > 50%
- Taux reponse: > 30%
- Taux closing: > 10%
- Delai livraison: < 24h

## Outils

- Google Sheets: Donnees prospects
- Slack: Communication interne
- Gmail: Prospection + Admin
- Vercel: Deploiement
- GitHub: Code source