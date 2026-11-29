from typing import Annotated

from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from projectback.shemass import (
    StatusResponse,
    UserCreate,
    UserResponse,
    PetCreate,
    PetResponse,
)
from projectback.services import UserService, PetService

router = APIRouter()


def get_user_service(request: Request) -> UserService:
    return request.app.state.user_service


def get_pet_service(request: Request) -> PetService:
    return request.app.state.pet_service


type UserServiceDep = Annotated[
    UserService, Depends(get_user_service)
]

type PetServiceDep = Annotated[
    PetService, Depends(get_pet_service)
]


async def get_session(request: Request):
    session: async_sessionmaker[AsyncSession] = request.app.state.session

    async with session.begin() as sess:
        yield sess


type SessionDep = Annotated[AsyncSession, Depends(get_session)]


@router.get("/status")
def get_status() -> StatusResponse:
    return StatusResponse(status="ok")


@router.post(
    "/signup",
    status_code=status.HTTP_201_CREATED,
)
async def signup(
    user: UserCreate,
    user_service: UserServiceDep,
    session: SessionDep,
):
    await user_service.signup(user, session)


@router.get("/users/{id}")
async def get_user_by_id(
    id: int,
    user_service: UserServiceDep,
    session: SessionDep,
) -> UserResponse:
    user = await user_service.get_by_id(id, session)

    return UserResponse(
        name=user.name,
        email=user.email,
    )


@router.post(
    "/pets",
    response_model=PetResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_pet(
    pet: PetCreate,
    pet_service: PetServiceDep,
    session: SessionDep,
) -> PetResponse:
    return await pet_service.create(pet, session)


@router.get(
    "/pets",
    response_model=list[PetResponse],
)
async def get_pets(
    pet_service: PetServiceDep,
    session: SessionDep,
    species: str | None = None,
) -> list[PetResponse]:
    return await pet_service.get_all(session, species)
