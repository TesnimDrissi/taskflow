from datetime import date

PRIORITES = ("basse", "normale", "haute")


def add_task(tasks, title, priority="normale"):
    """Ajoute une tâche à la liste et la retourne."""
    if not title.strip():
        raise ValueError("Le titre ne peut pas être vide")
    if priority not in PRIORITES:
        raise ValueError("Priorité invalide")
    new_id = max((t["id"] for t in tasks), default=0) + 1
    task = {
        "id": new_id,
        "title": title.strip(),
        "priority": priority,
        "done": False,
        "created": date.today().isoformat(),
    }
    tasks.append(task)
    return task


def list_tasks(tasks, only_pending=False):
    """Retourne les tâches, éventuellement seulement celles à faire."""
    if only_pending:
        return [t for t in tasks if not t["done"]]
    return list(tasks)


def complete_task(tasks, task_id):
    """Marque la tâche comme terminée et la retourne.
    Lève KeyError si l'identifiant n'existe pas."""
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            return t
    raise KeyError(task_id)


def delete_task(tasks, task_id):
    """Supprime la tâche de la liste et la retourne.
    Lève KeyError si l'identifiant n'existe pas."""
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            return tasks.pop(i)
    raise KeyError(task_id)


def search_tasks(tasks, keyword):
    """Retourne les tâches dont le titre contient le mot-clé
    (sans tenir compte des majuscules)."""
    keyword = keyword.lower()
    return [t for t in tasks if keyword in t["title"].lower()]


def stats(tasks):
    """Retourne un dictionnaire {"total": ..., "done": ..., "pending": ...}."""
    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    return {"total": total, "done": done, "pending": total - done}
