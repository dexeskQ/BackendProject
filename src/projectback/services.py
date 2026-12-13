from fastapi import HTTPException

from sqlalchemy.ext.asyncio import AsyncSession

from projectback.models import User, Pet, Article, UserRole
from projectback.repositories import ( UserRepository, PetRepository, ArticleRepository)
from projectback.shemass import UserCreate, PetCreate, ArticleCreate


class UserService:

    def __init__(self, user_repository: UserRepository):
        self.__user_repository = user_repository

    async def signup(self, body: UserCreate, session: AsyncSession):
        users = await self.__user_repository.get_all(session)

        if len(users) == 0:
            role = UserRole.ADMIN
        else:
            role = UserRole.USER

        user = User(
            login=body.login,
            name=body.name,
            email=body.email,
            password=body.password,
            role=role
        )

        return await self.__user_repository.save(user, session)

    async def get_by_id(self, user_id: int, session: AsyncSession):
        user = await self.__user_repository.get_by_id(user_id, session)

        if user is None:
            raise HTTPException(
                status_code=404,
                detail="Пользователь не найден"
            )

        return user

    async def get_all(self, session: AsyncSession):
        return await self.__user_repository.get_all(session)


class PetService:

    def __init__(
        self,
        pet_repository: PetRepository,
        user_repository: UserRepository
    ):
        self.__pet_repository = pet_repository
        self.__user_repository = user_repository

    async def create_for_user(
        self,
        user_id: int,
        body: PetCreate,
        session: AsyncSession
    ):
       
        user_exists = await self.__user_repository.exists_by_id(
            user_id,
            session
        )

        if not user_exists:
            raise HTTPException(
                status_code=404,
                detail="Пользователь не найден"
            )

        
        pet = Pet(
            name=body.name,
            species=body.species,
            age=body.age,
            user_id=user_id
        )

        return await self.__pet_repository.save(pet, session)

    async def get_by_id(self, pet_id: int, session: AsyncSession):
        pet = await self.__pet_repository.get_by_id(pet_id, session)

        if pet is None:
            raise HTTPException(
                status_code=404,
                detail="Животное не найдено"
            )

        return pet

    async def get_all(self, session: AsyncSession, species: str = None):
        return await self.__pet_repository.get_all(session, species)

    async def get_by_user(self, user_id: int, session: AsyncSession):
        
        user_exists = await self.__user_repository.exists_by_id(
            user_id,
            session
        )

        if not user_exists:
            raise HTTPException(
                status_code=404,
                detail="Пользователь не найден"
            )

        return await self.__pet_repository.get_by_user(user_id, session)


class ArticleService:

    def __init__(
        self,
        user_repository: UserRepository,
        article_repository: ArticleRepository
    ):
        self.__user_repository = user_repository
        self.__article_repository = article_repository

    async def create(
        self,
        user_id: int,
        body: ArticleCreate,
        session: AsyncSession
    ):
        
        user_exists = await self.__user_repository.exists_by_id(
            user_id,
            session
        )

        if not user_exists:
            raise HTTPException(
                status_code=404,
                detail="Пользователь не найден"
            )

        article = Article(
            title=body.title,
            content=body.content,
            author_id=user_id
        )

        return await self.__article_repository.save(article, session)

    async def get_by_user(self, user_id: int, session: AsyncSession):
        user_exists = await self.__user_repository.exists_by_id(
            user_id,
            session
        )

        if not user_exists:
            raise HTTPException(
                status_code=404,
                detail="Пользователь не найден"
            )

        return await self.__article_repository.get_by_user(
            user_id,
            session
        )