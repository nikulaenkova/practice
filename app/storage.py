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
            year = datetime.strptime(due, DATE_FORMAT).year
        except ValueError:
            year = 0
        if len(due) != 10 or year < 2000:
            raise TaskError("Срок нужен в формате ДД.ММ.ГГГГ, например 25.12.2026")
    return {"title": title, "due": due, "done": False}


def is_task(item):
    """Проверяет задачу из файла по тем же правилам, что и ввод."""
    try:
        make_task(item["title"], item["due"])
    except (TaskError, TypeError, KeyError, AttributeError):
        return False
    return True


def save_tasks(path, tasks):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


def load_tasks(path):
    try:
        with open(path, encoding="utf-8") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        raise TaskError("Файл не найден")
    except OSError:
        raise TaskError("Не удалось открыть файл. Проверьте, что он доступен")
    except ValueError:  # не JSON или не текст в UTF-8
        raise TaskError("Это не файл задач: внутри не JSON")
    if not isinstance(tasks, list) or not all(is_task(task) for task in tasks):
        raise TaskError("В файле нет списка задач")
    return tasks
