"""Запуск: python -m app"""
import tkinter as tk
from pathlib import Path

from app.gui import TaskWindow

DATA = Path(__file__).resolve().parent.parent / "data"


def main():
    DATA.mkdir(exist_ok=True)
    root = tk.Tk()
    TaskWindow(root, DATA / "tasks.json")
    root.mainloop()


if __name__ == "__main__":
    main()
