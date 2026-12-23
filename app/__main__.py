"""Запуск: python -m app"""
import tkinter as tk
from pathlib import Path

from app.gui import TaskWindow
from app.login import LoginWindow

DATA = Path(__file__).resolve().parent.parent / "data"


def main():
    DATA.mkdir(exist_ok=True)
    root = tk.Tk()
    LoginWindow(root, DATA / "user.json", lambda: TaskWindow(root, DATA / "tasks.json"))
    root.mainloop()


if __name__ == "__main__":
    main()
