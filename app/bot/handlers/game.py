import asyncio
import re
import sqlite3

from aiogram import Bot, Dispatcher, Router
from aiogram.enums import ParseMode
from aiogram.filters import (
    IS_MEMBER,
    IS_NOT_MEMBER,
    ChatMemberUpdatedFilter,
    Command,
    CommandObject,
)
from aiogram.types import (
    ChatMemberUpdated,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
)

router = Router()


# Команда /add
@router.message(Command("add"))
async def add_handler(message: Message, command: CommandObject):
    await message.delete()

    if command.args is None:
        await message.answer("Ошибка: не переданы аргументы")
        return

    date_of_game = command.args

    msg_text = f"<b>Играем в СПОРТИВНУЮ МАФИЮ {date_of_game}</b>\n"

    # msg = await message.answer(
    #     msg_text, reply_markup=keyboard, parse_mode=ParseMode.HTML
    # )

    # await message.bot.pin_chat_message(message.chat.id, msg.message_id)


@router.message(Command("close"))
async def close_handler(message: Message):
    if not message.reply_to_message:
        return
    await message.bot.unpin_chat_message(
        message.chat.id, message.reply_to_message.message_id
    )
    await message.delete()
