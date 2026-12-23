"""Задачи: проверка ввода, сохранение в файл и чтение из файла."""
import json
from datetime import datetime

DATE_FORMAT = "%d.%m.%Y"


class TaskError(Exception):
    """Ошибка, текст которой можно показать пользователю."""


def make_task(title, due):
    """Создаёт задачу. Срок можно не указывать."""
    title, due = title.strip(), due.strip()
    if not title:
        raise TaskError("Введите название задачи")
    if due:
        try:
            datetime.strptime(due, DATE_FORMAT)
        except ValueError:
            raise TaskError("Срок нужен в формате ДД.ММ.ГГГГ, например 25.12.2026")
    return {"title": title, "due": due, "done": False}


def is_task(item):
    return isinstance(item, dict) and all(isinstance(item.get(key), str) for key in ("title", "due"))


def save_tasks(path, tasks):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


def load_tasks(path):
    try:
        with open(path, encoding="utf-8") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        raise TaskError("Файл не найден")
    except ValueError:  # не JSON или не текст в UTF-8
        raise TaskError("Это не файл задач: внутри не JSON")
    if not isinstance(tasks, list) or not all(is_task(task) for task in tasks):
        raise TaskError("В файле нет списка задач")
    return tasks
