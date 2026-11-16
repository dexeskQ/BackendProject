
from typing import Annotated
from pydantic import BaseModel, EmailStr, StringConstraints, ConfigDict


class StatusResponse(BaseModel):
    status: str


class UserCreate(BaseModel):
    login: Annotated[str, StringConstraints(min_length=1)]
    name: Annotated[str, StringConstraints(min_length=1)]
    email: EmailStr
    password: Annotated[str, StringConstraints(min_length=6, max_length=32)]


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    login: str
    name: str
    role: str
    email: EmailStr


class PetCreate(BaseModel):
    name: Annotated[str, StringConstraints(min_length=1)]
    animal_type: Annotated[str, StringConstraints(min_length=1)]


class PetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    animal_type: str
