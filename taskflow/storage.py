import json
from pathlib import Path

DEFAULT_FILE = Path("tasks.json")


def load_tasks(path=DEFAULT_FILE):
    """Charge la liste des tâches ; liste vide si le fichier n'existe pas."""
    if not Path(path).exists():
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks, path=DEFAULT_FILE):
    """Enregistre la liste des tâches au format JSON."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)
