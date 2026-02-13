from . import models

from datetime import datetime
import os

def register(user_store, portfolio_store, username, password) \
    -> (list[dict], list[dict]):
    """
    Добавляет в хранилище данных пользователя с логином <username> и паролем
    <password> и создаёт пустое портфолио. Перед самой операцией проверяет логин
    на уникальность и пароль. Автоматически генерирует новый ID.

    Args:
        user_store (list(dict)): Хранилище данных о пользователях.
        portfolio_store (list(dict)): Хранилище портфолио пользователей.
        username (str): Новый логин пользователя.
        password (str): Новый пароль пользователя.

    Returns:
        tuple(list(dict), list(dict)): Данные о новом пользователе платформы
        и его портфолио (в случае ошибки - кортеж пустых списков).
    """
    if len(user_store) != 0:
        for i in range(len(user_store)):
            if user_store[i]['username'] == username:
                print(f"Имя пользователя '{username}' уже занято.")
                return ([], [])
    try:
        ids = 0
        if len(user_store) != 0:
            ids = len(user_store)
        salt = os.urandom(16).decode('utf-8', errors='ignore')

        new_user = models.User(ids + 1, username, password, salt, \
                               datetime.utcnow())
        new_user.hashed_password(password)
        ucols = ['user_id', 'username', 'hashed_password', 'salt', \
                'registration_date']
        uvals = [new_user.user_id, new_user.username, \
                new_user.hashed_password, new_user.salt, \
                new_user.registration_date]
        user_store.append(dict(zip(ucols, uvals)))
        pcols = ['user_id', 'wallets']
        pvals = [new_user.user_id, {}]
        portfolio_store.append(dict(zip(pcols, pvals)))
        print(f"Пользователь '{username}' зарегистрирован", \
              f"(id={new_user.user_id}). Войдите: login --username", \
              f"{username} --password {'*'*len(password)}")
    except ValueError as e:
        print(f"{e}")
    finally:
        return (user_store, portfolio_store)

def login(user_store, username, password):
    """
    Осуществляет вход зарегистрированного пользователя на платформу и
    фиксирует текущую сессию. Перед самой операцией проверяет наличие логина
    <username> в хранилище данных, затем - соответствие введённого паспорта
    <password> с сохранённым в том же хранилище.

    Args:
        user_store (list(dict)): Хранилище данных о пользователях.
        username (str): Логин, с которым входит пользователь.
        password (str): Пароль, который вводит пользователь.

    Returns:
        (None): функция фиксирует сессию внутри платформы.
    """
    usernames = [user_store[i]['username'] \
                 for i in range(len(user_store))]
    if username not in usernames:
        print(f"Пользователь '{username}' не найден.")
    else:
        for i in range(len(user_store)):
            if username == user_store[i]['username']:
                curr_user = models.User(
                    user_store[i]['user_id'],
                    user_store[i]['username'],
                    user_store[i]['hashed_password'],
                    user_store[i]['salt'],
                    user_store[i]['registration_date']
                                       )
                if not curr_user.verify_password(password):
                    print("Неверный пароль.")
                else:
                    print(f"Вы вошли как '{username}'.")
