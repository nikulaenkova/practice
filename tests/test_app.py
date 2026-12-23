"""Запуск: python -m unittest -v"""
import tempfile
import unittest
from pathlib import Path

from app.auth import AuthError, check_user, create_user
from app.storage import TaskError, load_tasks, make_task, save_tasks


class AppTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "file.json"

    def test_save_and_load(self):
        """Сохранённые задачи читаются без изменений"""
        tasks = [make_task("Сдать отчёт", "29.12.2026")]
        save_tasks(self.path, tasks)
        self.assertEqual(load_tasks(self.path), tasks)

    def test_empty_title(self):
        """Пустое название не принимается"""
        with self.assertRaises(TaskError):
            make_task("", "")
        with self.assertRaises(TaskError):
            make_task("   ", "")

    def test_wrong_date(self):
        """Несуществующая дата не принимается"""
        for due in ("31.02.2026", "1.1.2026", "01.01.0026"):
            with self.subTest(due=due), self.assertRaises(TaskError):
                make_task("Задача", due)

    def test_wrong_file(self):
        """Файл другого формата не открывается"""
        for content in ("просто текст".encode(), b"\x89PNG\r\n", b"{}", b"null", b'[{"title": "a"}]', b'[{"title": "", "due": ""}]', b"[1]"):
            with self.subTest(content=content):
                self.path.write_bytes(content)
                with self.assertRaises(TaskError):
                    load_tasks(self.path)

    def test_login(self):
        """Верный пароль подходит, неверный нет, в файле пароля нет"""
        create_user(self.path, "student", "long-test-value")
        check_user(self.path, "student", "long-test-value")
        with self.assertRaises(AuthError):
            check_user(self.path, "student", "other-value")
        self.assertNotIn("long-test-value", self.path.read_text(encoding="utf-8"))

    def test_broken_user_file(self):
        """Повреждённый файл пользователя даёт понятную ошибку"""
        for content in ("", "{}", '{"login": "student", "salt": "00", "hash": 5}'):
            with self.subTest(content=content):
                self.path.write_text(content, encoding="utf-8")
                with self.assertRaises(AuthError):
                    check_user(self.path, "student", "long-test-value")


if __name__ == "__main__":
    unittest.main()
