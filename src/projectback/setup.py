from contextlib import asynccontextmanager

from fastapi import FastAPI

from projectback.repositories import UserRepository, PetRepository
from projectback.router import router
from projectback.services import UserService, PetService


@asynccontextmanager
async def lifespan(app: FastAPI):
    from projectback.db import engine, init_db, session

    await init_db()

    app.state.session = session

    yield

    await engine.dispose()


app = FastAPI(lifespan=lifespan)

user_repository = UserRepository()
pet_repository = PetRepository()

app.state.user_service = UserService(user_repository)
app.state.pet_service = PetService(pet_repository)

app.include_router(router)
