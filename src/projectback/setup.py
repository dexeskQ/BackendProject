
from fastapi import FastAPI

from projectback.repositories import UserRepository, PetRepository
from projectback.router import router
from projectback.services import UserService, PetService


app = FastAPI()

user_repository = UserRepository()
pet_repository = PetRepository()

app.state.user_service = UserService(user_repository)
app.state.pet_service = PetService(pet_repository)

app.include_router(router)
