from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message
import random

from app.bot.middlewares.role_system import UserRead, UserRoleEnum, require_registration
from app.db.postgresql.db import AsyncSession
from app.db.redis_client import redis_client
from app.core.enum.redis_db import RedisDB

router = Router()


@router.message(Command("start"))
async def cmd_start(message: Message):
    user_id = message.from_user.id


    
    await message.answer(
        "<b>👋 Добро пожаловать!</b>\n\n"
        f"<b>🔑 Ваш уникальный ключ:</b> <code>{user_id}</code>\n\n"
        "<b>📋 Чтобы получить доступ к функциям бота:</b>\n"
        "• Отправьте ваш ключ модератору или администратору\n"
        "• Дождитесь подтверждения регистрации\n\n"
        "<b>🔍 Доступные команды:</b>\n"
        "✅ /auth - Проверить статус регистрации\n"
        "❓ /help - Получить помощь по командам\n",
        parse_mode="HTML",
    )


# @router.message(Command("auth"))
# @require_registration()
# async def cmd_registe(message: Message, current_user: UserRead, session: AsyncSession):
#     await message.answer("Вы зарегестрированны")


# @router.message(Command("help"))
# async def cmd_registe(message: Message):
#     await message.answer(
#         "<b>🔍 Доступные команды:</b>\n"
#         "✅ /auth - Проверить статус регистрации\n"
#         "❓ /help - Получить помощь по командам\n",
#         parse_mode="HTML",
#     )
