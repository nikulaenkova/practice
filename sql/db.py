"""Работа с базой «Практика»: python sql/db.py create | show | queries | backup"""
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE / "Практика.db"
COPY = HERE / "Практика_копия.db"
DUMP = HERE / "backup.sql"
TABLES = ("users", "categories", "tasks")


def print_rows(cursor):
    rows = [[column[0] for column in cursor.description]] + [[str(value) for value in row] for row in cursor]
    widths = [max(len(row[i]) for row in rows) for i in range(len(rows[0]))]
    for row in rows:
        print("  ".join(value.ljust(width) for value, width in zip(row, widths)).rstrip())
    print()


def build(path, script):
    """Создаёт базу заново из SQL-скрипта."""
    path.unlink(missing_ok=True)
    with closing(sqlite3.connect(path)) as db:
        db.executescript(script.read_text(encoding="utf-8"))


def count(path):
    with closing(sqlite3.connect(path)) as db:
        return {table: db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0] for table in TABLES}


def create():
    build(DB, HERE / "practice.sql")
    print("База создана:", count(DB))


def show():
    with closing(sqlite3.connect(DB)) as db:
        for table in TABLES:
            print(f"[{table}]")
            print_rows(db.execute(f"SELECT * FROM {table}"))


def queries():
    text = (HERE / "queries.sql").read_text(encoding="utf-8")
    with closing(sqlite3.connect(DB)) as db:
        for query in text.split("\n\n"):
            print(query.strip())
            print_rows(db.execute(query))


def backup():
    with closing(sqlite3.connect(DB)) as db:
        DUMP.write_text("\n".join(db.iterdump()), encoding="utf-8")
    build(COPY, DUMP)
    print("Исходная база:", count(DB))
    print("Новая база:   ", count(COPY))
    print("Число строк совпадает" if count(DB) == count(COPY) else "ОШИБКА: число строк различается")


if __name__ == "__main__":
    commands = {"create": create, "show": show, "queries": queries, "backup": backup}
    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    if sys.argv[1] != "create" and not DB.exists():
        sys.exit("Сначала создайте базу: python sql/db.py create")
    commands[sys.argv[1]]()
