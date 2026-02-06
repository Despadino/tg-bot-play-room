from typing import List

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.models.schemas.keyboard import Keyboard


async def generate_keyboard(buttons: List[Keyboard]) -> InlineKeyboardMarkup:
    # Правильный способ создания кнопок
    inline_buttons = []

    for button in buttons:
        # Создаем объект InlineKeyboardButton
        inline_button = InlineKeyboardButton(text=button.text, url=button.url)
        inline_buttons.append([inline_button])  # Каждая кнопка в отдельном ряду

    return InlineKeyboardMarkup(inline_keyboard=inline_buttons)
