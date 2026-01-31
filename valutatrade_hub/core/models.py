import hashlib

class User(user_id: int, username: str, hashed_password: str, salt: str, registration_date: datetime):
    """Класс для представления пользователя с защищёнными атрибутами."""
    def __init__(self):
        self._user_id = user_id
        self._username = username
        self._hashed_password = hashed_password
        self._salt = salt
        self._registration_date = registration_date

    @property
    def user_id(self) -> int:
        """Возвращает уникальный ID пользователя."""
        return self._user_id

    @property
    def username(self) -> str:
        """Возвращает логин пользователя."""
        return self._username

    @username.setter
    def username(self, new_username: str):
        """Изменяет логин с предварительной валидацией."""
        if len(new_username) == 0:
            raise ValueError("Имя не может быть пустым.")
        self._username = new_username

    @property
    def hashed_password(self) -> str:
        """Возвращает хешированный пароль пользователя."""
        return self._hashed_password

    @property
    def salt(self) -> str:
        """Возвращает соль к паролю пользователя."""
        return self._salt

    @hashed_password.setter
    def hashed_password(self, new_hash: str):
        """Изменяет пароль с предварительной валидацией."""
        if len(new_hash) < 4:
            raise ValueError("Пароль не может быть короче 4 символов.")
        self._hashed_password = new_hash

    @property
    def registration_date(self) -> str:
        """Возвращает дату регистрации пользователя."""
        return f"{self._registration_date}"

    def get_user_info(self):
        """Возвращает публичную информацию о пользователе."""
        print("User ID:", self.user_id)
        print("Username:", self.username)
        print("Signed up at:", self.registration_date)

    def change_password(self, new_password: str) -> str:
        """Возвращает новый хешированный пароль."""
        sha256 = hashlib.sha256()
        sha256.update(new_password + self.salt)
        return sha256.hexdigest()

class Wallet(currency_code: str, balance: float):
    """Класс для представления кошелька для одной конкретной валюты."""
    def __init__(self):
        self.currency_code = currency_code
        self._balance = balance

    @property
    def balance(self) -> float:
        """Возвращает текущий баланс пользователя."""
        return self._balance

    @balance.setter
    def balance(self, new_value: float):
        """Изменяет баланс с предварительной валидацией."""
        if new_value < 0:
            raise ValueError("Баланс не может быть отрицательным!")
        if type(new_value) is not float:
            raise TypeError("Баланс должен быть числом с запятой!")

        self._balance = new_value

    def deposit(self, amount: float):
        """Осуществляет пополнение баланса на указанную сумму."""
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной!")
        self.balance(balance() + amount)

    def withdraw(self, amount: float):
        """Осуществляет снятие средств (если баланс позволяет)."""
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной!")
        if self.balance() < amount:
            raise ValueError("Запрошенная сумма превышает текущий баланс!")

        self.balance(balance() - amount)

    def get_balance_info():
        """Выводит информацию о текущем балансе."""
        print(f"Баланс на счёте: {self.balance()} {self.currency_code}")

class Portfolio(user_id: int, wallets: dict[str, Wallet]):
    """Класс для управления всеми кошельками одного пользователя."""
    def __init__(self):
        self._user_id = user_id
        self._wallets = wallets

    @property
    def user(self) -> int:
        """Возвращает объект пользователя."""
        return self._user_id

    @property
    def wallets(self) -> dict[str, Wallet]:
        """Возвращает копию словаря кошельков."""
        return self._wallets

    @wallets.setter
    def wallets(self, new_curr: str):
        """Добавляет новый кошелёк в портфолио."""
        wallets[new_curr] = Wallet(new_curr, 0.0)

    def add_currency(self, currency_code: str):
        """Добавляет новый кошелёк в портфель (если его ещё нет)."""
        for code in list(self.wallets()):
            if code == currency_code:
                raise ValueError("Кошелёк для данной валюты уже существует!")
        self.wallets(code)

    def get_total_value(self, base_currency='USD': str) -> float:
        """
        Возвращает общую стоимость всех валют пользователя в указанной
        базовой валюте (по курсам, полученным из API, или фиктивным данным).
        """
        exchange_rates = {}
        for code in list(self.wallets()):
            exchange_rates[code] = 100.00
        total_value = 0.0

        for code in list(self.wallets()):
            curr_wallet = self.wallets()[code]
            total_value += curr_wallet.balance() / exchange_rates[code]
        return total_value
