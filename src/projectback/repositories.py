from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from projectback.models import User, Pet, Article


class UserRepository:

    async def save(self, user: User, session: AsyncSession):
        session.add(user)
        await session.flush()
        return user

    async def get_by_id(self, user_id: int, session: AsyncSession):
        query = select(User).where(User.id == user_id)
        result = await session.execute(query)
        return result.scalar_one_or_none()

    async def get_all(self, session: AsyncSession):
        query = select(User)
        result = await session.execute(query)
        return list(result.scalars().all())

    async def exists_by_id(self, user_id: int, session: AsyncSession):
        query = select(User.id).where(User.id == user_id)
        result = await session.execute(query)
        return result.scalar_one_or_none() is not None


class PetRepository:

    async def save(self, pet: Pet, session: AsyncSession):
        session.add(pet)
        await session.flush()
        return pet

    async def get_by_id(self, pet_id: int, session: AsyncSession):
        query = select(Pet).where(Pet.id == pet_id)
        result = await session.execute(query)
        return result.scalar_one_or_none()

    async def get_all(self, session: AsyncSession, species: str | None = None):
        query = select(Pet)

        if species is not None:
            query = query.where(Pet.species == species)

        result = await session.execute(query)
        return list(result.scalars().all())

    async def get_by_user(self, user_id: int, session: AsyncSession):
        query = select(Pet).where(Pet.user_id == user_id)
        result = await session.execute(query)
        return list(result.scalars().all())


class ArticleRepository:

    async def save(self, article: Article, session: AsyncSession):
        session.add(article)
        await session.flush()
        return article

    async def get_all_by_author(self, author_id: int, session: AsyncSession):
        query = select(Article).where(Article.author_id == author_id)
        result = await session.execute(query)
        return list(result.scalars().all())

    async def get_by_user(self, user_id: int, session: AsyncSession):
        query = select(Article).where(Article.author_id == user_id)
        result = await session.execute(query)
        return list(result.scalars().all())