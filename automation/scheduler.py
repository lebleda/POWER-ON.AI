"""
Scheduler - POWER ON.AI
Lance les agents automatiquement chaque jour
"""
import datetime
import logging
import os
import time
from pathlib import Path

from automation.config import init_dirs

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

AGENTS = {
    "recherche": "agent-recherche.py",
    "commercial": "agent-commercial.py",
    "analyse": "agent-analyse.py",
    "creation": "agent-creation.py",
    "suivi": "agent-suivi.py",
    "patron": "agent-patron.py"
}

SCHEDULE = {
    7: "recherche",
    10: "commercial",
    14: "analyse",
    15: "creation",
    17: "suivi",
    18: "patron"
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
        logger.info(f"Lancement {nom_agent}...")
        result = os.system(f"python {script_path}")
        if result == 0:
            log_action(nom_agent, "Termine")
        else:
            log_action(nom_agent, f"Erreur (code {result})")
    else:
        log_action(nom_agent, f"Script non trouve: {script}")

def is_jour_ouvrable():
    return datetime.datetime.now().weekday() < 6

def run_daily():
    init_dirs()
    if not is_jour_ouvrable():
        logger.info("Jour ferie - Pas d'activite")
        return

    for heure, agent in SCHEDULE.items():
        run_agent(agent)

def run_continu(check_interval=3600):
    init_dirs()
    logger.info("=" * 50)
    logger.info("POWER ON.AI - Scheduler demarre")
    logger.info("=" * 50)

    while True:
        try:
            maintenant = datetime.datetime.now()
            heure = maintenant.hour

            if 7 <= heure <= 18 and is_jour_ouvrable():
                if heure in SCHEDULE:
                    run_agent(SCHEDULE[heure])

            logger.info(f"[{maintenant}] En attente...")
            time.sleep(check_interval)

        except KeyboardInterrupt:
            logger.info("Arret du scheduler")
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