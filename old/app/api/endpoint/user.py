from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, Path

from app.api.middlewares.current_user import CurrentUserDep
from app.api.middlewares.role_system import roles_required
from app.core.enum import UserRoleEnum
from app.db.postgresql.db import AsyncSessionDep
from app.models.user.schemas import UserRead, UserUpdate
from app.services.user import UserService

router = APIRouter(
    prefix="/user",
    tags=["Пользователи"],
)


@router.get(
    "",
    response_model=List[UserRead],
    summary="Получить список пользователей",
    dependencies=[Depends(roles_required(UserRoleEnum.ADMIN, UserRoleEnum.MANAGER))],
)
async def endpoint(session: AsyncSessionDep):
    return await UserService(session).get_all()


@router.get(
    "/me",
    response_model=UserRead,
    dependencies=[Depends(roles_required())],
    summary="Получить информацию текущего пользователя",
)
async def endpoint(current_user: CurrentUserDep):
    return current_user


@router.get(
    "/{userId}",
    response_model=UserRead,
    summary="Получить информацию пользователя по id",
    dependencies=[Depends(roles_required(UserRoleEnum.ADMIN, UserRoleEnum.MANAGER))],
)
async def endpoint(
    session: AsyncSessionDep,
    user_id: UUID = Path(..., alias="userId"),
):
    return await UserService(session).get_by_id(id=user_id)


@router.put(
    "/{userId}",
    summary="Обновить данные пользователя",
    dependencies=[Depends(roles_required(UserRoleEnum.ADMIN, UserRoleEnum.MANAGER))],
    response_model=UserRead,
)
async def endpoint(
    session: AsyncSessionDep,
    data: UserUpdate,
    user_id: UUID = Path(..., alias="userId"),
):
    return await UserService(session).update(user_id=user_id, data=data)


@router.patch(
    "/{userId}",
    summary="Архвирование или разорхивирования пользователя",
    dependencies=[Depends(roles_required(UserRoleEnum.ADMIN, UserRoleEnum.MANAGER))],
    response_model=UserRead,
)
async def endpoint(
    session: AsyncSessionDep,
    user_id: UUID = Path(..., alias="userId"),
):
    return await UserService(session).is_archive(user_id=user_id)


@router.delete(
    "/{userId}",
    summary="Удаление пользователя",
    dependencies=[Depends(roles_required(UserRoleEnum.ADMIN, UserRoleEnum.MANAGER))],
)
async def endpoint(
    session: AsyncSessionDep,
    user_id: UUID = Path(..., alias="userId"),
):
    return await UserService(session).delete(user_id=user_id)
