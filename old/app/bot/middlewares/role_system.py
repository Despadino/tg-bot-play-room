from functools import wraps
from typing import List, Optional, Union

from aiogram.types import Message
from fastapi import Depends

from app.api.middlewares.current_user import get_current_user
from app.core.enum import UserRoleEnum
from app.db.postgresql.db import async_session
from app.models.user.repositories import UserRepository
from app.models.user.schemas import UserRead
from app.utils.errors.error import CustomErrorCode, error_service


def require_registration(
    *required_roles: UserRoleEnum,
):
    def decorator(handler):
        @wraps(handler)
        async def wrapper(message: Message, *args, **kwargs):
            async with async_session() as session:
                user_id = message.from_user.id
                current_user: UserRead = await UserRepository(session).get_by_filter_first(
                    tg_code=user_id
                )

                # Проверка регистрации
                if not current_user:
                    return await message.answer(
                        "❌ Вы не зарегистрированы обратитесь к админестратору или модератору"
                    )

                # Проверка на удаленного пользователя
                if current_user.is_archive is True:
                    return await message.answer(
                        "❌ Пользователь архивирован обратитесь к админестратору или модератору"
                    )

                # Проверка ролей (если указаны)
                if required_roles:
                    if current_user.role not in required_roles:
                        return await message.answer(
                            f"❌ Недостаточно прав"
                        )

                # Передаем данные в хендлер
                kwargs["current_user"] = current_user
                kwargs["session"] = session
                return await handler(message, *args, **kwargs)

        return wrapper
    return decorator
