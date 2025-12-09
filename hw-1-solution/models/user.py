import uuid


class User:
    def __init__(self, name : str):
        self.id = uuid.uuid4()
        self.name = name
        self.comments_count = 0
        self.rate = 0
        self.is_banned = False

    def edit_name(self, new_name: str) -> None:
        if not isinstance(new_name, str): raise TypeError("new_name должно быть str")
        if not new_name.strip(): raise ValueError("new_name не должно быть пустым")
        self.name = new_name

    def increment_rate(self) -> None:
        self.rate += 1

    def ban_user(self) -> None:
        self.is_banned = True

    def unban_user(self) -> None:
        if self.is_banned: self.is_banned = False
    
    def __repr__(self) -> str:
        return f"Пользователь: ID = {self.id}, Имя = {self.name}, Рейтинг = {self.rate}"

        
