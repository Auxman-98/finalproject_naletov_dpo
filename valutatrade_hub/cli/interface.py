from valutatrade_hub.core import utils
from valutatrade_hub.core import usecases

import prompt
import shlex

def run():
    """
    Запускает консольный интерфейс Основного Сервиса, в нём считывает и выполняет
    пользовательские команды. В случае попытки вызова неизвестной функции
    или использования некорректных параметров выводит сообщение об ошибке.

    Args:
    -----
        (None): функция не принимает аргументов.

    Returns:
    --------
        None: результат выполнения не возвращается из функции.
    """
    while True:
        USERS = r'data/users.json'
        PORTFOLIOS = r'data/portfolios.json'

        user_input = prompt.string("> ")
        args = shlex.split(user_input, posix=False)
        match args[0]:
            case "register":
                if (args[1].lstrip('--') != "username"):
                    print(f"Неизвестный аргумент {args[1].lstrip('--')}.",\
                          "Попробуйте снова.")
                elif args[2].startswith('--'):
                    args.insert(2, '')
                elif (args[3].lstrip('--') != "password"):
                    print(f"Неизвестный аргумент {args[3].lstrip('--')}.",\
                          "Попробуйте снова.")
                else:
                    username = args[2]
                    password = args[4]

                    user_store = utils.load_data(USERS)
                    portfolio_store = utils.load_data(PORTFOLIOS)
                    user_store, portfolio_store = usecases.register(user_store, \
                        portfolio_store, username, password)
                    utils.save_data(USERS, user_store)
                    utils.save_data(PORTFOLIOS, portfolio_store)
            case "login":
                if (args[1].lstrip('--') != "username"):
                    print(f"Неизвестный аргумент {args[1].lstrip('--')}.",\
                          "Попробуйте снова.")
                elif (args[3].lstrip('--') != "password"):
                    print(f"Неизвестный аргумент {args[3].lstrip('--')}.",\
                          "Попробуйте снова.")
                else:
                    username = args[2]
                    password = args[4]

                    user_store = utils.load_data(USERS)
                    usecases.login(user_store, username, password)
            case "exit":
                exit()
            case _:
                print(f"Неизвестная функция {args[0]}. Попробуйте снова.")
        pass
