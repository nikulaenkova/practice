-- База «Практика»: 3 таблицы, по 5 записей в каждой
PRAGMA foreign_keys = ON;

CREATE TABLE users (
    id    INTEGER PRIMARY KEY,
    login TEXT NOT NULL UNIQUE,
    role  TEXT NOT NULL
);

CREATE TABLE categories (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE tasks (
    id          INTEGER PRIMARY KEY,
    title       TEXT NOT NULL,
    due         TEXT NOT NULL,                        -- ГГГГ-ММ-ДД, чтобы сортировалось по дате
    done        INTEGER NOT NULL DEFAULT 0 CHECK (done IN (0, 1)),
    user_id     INTEGER NOT NULL REFERENCES users (id),
    category_id INTEGER NOT NULL REFERENCES categories (id)
);

INSERT INTO users (id, login, role) VALUES
    (1, 'student', 'студент'),
    (2, 'mentor', 'наставник'),
    (3, 'teacher', 'преподаватель'),
    (4, 'tester', 'тестировщик'),
    (5, 'admin', 'администратор');

INSERT INTO categories (id, name) VALUES
    (1, 'Документы'), (2, 'Сеть'), (3, 'Код'), (4, 'База данных'), (5, 'Отчёт');

INSERT INTO tasks (id, title, due, done, user_id, category_id) VALUES
    (1, 'Заполнить журнал', '2026-12-24', 0, 1, 1),
    (2, 'Проверить сеть', '2026-12-25', 0, 1, 2),
    (3, 'Написать тесты', '2026-12-23', 1, 4, 3),
    (4, 'Сделать резервную копию БД', '2026-12-26', 1, 5, 4),
    (5, 'Подготовить отчёт', '2026-12-29', 0, 1, 5);
