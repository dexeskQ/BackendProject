from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from projectback.models import User, Pet


class UserRepository:
    def __init__(self):
        pass

    async def save(self, user: User, session: AsyncSession):
        session.add(user)
        await session.commit()

    async def get_by_id(self, id: int, session: AsyncSession) -> User | None:
        return await session.get(User, id)

    async def get_all(self, session: AsyncSession) -> list[User]:
        q = select(User).order_by(User.id)
        s = await session.execute(q)
        return list(s.scalars().all())


class PetRepository:
    async def save(self, pet: Pet, session: AsyncSession):
        session.add(pet)
        await session.flush()

    async def get_by_id(self, id: int, session: AsyncSession) -> Pet | None:
        return await session.get(Pet, id)

    async def get_all(
        self,
        session: AsyncSession,
        species: str | None = None,
    ) -> list[Pet]:
        q = select(Pet).order_by(Pet.id)

        if species is not None:
            q = q.where(Pet.species == species)

        result = await session.execute(q)

        return list(result.scalars().all())
