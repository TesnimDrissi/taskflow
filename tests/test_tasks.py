import pytest

from taskflow import tasks as tk


def test_add_task():
    data = []
    t = tk.add_task(data, "Réviser Git")
    assert t["id"] == 1 and len(data) == 1


def test_add_task_titre_vide():
    with pytest.raises(ValueError):
        tk.add_task([], " ")


def test_list_pending():
    data = []
    tk.add_task(data, "A")
    tk.add_task(data, "B")
    data[0]["done"] = True
    assert len(tk.list_tasks(data, only_pending=True)) == 1


def test_complete_task():
    data = []
    tk.add_task(data, "A")
    tk.complete_task(data, 1)
    assert data[0]["done"] is True


def test_complete_inexistante():
    with pytest.raises(KeyError):
        tk.complete_task([], 42)


def test_delete_task():
    data = []
    tk.add_task(data, "A")
    tk.delete_task(data, 1)
    assert data == []


def test_search_task():
    data = []
    tk.add_task(data, "Réviser Git")
    tk.add_task(data, "Acheter du pain")
    assert len(tk.search_tasks(data, "git")) == 1


def test_stats():
    data = []
    tk.add_task(data, "A")
    tk.add_task(data, "B")
    tk.complete_task(data, 1)
    assert tk.stats(data) == {"total": 2, "done": 1, "pending": 1}
