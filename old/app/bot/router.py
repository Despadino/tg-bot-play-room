from aiogram import Router

from .handlers.user import router as user_router

tg_bot_router = Router()

tg_bot_router.include_router(user_router)
