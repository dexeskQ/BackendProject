from pydantic import BaseModel, ConfigDict

from projectback.models import UserRole


class StatusResponse(BaseModel):
    status: str


class UserCreate(BaseModel):
    login: str
    name: str
    email: str
    password: str


class UserResponse(BaseModel):
    id: int
    login: str
    name: str
    email: str
    role: UserRole

    model_config = ConfigDict(from_attributes=True)


class PetCreate(BaseModel):
    name: str
    species: str
    age: int


class PetResponse(BaseModel):
    id: int
    name: str
    species: str
    age: int

    model_config = ConfigDict(from_attributes=True)


class ArticleCreate(BaseModel):
    title: str
    content: str


class ArticleResponse(BaseModel):
    id: int
    title: str
    content: str

    model_config = ConfigDict(from_attributes=True)