import hashlib
import os

class User():
    """Класс для представления пользователя с защищёнными атрибутами."""
    def __init__(self, user_id, username, hashed_password, salt, \
                 registration_date):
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
    def username(self, new_username):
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
    def hashed_password(self, new_password):
        """Изменяет пароль с предварительной валидацией."""
        if len(new_password) < 4:
            raise ValueError("Пароль не может быть короче 4 символов.")
        new_hash = self.change_password(new_password)
        self._hashed_password = new_hash

    @property
    def registration_date(self) -> str:
        """Возвращает дату регистрации пользователя."""
        return f"{self._registration_date}"

    @classmethod
    def get_user_info(self):
        """Возвращает публичную информацию о пользователе."""
        print("User ID:", self.user_id)
        print("Username:", self.username)
        print("Signed up at:", self.registration_date)

    @classmethod
    def change_password(self, new_password) -> str:
        """Возвращает новый хешированный пароль."""
        sha256 = hashlib.sha256()
        salt = os.urandom(16)
        sha256.update(new_password.encode('utf-8') + salt)
        new_hash = sha256.hexdigest()
        return new_hash

    @classmethod
    def verify_password(self, password) -> bool:
        """Проверяет пароль на совпадение."""
        sha256 = hashlib.sha256()
        stored_salt = self.salt.encode('utf-8')
        sha256.update(password.encode('utf-8') + stored_salt)
        curr_hash = sha256.hexdigest()
        stored_hash = self.hashed_password
        return curr_hash == stored_hash

class Wallet():
    """Класс для представления кошелька для одной конкретной валюты."""
    def __init__(self, currency_code, balance):
        self.currency_code = currency_code
        self._balance = balance

    @property
    def balance(self) -> float:
        """Возвращает текущий баланс пользователя."""
        return self._balance

    @balance.setter
    def balance(self, new_value):
        """Изменяет баланс с предварительной валидацией."""
        if new_value < 0:
            raise ValueError("Баланс не может быть отрицательным!")
        if type(new_value) is not float:
            raise TypeError("Баланс должен быть числом с запятой!")

        self._balance = new_value

    @classmethod
    def deposit(self, amount):
        """Осуществляет пополнение баланса на указанную сумму."""
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной!")
        self.balance(self.balance + amount)

    @classmethod
    def withdraw(self, amount):
        """Осуществляет снятие средств (если баланс позволяет)."""
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной!")
        if self.balance < amount:
            raise ValueError("Запрошенная сумма превышает текущий баланс!")

        self.balance(self.balance - amount)

    @classmethod
    def get_balance_info(self):
        """Выводит информацию о текущем балансе."""
        print(f"Баланс на счёте: {self.balance} {self.currency_code}")

class Portfolio():
    """Класс для управления всеми кошельками одного пользователя."""
    def __init__(self, user_id, wallets):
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
    def wallets(self, new_curr):
        """Добавляет новый кошелёк в портфолио."""
        self._wallets[new_curr] = Wallet(new_curr, 0.0)

    @classmethod
    def add_currency(self, currency_code):
        """Добавляет новый кошелёк в портфель (если его ещё нет)."""
        for code in list(self.wallets):
            if code == currency_code:
                raise ValueError("Кошелёк для данной валюты уже существует!")
        self.wallets(code)

    @classmethod
    def get_total_value(self, base_currency='USD') -> float:
        """
        Возвращает общую стоимость всех валют пользователя в указанной
        базовой валюте (по курсам, полученным из API, или фиктивным данным).
        """
        exchange_rates = {}
        for code in list(self.wallets):
            exchange_rates[code] = 100.00
        total_value = 0.0

        for code in list(self.wallets):
            curr_wallet = self.wallets[code]
            total_value += curr_wallet.balance / exchange_rates[code]
        return total_value
