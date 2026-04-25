#!/usr/bin/env python3
"""
Générateur de Factures POWER ON.AI
"""

from datetime import datetime, timedelta
from pathlib import Path
import json

class GenerateurFacture:
    def __init__(self):
        self.invoices_dir = Path("invoices")
        self.counter_file = self.invoices_dir / "counter.json"
        self.invoices_dir.mkdir(exist_ok=True)
        
        self.tarifs = {
            "site_vitrine_starter": 75,
            "site_vitrine_pro": 150,
            "site_ecommerce": 200,
            "site_pro": 300,
            "ecommerce_pro": 400,
            "maintenance_mois": 25,
            "seo_mois": 75,
            "hebergement_mois": 10,
        }
    
    def get_next_number(self):
        if self.counter_file.exists():
            with open(self.counter_file, "r") as f:
                data = json.load(f)
                num = data.get("counter", 0) + 1
        else:
            num = 1
        
        with open(self.counter_file, "w") as f:
            json.dump({"counter": num}, f)
        
        date = datetime.now()
        return f"INV-{date.year}{date.month:02d}{num:04d}"
    
    def calculer_totaux(self, services):
        total = 0
        lignes = []
        
        for service in services:
            nom = service.get("nom", "Service")
            prix = self.tarifs.get(service.get("code", "site_vitrine_starter"), service.get("prix", 75))
            lignes.append({
                "nom": nom,
                "prix": prix,
                "total": prix
            })
            total += prix
        
        acompte = total * 0.5
        solde = total * 0.5
        
        return lignes, total, acompte, solde
    
    def generer_facture(self, client_info, services):
        numero = self.get_next_number()
        date = datetime.now()
        echeance = date + timedelta(days=7)
        
        lignes, total, acompte, solde = self.calculer_totaux(services)
        
        template = f"""# FACTURE PROFORMA N°{numero}
## POWER ON.AI - Agence Web IA

---

**Date:** {date.strftime('%d/%m/%Y')}  
**Échéance:** {echeance.strftime('%d/%m/%Y')}  
**Client:** {client_info.get('nom', 'Client')}  
**Entreprise:** {client_info.get('entreprise', '')}  
**Email:** {client_info.get('email', '')}  
**Téléphone:** {client_info.get('telephone', '')}  
**Pays:** {client_info.get('pays', '')}

---

### PRESTATIONS

| Description | Prix |
|-------------|------|
"""
        
        for ligne in lignes:
            template += f"| {ligne['nom']} | {ligne['prix']} $ |\n"
        
        template += f"""
**Sous-total:** {total} $  
**TOTAL À PAYER:** **{total} $**

---

### MODALITÉS DE PAIEMENT

| Méthode | Détails |
|---------|---------|
| Mobile Money | {client_info.get('mobile_money', 'Togo: +228 XX XX XX XX')} |
| PayPal | contact@poweronai02@gmail.com |
| Virement | Nous contacter |

**Acompte requis (50%):** **{acompte} $**  
**Solde à la livraison:** **{solde} $**

---

### DÉLAIS

- Site livré sous **48h** après acompte
- Révisions illimitées pendant 7 jours
- Hébergement gratuit 1 an

---

### CONDITIONS

1. L'acompte de 50% est requis pour démarrer les travaux
2. Le site sera livré sous 48h après validation du acompte
3. Le solde est dû à la livraison du site
4. Le site reste propriété de POWER ON.AI jusqu'au paiement complet

---

### CONTACT

**POWER ON.AI**  
Email: contact@poweronai02@gmail.com  
WhatsApp: +228 XX XX XX XX  
Site: https://poweronai.com

---

*Merci pour votre confiance !*
"""
        
        filename = f"{numero}_{client_info.get('entreprise', 'client').replace(' ', '_')}.md"
        filepath = self.invoices_dir / filename
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(template)
        
        return numero, filepath
    
    def liste_factures(self):
        factures = []
        for f in self.invoices_dir.glob("*.md"):
            if f.name != "template-facture.md":
                factures.append(f)
        return sorted(factures, key=lambda x: x.stat().st_mtime, reverse=True)


if __name__ == "__main__":
    gen = GenerateurFacture()
    
    print("=== GÉNÉRATEUR DE FACTURES ===")
    print()
    
    print("1. Générer une facture")
    print("2. Voir les factures")
    print()
    
    choix = input("Choix: ")
    
    if choix == "1":
        client = {
            "nom": input("Nom du client: "),
            "entreprise": input("Entreprise: "),
            "email": input("Email: "),
            "telephone": input("Téléphone: "),
            "pays": input("Pays: "),
        }
        
        print("\nServices disponibles:")
        for i, (code, prix) in enumerate(gen.tarifs.items(), 1):
            print(f"  {i}. {code}: {prix}$")
        
        services = []
        while True:
            code = input("\nCode service (entrer pour terminer): ")
            if not code:
                break
            services.append({"code": code, "nom": code.replace("_", " ").title()})
        
        if services:
            numero, filepath = gen.generer_facture(client, services)
            print(f"\n✅ Facture {numero} créée: {filepath}")
    
    elif choix == "2":
        factures = gen.liste_factures()
        print(f"\n{len(factures)} factures:")
        for f in factures:
            print(f"  - {f.name}")