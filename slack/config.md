# POWER ON.AI - Slack Integration

## Configuration Slack

### Workspace
- **Workspace**: POWER ON.AI
- **Channel principal**: #entreprise
- **Channel alerts**: #alertes
- **Channel projets**: #projets

### Bots et Apps

1. **@Agent-Patron** - Bot superviseur
2. **@Agent-Suivi** - Bot gestion projets
3. **@Agent-Alerte** - Notifications automatiques

## Commandes Slack

### @Agent-Patron
```
/status              - État général de l'entreprise
/rapport            - Rapport du jour
/finance           - État financier
/projets           - Projets en cours
/prospects         - Prospects actifs
/agent [nom]       - Status d'un agent spécifique
/kpis              - Indicateurs clés
/help              - Aide commandes
```

### @Agent-Suivi
```
/suivi projet [nom]    - Statut d'un projet
/pending           - Paiements en attente
/deadlines          - Échéances proches
/client [nom]       - Infos client
```

### @Agent-Alerte
```
Alertes automatiques:
- Nouveau prospect interested
- Paiement reçu
- Projet livré
- Problème détecté
- Deadline critique
```

## Messages Automatiques

### Nouveau Prospect
```
🚨 NOUVEAU PROSPECT

Entreprise: [Nom]
Contact: [Prénom Nom]
Email: [Email]
Téléphone: [Tel]
Intéressé par: [Service]
Date: [Date]
```

### Paiement Reçu
```
💰 PAIEMENT REÇU

Client: [Nom]
Montant: [Montant]
Service: [Service]
Statut: En développement
```

### Projet Livré
```
✅ PROJET LIVRÉ

Client: [Nom]
Projet: [Nom projet]
Lien: [URL Vercel]
```

## Configuration Webhook

### Incoming Webhook
```
URL: https://hooks.slack.com/services/XXX/YYY/ZZZ
```

### Outgoing Commands
```
/status → API agent-patron
/rapport → API agent-suivi
```

## Outils Supplementaires

- **Slackbot**: Réponses automatisées
- **Workflow Builder**: Automatisations
- **Scheduled Messages**: Rapports periodic