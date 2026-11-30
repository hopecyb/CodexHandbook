from ..repositories.memory import load_tasks


def find_visible_tasks(owner):
    tasks = load_tasks()
    visible = [task for task in tasks if task["owner"] == owner and not task["archived"]]
    return [{"id": task["id"], "title": task["title"]} for task in sorted(visible, key=lambda task: task["id"])]
