"""Окно со списком задач."""
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, ttk

from app.storage import TaskError, load_tasks, make_task, save_tasks


class TaskWindow(ttk.Frame):
    def __init__(self, root, path):
        super().__init__(root, padding=12)
        self.path = path
        self.tasks = []
        root.title("Менеджер задач")

        form = ttk.Frame(self)
        form.pack(fill="x")
        ttk.Label(form, text="Задача").grid(row=0, column=0, sticky="w")
        ttk.Label(form, text="Срок (ДД.ММ.ГГГГ)").grid(row=0, column=1, sticky="w", padx=8)
        self.title_entry = ttk.Entry(form, width=42)
        self.title_entry.grid(row=1, column=0)
        self.due_entry = ttk.Entry(form, width=18)
        self.due_entry.grid(row=1, column=1, padx=8)
        ttk.Button(form, text="Добавить", command=self.add).grid(row=1, column=2)

        self.table = ttk.Treeview(self, columns=("title", "due", "done"), show="headings", height=9)
        self.table.heading("title", text="Задача")
        self.table.heading("due", text="Срок")
        self.table.heading("done", text="Готово")
        self.table.column("done", width=70, anchor="center")
        self.table.column("title", width=330)
        self.table.column("due", width=110, anchor="center")
        self.table.pack(fill="both", expand=True, pady=10)

        self.buttons = ttk.Frame(self)
        self.buttons.pack(fill="x")
        ttk.Button(self.buttons, text="Открыть файл", command=self.choose_file).pack(side="left")
        ttk.Button(self.buttons, text="Сохранить", command=self.save).pack(side="left", padx=8)
        ttk.Button(self.buttons, text="Удалить", command=self.delete).pack(side="left")
        ttk.Button(self.buttons, text="Готово", command=self.toggle_done).pack(side="left", padx=8)

        self.status = tk.Label(self, anchor="w")
        self.status.pack(fill="x", pady=(10, 0))
        self.pack(fill="both", expand=True)
        if path.exists() and not self.open_file(path):
            self.keep_broken_file()

    def keep_broken_file(self):
        """Переименовывает повреждённый файл, чтобы сохранение его не затёрло."""
        copy = self.path.with_suffix(".bad")
        try:
            self.path.replace(copy)
        except OSError:
            return
        self.show(f"Ошибка: файл задач повреждён, он сохранён как {copy.name}", error=True)

    def show(self, text, error=False):
        self.status.config(text=text, fg="#b00020" if error else "#1b5e20")

    def refresh(self):
        self.table.delete(*self.table.get_children())
        for number, task in enumerate(self.tasks):
            self.table.insert("", "end", iid=number, values=(task["title"], task["due"], "да" if task.get("done") else ""))

    def add(self):
        try:
            task = make_task(self.title_entry.get(), self.due_entry.get())
        except TaskError as error:
            self.show(f"Ошибка: {error}", error=True)
            return
        self.tasks.append(task)
        self.refresh()
        self.title_entry.delete(0, "end")
        self.due_entry.delete(0, "end")
        self.show("Задача добавлена. Не забудьте сохранить")

    def selected(self):
        """Номер выбранной задачи или None, если ничего не выбрано."""
        rows = self.table.selection()
        if not rows:
            self.show("Ошибка: сначала выберите задачу в списке", error=True)
            return None
        return int(rows[0])

    def delete(self):
        number = self.selected()
        if number is not None:
            task = self.tasks.pop(number)
            self.refresh()
            self.show(f"Удалена задача: {task['title']}")

    def toggle_done(self):
        """Отмечает задачу выполненной или снимает отметку."""
        number = self.selected()
        if number is not None:
            task = self.tasks[number]
            task["done"] = not task.get("done")
            self.refresh()
            self.table.selection_set(str(number))  # задача остаётся выбранной
            self.show("Задача выполнена" if task["done"] else "Отметка снята")

    def save(self):
        try:
            save_tasks(self.path, self.tasks)
        except OSError:
            self.show("Ошибка: не удалось записать файл. Проверьте, что он доступен", error=True)
            return
        self.show(f"Сохранено задач: {len(self.tasks)}. Файл: {self.path.name}")

    def choose_file(self):
        name = filedialog.askopenfilename(filetypes=[("Файлы задач", "*.json"), ("Все файлы", "*.*")])
        if name:
            self.open_file(Path(name))

    def open_file(self, path):
        try:
            self.tasks = load_tasks(path)
        except TaskError as error:
            self.show(f"Ошибка: {error}", error=True)
            return False
        self.path = path  # сохраняем туда же, откуда открыли
        self.refresh()
        self.show(f"Открыто задач: {len(self.tasks)}")
        return True
