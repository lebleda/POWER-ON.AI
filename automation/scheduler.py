"""
Scheduler - POWER ON.AI
Lance les agents automatiquement chaque jour
"""

import time
import datetime
import os
from pathlib import Path

AGENTS = {
    "recherche": "agent-recherche.py",
    "commercial": "agent-commercial.py",
    "analyse": "agent-analyse.py",
    "creation": "agent-creation.py",
    "suivi": "agent-suivi.py"
}

SCHEDULE = {
    7: "recherche",    # 7h00 - Agent Recherche
    10: "commercial",  # 10h00 - Agent Commercial
    14: "analyse",     # 14h00 - Agent Analyse
    15: "creation",    # 15h00 - Agent Creation
    17: "suivi"        # 17h00 - Agent Suivi
}

LOG_FILE = Path("logs/activity.log")

def log_action(agent, message):
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"[{date}] {agent}: {message}\n")

def run_agent(nom_agent):
    script = AGENTS.get(nom_agent)
    if not script:
        return
    
    script_path = Path(__file__).parent / script
    
    if script_path.exists():
        print(f"Lancement {nom_agent}...")
        os.system(f"python {script_path}")
        log_action(nom_agent, "Termine")
    else:
        log_action(nom_agent, f"Script non trouve: {script}")

def is_jour_ouvrable():
    return datetime.datetime.now().weekday() < 6

def run_daily():
    if not is_jour_ouvrable():
        print("Jour ferie - Pas d'activite")
        return
    
    for heure, agent in SCHEDULE.items():
        run_agent(agent)
        time.sleep(1)

def run_continu(check_interval=3600):
    print("=" * 50)
    print("POWER ON.AI -Scheduler demarre")
    print("=" * 50)
    
    while True:
        try:
            maintenant = datetime.datetime.now()
            heure = maintenant.hour
            
            if 7 <= heure <= 18 and is_jour_ouvrable():
                if heure in SCHEDULE:
                    run_agent(SCHEDULE[heure])
            
            print(f"[{maintenant}] En attente... Prochain check dans {check_interval}s")
            time.sleep(check_interval)
            
        except KeyboardInterrupt:
            print("\nArret du scheduler")
            break
        except Exception as e:
            log_action("scheduler", f"Erreur: {e}")
            time.sleep(60)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        if sys.argv[1] == "--daily":
            run_daily()
        elif sys.argv[1] == "--daemon":
            run_continu()
        else:
            run_agent(sys.argv[1])
    else:
        run_daily()