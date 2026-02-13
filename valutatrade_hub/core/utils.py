import json

USERS_FILE = r'data/users.json'
PORTFOLIOS_FILE = r'data/portfolios.json'
RATES_FILE = r'data/rates.json'

def load_data(filepath):
    """
    Загружает данные из JSON-файла по заданному пути. В случае отсутствия
    файла по заданному пути возвращает пустой список.

    Args:
    -----
        filepath (str): путь в системе, по которому доступен файл.

    Returns:
    --------
        list[dict]: данные из файла, в случае пустого файла - пустой список.
    """
    data = []
    with open(filepath, 'r', encoding="utf-8") as f:
        data = json.load(f)
    return data

def save_data(filepath, data):
    """
    Сохраняет данные в JSON-файл.

    Args:
    -----
        filepath (str): путь в системе, по которому должен быть доступен файл.
        data (list[dict]): данные, которые нужно сохранить.

    Returns:
    --------
        None: результат выполнения не возвращается из функции.
    """
    with open(filepath, 'w', encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
