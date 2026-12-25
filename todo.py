import datetime

tasks = []


def add_task(title: str, priority: str = "обычный") -> dict:
    """Добавляет новую задачу в список."""
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Название задачи не может быть пустым.")

    allowed = {"низкий", "обычный", "высокий"}
    priority = priority.strip().lower()
    if priority not in allowed:
        raise ValueError(f"Приоритет должен быть одним из: {', '.join(allowed)}")

    task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "priority": priority,
        "done": False,
        "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    tasks.append(task)
    print(f"✅ Задача #{task['id']} добавлена: «{task['title']}» (приоритет: {task['priority']})")
    return task


def list_tasks(show_done: bool = True, sort_by: str = "id") -> list:
    """
    Выводит все задачи в консоль.
    """
    visible = tasks if show_done else [t for t in tasks if not t["done"]]

    if not visible:
        print("📭 Список задач пуст." if show_done else "📭 Нет активных задач.")
        return []

    if sort_by == "id":
        visible = sorted(visible, key=lambda t: t["id"])
    elif sort_by == "priority":
        order = {"высокий": 0, "обычный": 1, "низкий": 2}
        visible = sorted(visible, key=lambda t: (order[t["priority"]], t["id"]))
    elif sort_by == "created_at":
        visible = sorted(visible, key=lambda t: t["created_at"])
    else:
        raise ValueError(f"Неизвестный способ сортировки: {sort_by}")

    total = len(tasks)
    done_count = sum(1 for t in tasks if t["done"])
    print(f"\n📋 Задачи ({len(visible)} из {total} | выполнено: {done_count}):")
    print("─" * 60)

    for t in visible:
        mark = "✔" if t["done"] else "○"
        prio_icon = {"высокий": "🔴", "обычный": "🟡", "низкий": "🟢"}[t["priority"]]
        title = t["title"]
        if t["done"]:
            title = f"~{title}~"
        print(f"  #{t['id']:<3} {mark} {prio_icon} [{t['priority']:<7}] {title}")
        print(f"        создано: {t['created_at']}")

    print("─" * 60)
    return visible


def cli_add_task():
    """CLI-обёртка: спрашивает данные и добавляет задачу."""
    title = input("Введите название задачи: ").strip()
    if not title:
        print("❌ Название не может быть пустым.")
        return
    priority = input("Приоритет (низкий/обычный/высокий) [обычный]: ").strip() or "обычный"
    try:
        add_task(title, priority)
    except ValueError as e:
        print(f"❌ Ошибка: {e}")


def cli_list_tasks():
    """CLI-обёртка: спрашивает фильтр и сортировку, потом показывает список."""
    show_done_raw = input("Показывать выполненные? (д/н) [д]: ").strip().lower()
    show_done = show_done_raw != "н"
    sort_raw = input("Сортировка (id/priority/created_at) [id]: ").strip().lower() or "id"
    try:
        list_tasks(show_done=show_done, sort_by=sort_raw)
    except ValueError as e:
        print(f"❌ Ошибка: {e}")


if __name__ == "__main__":
    cli_add_task()
    cli_add_task()
    cli_list_tasks()