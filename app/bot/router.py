from aiogram import Router
from aiogram.filters import (
    IS_MEMBER,
    IS_NOT_MEMBER,
    ChatMemberUpdatedFilter
)

from .handlers.user import user_join

tg_bot_router = Router()

# tg_bot_router.include_router(user_router)

tg_bot_router.chat_member.register(
    user_join, ChatMemberUpdatedFilter(IS_NOT_MEMBER >> IS_MEMBER)
)
