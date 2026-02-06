from typing import List, Optional
from uuid import UUID

from app.core.enum import UserRoleEnum
from app.db.postgresql.db import AsyncSession
from app.models.user.repositories import UserRepository
from app.models.user.schemas import UserCreate, UserRead, UserSchema, UserUpdate
from app.utils.errors.error import CustomErrorCode, error_service


class UserService:
    def __init__(
        self,
        session: AsyncSession,
    ):
        self._session = session

    async def create(
        self,
        # current_user: UserRead,
        user: UserCreate,
    ) -> UserRead:
        # if user.role is UserRoleEnum.ADMIN:
        #     raise error_service.error(
        #         CustomErrorCode.HTTP_403_FORBIDDEN,
        #         details=["Нельзя создать администратора"],
        #     )

        return await UserRepository(self._session).create(**user.model_dump())

    async def get_by_filter_first(self, **kwargs) -> UserRead:
        result: UserRead = await UserRepository(self._session).get_by_filter_first(
            **kwargs
        )
        return result

    async def get_all(self) -> List[UserRead]:
        return await UserRepository(self._session).get_all()

    async def get_by_id(self, id) -> UserRead:
        return await UserRepository(self._session).get_by_id(id=id)

    async def update(self, data: UserUpdate, user_id):
        return await UserRepository(self._session).update_one(
            id=user_id, **data.dict(exclude_unset=True)
        )

    async def is_archive(self, user_id):
        user: UserRead = await UserRepository(self._session).get_by_id(id=user_id)
        if user.role is UserRoleEnum.ADMIN:
            raise error_service.error(
                CustomErrorCode.HTTP_403_FORBIDDEN,
                details=["Нельзя архивировать администратора"],
            )
        return await UserRepository(self._session).update_one(
            id=user_id, is_archive=not user.is_archive
        )

    async def delete(self, user_id):
        user: UserRead = await UserRepository(self._session).get_by_id(id=user_id)
        if user.role is UserRoleEnum.ADMIN:
            raise error_service.error(
                CustomErrorCode.HTTP_403_FORBIDDEN,
                details=["Нельзя Удалить администратора"],
            )
        await UserRepository(self._session).delete_by_id(id=user_id)
