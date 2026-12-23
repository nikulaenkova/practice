"""Пользователь и пароль. Сам пароль не хранится: в файле только соль и хеш."""
import hashlib
import hmac
import json
import os

MIN_PASSWORD = 8


class AuthError(Exception):
    """Ошибка, текст которой можно показать пользователю."""


def hash_password(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1).hex()


def create_user(path, login, password):
    login = login.strip()
    if not login:
        raise AuthError("Введите логин")
    if len(password) < MIN_PASSWORD:
        raise AuthError(f"Пароль должен быть не короче {MIN_PASSWORD} символов")
    salt = os.urandom(16)
    user = {"login": login, "salt": salt.hex(), "hash": hash_password(password, salt)}
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(user, file)
    except OSError:
        raise AuthError("Не удалось записать файл пользователя")


def check_user(path, login, password):
    try:
        with open(path, encoding="utf-8") as file:
            user = json.load(file)
        found = hash_password(password, bytes.fromhex(user["salt"]))
        saved_login, saved_hash = user["login"], str(user["hash"])
    except (OSError, ValueError, KeyError, TypeError):
        raise AuthError("Файл пользователя повреждён")
    # одно сообщение на обе ошибки: не подсказываем, что именно неверно
    if login.strip() != saved_login or not hmac.compare_digest(found.encode(), saved_hash.encode()):
        raise AuthError("Неверный логин или пароль")
