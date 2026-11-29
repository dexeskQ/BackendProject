from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from projectback.models import User, UserRole, Pet
from projectback.repositories import UserRepository, PetRepository
from projectback.shemass import UserCreate, PetCreate


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.__user_repository = user_repository

    async def signup(self, user: UserCreate, session: AsyncSession) -> User:
        all_users = await self.__user_repository.get_all(session)

        if len(all_users) == 0:
            role = UserRole.ADMIN
        else:
            role = UserRole.USER

        model = User(
            login=user.login,
            name=user.name,
            role=role,
            email=user.email,
            password=user.password,
        )

        await self.__user_repository.save(model, session)

        return model

    async def get_by_id(self, id: int, session: AsyncSession) -> User:
        model = await self.__user_repository.get_by_id(id, session)

        if model is None:
            raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                detail="User was not found",
            )

        return model

    async def get_all(self, session: AsyncSession) -> list[User]:
        return await self.__user_repository.get_all(session)


class PetService:
    def __init__(self, pet_repository: PetRepository):
        self.__pet_repository = pet_repository

    async def create(self, pet: PetCreate, session: AsyncSession) -> Pet:
        model = Pet(
            name=pet.name,
            species=pet.species,
            age=pet.age,
        )

        await self.__pet_repository.save(model, session)

        return model

    async def get_by_id(self, id: int, session: AsyncSession) -> Pet:
        pet = await self.__pet_repository.get_by_id(id, session)

        if pet is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Pet was not found",
            )

        return pet

    async def get_all(
        self,
        session: AsyncSession,
        species: str | None = None,
    ) -> list[Pet]:
        return await self.__pet_repository.get_all(session, species)
