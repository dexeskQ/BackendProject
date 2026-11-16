
from typing import Annotated

from fastapi import APIRouter, Depends, Request
from fastapi import HTTPException, status

from projectback.services import UserService, PetService
from projectback.shemass import (
    StatusResponse,
    UserCreate,
    UserResponse,
    PetCreate,
    PetResponse
)


router = APIRouter()


def get_user_service(request: Request) -> UserService:
    return request.app.state.user_service


def get_pet_service(request: Request) -> PetService:
    return request.app.state.pet_service


UserServiceDep = Annotated[UserService, Depends(get_user_service)]
PetServiceDep = Annotated[PetService, Depends(get_pet_service)]


@router.get("/status")
def get_status() -> StatusResponse:
    return StatusResponse(status="ok")

@router.post(
    "/signup",
    status_code=status.HTTP_201_CREATED,
    response_model=UserResponse
)
async def signup(user: UserCreate, user_service: UserServiceDep):
    return await user_service.signup(user)

@router.get("/user/{id}", response_model=UserResponse)
async def get_user_by_id(id: int, user_service: UserServiceDep):

    user = await user_service.get_by_id(id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user


@router.get("/users", response_model=list[UserResponse])
async def get_all_users(user_service: UserServiceDep):
    return await user_service.get_all()


@router.post(
    "/pets",
    status_code=status.HTTP_201_CREATED,
    response_model=PetResponse
)
async def create_pet(pet: PetCreate, pet_service: PetServiceDep):
    return await pet_service.create(pet)


@router.get("/pets/{id}", response_model=PetResponse)
async def get_pet_by_id(id: int, pet_service: PetServiceDep):

    pet = await pet_service.get_by_id(id)

    if pet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pet not found"
        )

    return pet


@router.get("/pets", response_model=list[PetResponse])
async def get_all_pets(pet_service: PetServiceDep):
    return await pet_service.get_all()
