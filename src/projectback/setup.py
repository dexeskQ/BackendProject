from contextlib import asynccontextmanager

from fastapi import FastAPI

from projectback.db import init_db, session, engine
from projectback.repositories import ( UserRepository, PetRepository, ArticleRepository)
from projectback.services import ( UserService, PetService, ArticleService)
from projectback.router import router


@asynccontextmanager
async def lifespan(app: FastAPI):

    await init_db()

    user_repository = UserRepository()
    pet_repository = PetRepository()
    article_repository = ArticleRepository()

    app.state.user_service = UserService(user_repository)

    app.state.pet_service = PetService(
        pet_repository,
        user_repository
    )

    app.state.article_service = ArticleService(
        user_repository,
        article_repository
    )

    app.state.session = session

    yield

    await engine.dispose()


app = FastAPI(lifespan=lifespan)

app.include_router(router)