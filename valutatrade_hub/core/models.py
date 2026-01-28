import hashlib

class User(user_id: int, username: str, hashed_password: str, salt: str, registration_date: datetime):
    """
    Класс пользователя валютной платформы. Хранит основную информацию о пользователе,
    а также позволяет изменить его пароль по хеш-функции.

    Attributes:
    -----------
        user_id (int): уникальный ID пользователя.
        username (str): логин пользователя.
        hashed_password (str): хешированный пароль пользователя.
        salt (str): соль к паролю пользователя.
        registration_date (datetime): дата и время регистрации на платформе.
    """
    def __init__(self):
        self._user_id = user_id
        self._username = username
        self._hashed_password = hashed_password
        self._salt = salt
        self._registration_date = registration_date

    @property
    def user_id(self):
        return self._user_id

    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, new_username):
        if len(new_username) == 0:
            raise ValueError("Имя не может быть пустым.")
        self._username = new_username

    @property
    def hashed_password(self):
        return self._hashed_password

    @property
    def salt(self):
        return self._salt

    @hashed_password.setter
    def hashed_password(self, new_password):
        if len(new_password) < 4:
            raise ValueError("Пароль не может быть короче 4 символов.")
        sha256 = hashlib.sha256()
        sha256.update(new_password + self.salt)
        self._hashed_password = sha256.hexdigest()

    @property
    def registration_date(self):
        return f"{self._registration_date}"

    def get_user_info(self):
        print("User ID:", self.user_id)
        print("Username:", self.username)
        print("Signed up at:", self.registration_date)

    def change_password(self, new_password: str):
        self.hashed_password(new_password)
