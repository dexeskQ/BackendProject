from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from projectback.services import UserService, PetService, ArticleService
from projectback.shemass import ( StatusResponse, UserCreate, UserResponse, PetCreate, PetResponse, ArticleCreate, ArticleResponse)


router = APIRouter()


async def get_session(request: Request):
    async with request.app.state.session() as session:
        async with session.begin():
            yield session

def get_user_service(request: Request):
    return request.app.state.user_service


def get_pet_service(request: Request):
    return request.app.state.pet_service


def get_article_service(request: Request):
    return request.app.state.article_service


SessionDep = Depends(get_session)
UserServiceDep = Depends(get_user_service)
PetServiceDep = Depends(get_pet_service)
ArticleServiceDep = Depends(get_article_service)


@router.get("/status", response_model=StatusResponse)
async def get_status():
    return StatusResponse(status="200 OK")

@router.post("/signup", response_model=UserResponse)
async def signup(
    body: UserCreate,
    user_service: UserService = UserServiceDep,
    session: AsyncSession = SessionDep
):
    return await user_service.signup(body, session)

@router.get("/users/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: int,
    user_service: UserService = UserServiceDep,
    session: AsyncSession = SessionDep
):
    return await user_service.get_by_id(user_id, session)


@router.get(
    "/users/{user_id}/articles",
    response_model=list[ArticleResponse]
)
async def get_all_articles(
    user_id: int,
    article_service: ArticleService = ArticleServiceDep,
    session: AsyncSession = SessionDep
):
    return await article_service.get_by_user(user_id, session)


@router.post(
    "/users/{user_id}/articles",
    response_model=ArticleResponse,
    status_code=201
)
async def create_article(
    user_id: int,
    body: ArticleCreate,
    article_service: ArticleService = ArticleServiceDep,
    session: AsyncSession = SessionDep
):
    return await article_service.create(user_id, body, session)


@router.post(
    "/users/{user_id}/pets",
    response_model=PetResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_pet(
    user_id: int,
    body: PetCreate,
    pet_service: PetService = PetServiceDep,
    session: AsyncSession = SessionDep
):
    return await pet_service.create_for_user(user_id, body, session)

@router.get(
    "/users/{user_id}/pets",
    response_model=list[PetResponse]
)
async def get_user_pets(
    user_id: int,
    pet_service: PetService = PetServiceDep,
    session: AsyncSession = SessionDep
):
    return await pet_service.get_by_user(user_id, session)