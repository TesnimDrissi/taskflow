import argparse

from taskflow import tasks as tk
from taskflow.storage import load_tasks, save_tasks


def build_parser():
    parser = argparse.ArgumentParser(prog="taskflow",
                                     description="Gestionnaire de tâches")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="ajouter une tâche")
    p_add.add_argument("title")
    p_add.add_argument("--priority", default="normale")

    p_list = sub.add_parser("list", help="lister les tâches")
    p_list.add_argument("--pending", action="store_true")



    p_delete = sub.add_parser("delete", help="supprimer une tâche")
    p_delete.add_argument("id", type=int)


    sub.add_parser("stats", help="afficher les statistiques")


    p_search = sub.add_parser("search", help="rechercher des tâches")
    p_search.add_argument("keyword")

    p_done = sub.add_parser("done", help="marquer une tâche comme terminée")
    p_done.add_argument("id", type=int)




    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    data = load_tasks()

    if args.command == "add":
        task = tk.add_task(data, args.title, args.priority)
        save_tasks(data)
        print(f"Tâche #{task['id']} ajoutée : {task['title']}")
    elif args.command == "list":
        for t in tk.list_tasks(data, args.pending):
            mark = "x" if t["done"] else " "
            print(f"[{mark}] #{t['id']} {t['title']} ({t['priority']})")

    elif args.command == "delete":
        task = tk.delete_task(data, args.id)
        save_tasks(data)
        print(f"Tâche #{task['id']} supprimée : {task['title']}")


    elif args.command == "stats":
        s = tk.stats(data)
        print(f"Total : {s['total']} | Terminées : {s['done']} | Restantes : {s['pending']}")

    elif args.command == "search":
        for t in tk.search_tasks(data, args.keyword):
            mark = "x" if t["done"] else " "
            print(f"[{mark}] #{t['id']} {t['title']} ({t['priority']})")

            
    elif args.command == "done":
        task = tk.complete_task(data, args.id)
        save_tasks(data)
        print(f"Tâche #{task['id']} terminée : {task['title']}")        





if __name__ == "__main__":
    main()
