# POWER ON.AI - Workflow Complete

## Fichier: WORKFLOW.md

## Architecture des Agents

```
┌─────────────────────────────────────────────────────────────┐
│                     AGENT PATRON                             │
│                  (Supervision Slack)                       │
└─────────────────────┬───────────────────────────────────────┘
                      │
        ┌─────────────┼─────────────┐
        │             │             │
        ▼             ▼             ▼
┌──────────────┐ ┌──────────┐ ┌──────────────┐
│   RECHERCHE  │ │   SUIVI  │ │ CONFIRMATION  │
│   (Lu-Sa)    │ │          │ │              │
└──────┬───────┘ └────┬─────┘ └──────┬───────┘
       │              │              │
       ▼              │              ▼
┌──────────────┐     │      ┌──────────┐
│   Google     │     │      │Validation │
│   Sheets     │     │      │Emails     │
│   (5/jour)   │     │      └──────────┘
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
        │  Prospect  │
        │  PDF      │
        └─────┬──────┘
             │
             ▼
    ┌────────────────┐
    │ AGENT ANALYSE  │
    │ (Recherche)    │
    └───────┬────────┘
           │
           ▼
    ┌─────────────────┐
    │ prompt_client   │
    │ .docx          │
    └───────┬────────┘
           │
           ▼
    ┌────────────────┐
    │AGENT CREATION   │
    │(Dev + Deploy)  │
    └───────┬────────┘
           │
           ▼
    ┌────────────────┐
    │ Envoi lien      │
    │ au prospect    │
    └────────────────┘
```

## Schedule Quotidien

| Heure | Agent | Action |
|-------|-------|--------|
| 7h00 | Recherche | Report quotidien |
| 10h00 | Commercial | Debut campaign |
| 14h00 | Suivi | Check reponses |
| 17h00 | Patron | Rapport Slack |

## Cycle d'un Client

1. **Decouverte** → Agent Recherche → Google Sheets
2. **Prospection** → Agent Commercial → Email
3. **Interet** → PDF prospect
4. **Analyse** → Agent Analyse → prompt_client.docx
5. **Dev** → Agent Creation → Site/SaaS/App
6. **Livrable** → Lien Vercel → Client
7. **Suivi** → Agent Suivi → Satisfaction

## KPIs

- 5 entreprises/jour (Recherche)
- 10 emails/jour (Commercial)
- Taux reponse: > 30%
- Taux closing: > 10%
- Delai livraison: < 7 jours

## Outils

- Google Sheets: Donnees prospects
- Slack: Communication interne
- GitHub: Code source
- Vercel: Deploiement
- Email: Prospection