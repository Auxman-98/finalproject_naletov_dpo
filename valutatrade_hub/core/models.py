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
    def user_id(self):
        """Возвращает уникальный ID пользователя."""
        return self._user_id

    @property
    def username(self):
        """Возвращает логин пользователя."""
        return self._username

    @username.setter
    def username(self, new_username):
        """Изменяет логин с предварительной валидацией."""
        if len(new_username) == 0:
            raise ValueError("Имя не может быть пустым.")
        self._username = new_username

    @property
    def hashed_password(self):
        """Возвращает хешированный пароль пользователя."""
        return self._hashed_password

    @property
    def salt(self):
        """Возвращает соль к паролю пользователя."""
        return self._salt

    @hashed_password.setter
    def hashed_password(self, new_hash):
        """Изменяет пароль с предварительной валидацией."""
        if len(new_hash) < 4:
            raise ValueError("Пароль не может быть короче 4 символов.")
        self._hashed_password = new_hash

    @property
    def registration_date(self):
        """Возвращает дату регистрации пользователя."""
        return f"{self._registration_date}"

    def get_user_info(self):
        """Возвращает публичную информацию о пользователе."""
        print("User ID:", self.user_id)
        print("Username:", self.username)
        print("Signed up at:", self.registration_date)

    def change_password(self, new_password):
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
    def balance(self):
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

    def deposit(self, amount):
        """Осуществляет пополнение баланса на указанную сумму."""
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной!")
        self.balance(balance() + amount)

    def withdraw(self, amount):
        """Осуществляет снятие средств (если баланс позволяет)."""
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной!")
        if self.balance() < amount:
            raise ValueError("Запрошенная сумма превышает текущий баланс!")

        self.balance(balance() - amount)

    def get_balance_info():
        """Выводит информацию о текущем балансе."""
        print(f"Баланс на счёте: {self.balance()} {self.currency_code}")
