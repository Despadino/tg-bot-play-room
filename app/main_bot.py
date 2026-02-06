import asyncio

from aiogram import Bot, Dispatcher

from app.bot.router import tg_bot_router
from app.core.logger import logger
from app.core.settings import settings

bot = Bot(token=settings.TG_BOT_TOKEN)
dp = Dispatcher()

dp.include_router(tg_bot_router)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
