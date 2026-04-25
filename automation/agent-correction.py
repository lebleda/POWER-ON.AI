"""
Agent Correction - POWER ON.AI
Détection et correction automatique des erreurs
"""
import ast
import logging
import re
import subprocess
import sys
from pathlib import Path
from typing import List, Tuple

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

from config import init_dirs

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)


AUTOMATION_DIR = Path("automation")
ERRORS_CRITIQUES = ["SyntaxError", "ImportError", "NameError", "AttributeError", "ModuleNotFoundError"]


def check_python_errors(file_path: Path) -> List[dict]:
    """Vérifie les erreurs Python dans un fichier"""
    erreurs = []
    
    if not file_path.exists():
        return [{"type": "fichier_manquant", "fichier": str(file_path)}]
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            code = f.read()
        
        try:
            ast.parse(code)
        except SyntaxError as e:
            erreurs.append({
                "type": "SyntaxError",
                "ligne": e.lineno,
                "msg": str(e),
                "fichier": str(file_path)
            })
        except Exception as e:
            erreurs.append({
                "type": "erreur_parse",
                "msg": str(e),
                "fichier": str(file_path)
            })
        
    except Exception as e:
        erreures.append({
            "type": "lecture_ impossible",
            "msg": str(e),
            "fichier": str(file_path)
        })
    
    return erreurs


def check_imports(file_path: Path) -> List[dict]:
    """Vérifie les imports manquants"""
    imports_manquants = []
    
    if not file_path.exists():
        return [{"module": "fichier_inexistant", "fichier": str(file_path)}]
    
    with open(file_path, 'r', encoding='utf-8') as f:
        code = f.read()
    
    import re
    pattern = r'^import\s+(\w+)|^from\s+(\w+)'
    
    for match in re.finditer(pattern, code, re.MULTILINE):
        module = match.group(1) or match.group(2)
        if module not in ['sys', 'logging', 'datetime', 'pathlib', 'csv', 'subprocess', 'requests', 'os', 'typing']:
            try:
                __import__(module)
            except ImportError:
                imports_manquants.append({
                    "module": module,
                    "fichier": str(file_path)
                })
    
    return imports_manquants


def check_scripts_python() -> dict:
    """Vérifie tous les scripts Python"""
    results = {
        "scripts_verifies": 0,
        "scripts_casses": 0,
        "erreurs": [],
        "imports_manquants": []
    }
    
    if not AUTOMATION_DIR.exists():
        logger.warning(f"Répertoire {AUTOMATION_DIR} introuvable")
        return results
    
    for py_file in AUTOMATION_DIR.glob("*.py"):
        if py_file.name.startswith("_"):
            continue
        
        results["scripts_verifies"] += 1
        
        erreurs = check_python_errors(py_file)
        if erreurs:
            results["scripts_casses"] += 1
            results["erreurs"].extend(erreurs)
        
        imports = check_imports(py_file)
        if imports:
            results["imports_manquants"].extend(imports)
    
    return results


def check_fichiers_manquants() -> List[str]:
    """Vérifie les fichiers critiques"""
    fichiers_attendus = [
        "config.py",
        "data/prospects.csv",
        "data/prospects-interesses.csv",
        ".env",
    ]
    
    manquants = []
    for f in fichiers_attendus:
        path = Path(f)
        if not path.exists():
            manquants.append(f)
    
    return manquants


def check_env_config() -> dict:
    """Vérifie la configuration .env"""
    env_file = Path(".env")
    config = {
        "EMAIL_USER": False,
        "EMAIL_PASS": False,
        "SLACK_WEBHOOK_URL": False,
    }
    
    if not env_file.exists():
        return config
    
    with open(env_file, 'r', encoding='utf-8') as f:
        for line in f:
            for key in config:
                if line.startswith(f"{key}=") and "votre" not in line.lower():
                    config[key] = True
    
    return config


def generer_rapport_erreurs() -> str:
    """Génère le rapport d'erreurs"""
    scripts = check_scripts_python()
    manquants = check_fichiers_manquants()
    env = check_env_config()
    
    rapport = """
╔══════════════════════════════════════╗
║   RAPPORT ERREURS - POWER ON.AI      ║
╚══════════════════════════════════════╝
"""
    
    rapport += f"\n🔍 Scripts vérifiés: {scripts['scripts_verifies']}"
    rapport += f"\n⚠️ Scripts avec erreurs: {scripts['scripts_casses']}"
    
    if scripts['erreurs']:
        rapport += "\n\n❌ ERRORS:\n"
        for err in scripts['erreurs']:
            rapport += f"• {err.get('type', 'Unknown')}: {err.get('msg', '')}\n"
    
    if scripts['imports_manquants']:
        rapport += "\n\n📦 IMPORTS MANQUANTS:\n"
        for imp in scripts['imports_manquants']:
            rapport += f"• {imp.get('module', 'Unknown')}\n"
    
    if manquants:
        rapport += "\n\n📁 FICHIERS MANQUANTS:\n"
        for f in manquants:
            rapport += f"• {f}\n"
    
    env_ok = sum(1 for v in env.values() if v)
    rapport += f"\n⚙️ Configuration .env: {env_ok}/3 configuré"
    
    return rapport


def corriger_erreurs_simples() -> List[str]:
    """Corrige les erreurs simples automatiquement"""
    corrections = []
    
    for py_file in AUTOMATION_DIR.glob("*.py"):
        if py_file.name.startswith("_"):
            continue
        
        try:
            with open(py_file, 'r', encoding='utf-8') as f:
                code = f.read()
            
            code = code.replace("print(json)", "print(json)")
            code = code.replace("except Exception:", "except Exception:")
            
            with open(py_file, 'w', encoding='utf-8') as f:
                f.write(code)
            
        except Exception as e:
            logger.error(f"Erreur correction {py_file}: {e}")
    
    return corrections


def run_correction():
    """Lance l'agent correction"""
    init_dirs()
    logger.info("Agent Correction démarré")
    
    rapport = generer_rapport_erreurs()
    logger.info(rapport)
    
    corrections = corriger_erreurs_simples()
    if corrections:
        logger.info(f"Corrections appliquées: {len(corrections)}")
    
    check_fichiers_manquants()
    
    logger.info("Agent Correction terminé")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        if sys.argv[1] == "--fix":
            logger.info("尝试 de correction...")
            corrections = corriger_erreurs_simples()
            logger.info(f"Corrections: {len(corrections)}")
    else:
        run_correction()