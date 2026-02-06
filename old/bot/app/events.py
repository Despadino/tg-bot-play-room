from aiogram.types import ChatMemberUpdated
from aiogram.enums import ParseMode  # Добавьте этот импорт
from app.views import join_message
from aiogram.types import ChatMemberUpdated, InlineKeyboardMarkup, InlineKeyboardButton 

async def on_user_join(event: ChatMemberUpdated):
    user = event.new_chat_member.user
    username = f"@{user.username}" if user.username else ""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📍 Посмотреть в 2GIS", url="https://2gis.ru/novosibirsk/geo/70000001103997054")]
    ])

    await event.answer(join_message(user.first_name, username), reply_markup=keyboard,
        parse_mode=ParseMode.HTML)