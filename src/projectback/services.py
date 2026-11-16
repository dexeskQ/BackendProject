
from fastapi import HTTPException, status

from projectback.models import User, UserRole, Pet
from projectback.repositories import UserRepository, PetRepository
from projectback.shemass import UserCreate, PetCreate


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.__user_repository = user_repository

    async def signup(self, user: UserCreate) -> User:

        existing_login = await self.__user_repository.get_by_login(user.login)

        if existing_login is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Login already exists"
            )

        existing_email = await self.__user_repository.get_by_email(user.email)

        if existing_email is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already exists"
            )

        all_users = await self.__user_repository.get_all()

        if len(all_users) == 0:
            role = UserRole.ADMIN
        else:
            role = UserRole.USER

        model = User(
            id=0,
            login=user.login,
            name=user.name,
            role=role,
            email=user.email,
            password=user.password
        )

        await self.__user_repository.save(model)

        return model

    async def get_by_id(self, id: int) -> User | None:
        return await self.__user_repository.get_by_id(id)

    async def get_all(self) -> list[User]:
        return await self.__user_repository.get_all()


class PetService:
    def __init__(self, pet_repository: PetRepository):
        self.__pet_repository = pet_repository

    async def create(self, pet: PetCreate) -> Pet:
        model = Pet(
            id=0,
            name=pet.name,
            animal_type=pet.animal_type
        )

        await self.__pet_repository.save(model)

        return model

    async def get_by_id(self, id: int) -> Pet | None:
        return await self.__pet_repository.get_by_id(id)

    async def get_all(self) -> list[Pet]:
        return await self.__pet_repository.get_all()
