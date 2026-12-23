"""Форма входа. При первом запуске создаёт пользователя."""
import tkinter as tk
from tkinter import ttk

from app.auth import AuthError, check_user, create_user


class LoginWindow(ttk.Frame):
    def __init__(self, root, path, on_success):
        super().__init__(root, padding=24)
        self.path = path
        self.on_success = on_success
        self.first_run = not path.exists()
        root.title("Вход")

        heading = "Создайте пользователя" if self.first_run else "Вход в менеджер задач"
        ttk.Label(self, text=heading, font=("Segoe UI", 13)).pack(anchor="w", pady=(0, 10))
        ttk.Label(self, text="Логин").pack(anchor="w")
        self.login_entry = ttk.Entry(self, width=34)
        self.login_entry.pack(pady=(0, 8))
        ttk.Label(self, text="Пароль").pack(anchor="w")
        self.password_entry = ttk.Entry(self, width=34, show="•")
        self.password_entry.pack(pady=(0, 12))
        self.button = ttk.Button(self, text="Создать" if self.first_run else "Войти", command=self.submit)
        self.button.pack(anchor="w")
        self.status = tk.Label(self, anchor="w", fg="#b00020", wraplength=280, justify="left")
        self.status.pack(fill="x", pady=(10, 0))
        self.pack(fill="both", expand=True)

    def submit(self):
        action = create_user if self.first_run else check_user
        try:
            action(self.path, self.login_entry.get(), self.password_entry.get())
        except AuthError as error:
            self.status.config(text=f"Ошибка: {error}")
            return
        self.destroy()
        self.on_success()
