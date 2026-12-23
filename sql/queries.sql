-- 1. SELECT: все категории
SELECT id, name FROM categories;

-- 2. WHERE: невыполненные задачи
SELECT title, due FROM tasks WHERE done = 0;

-- 3. ORDER BY: задачи по сроку, ближайшие сверху
SELECT title, due FROM tasks ORDER BY due;

-- 4. JOIN: задача, исполнитель и категория
SELECT tasks.title, users.login, categories.name AS category
FROM tasks
JOIN users ON users.id = tasks.user_id
JOIN categories ON categories.id = tasks.category_id;

-- 5. GROUP BY: сколько задач у каждого исполнителя
SELECT users.login, COUNT(*) AS task_count
FROM tasks
JOIN users ON users.id = tasks.user_id
GROUP BY users.login;
