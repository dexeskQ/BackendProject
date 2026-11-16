
from projectback.models import User, Pet


class UserRepository:
    def __init__(self) -> None:
        self.__last_id = 0
        self.__table: dict[int, User] = {}
        self.__login_index: dict[str, int] = {}
        self.__email_index: dict[str, int] = {}

    async def save(self, user: User):
        self.__last_id += 1
        user.id = self.__last_id

        self.__table[user.id] = user
        self.__login_index[user.login.casefold()] = user.id
        self.__email_index[user.email.casefold()] = user.id

    async def get_by_id(self, id: int) -> User | None:
        return self.__table.get(id)

    async def get_all(self) -> list[User]:
        return list(self.__table.values())

    async def get_by_login(self, login: str) -> User | None:
        user_id = self.__login_index.get(login.casefold())
        return self.__table.get(user_id)

    async def get_by_email(self, email: str) -> User | None:
        user_id = self.__email_index.get(email.casefold())
        return self.__table.get(user_id)


class PetRepository:
    def __init__(self) -> None:
        self.__last_id = 0
        self.__table: dict[int, Pet] = {}

    async def save(self, pet: Pet):
        self.__last_id += 1
        pet.id = self.__last_id
        self.__table[pet.id] = pet

    async def get_by_id(self, id: int) -> Pet | None:
        return self.__table.get(id)

    async def get_all(self) -> list[Pet]:
        return list(self.__table.values())
