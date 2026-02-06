from aiogram import F, Router
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import (
    ChatMemberUpdated,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
)
from app.bot.keyboard.generate_keyboard import generate_keyboard
from app.models.schemas.keyboard import Keyboard


async def user_join(event: ChatMemberUpdated):
    user = event.new_chat_member.user
    username = f"@{user.username}" if user.username else ""
    message_text = f"""Приветствуем, {user.first_name} {username}. Супер, что ты с нами!<b>Теперь рассказываем, как у нас всё устроено:</b>"""
    keyboard = await generate_keyboard([Keyboard(text="txt", url="192.168.1.1")])
    await event.answer(message_text, reply_markup=keyboard, parse_mode=ParseMode.HTML)



# # 1. Данные о чате
# chat = event.chat
# chat_id = event.chat.id  # ID чата
# chat_type = event.chat.type  # "private", "group", "supergroup", "channel"
# chat_title = event.chat.title  # Название чата (если есть)
# chat_username = event.chat.username  # Username чата (если есть)

# # 2. Пользователь, который выполнил действие (кто добавил/удалил)
# actor = event.from_user
# actor_id = event.from_user.id
# actor_username = event.from_user.username
# actor_first_name = event.from_user.first_name
# actor_is_bot = event.from_user.is_bot

# # 3. Старое состояние участника
# old_chat_member = event.old_chat_member
# old_status = event.old_chat_member.status  # "member", "left", "kicked", "administrator", "creator"
# old_is_member = event.old_chat_member.is_member  # True/False
# old_until_date = event.old_chat_member.until_date  # Дата ограничения (если есть)
# old_user = event.old_chat_member.user  # Объект User для старого состояния

# # 4. Новое состояние участника (то, что изменилось)
# new_chat_member = event.new_chat_member
# new_status = event.new_chat_member.status  # Новый статус
# new_is_member = event.new_chat_member.is_member  # True/False
# new_until_date = event.new_chat_member.until_date  # Новая дата ограничения
# new_user = event.new_chat_member.user  # Объект User для нового состояния

# # 5. Пользователь, которого это касается (изменяемый пользователь)
# target_user = event.new_chat_member.user  # или event.old_chat_member.user
# user_id = event.new_chat_member.user.id
# user_username = event.new_chat_member.user.username
# user_first_name = event.new_chat_member.user.first_name
# user_last_name = event.new_chat_member.user.last_name
# user_full_name = event.new_chat_member.user.full_name
# user_is_bot = event.new_chat_member.user.is_bot
# user_language_code = event.new_chat_member.user.language_code
# user_is_premium = event.new_chat_member.user.is_premium  # Telegram Premium

# # 6. Даты и время
# date = event.date  # datetime объект, когда произошло событие

# # Для статусов administrator и creator
# if event.new_chat_member.status in ["administrator", "creator"]:
#     admin_data = event.new_chat_member
    
#     can_be_edited = admin_data.can_be_edited  # Можно ли редактировать права
#     can_manage_chat = admin_data.can_manage_chat  # Управление чатом
#     can_delete_messages = admin_data.can_delete_messages  # Удаление сообщений
#     can_manage_video_chats = admin_data.can_manage_video_chats  # Управление видеочатами
#     can_restrict_members = admin_data.can_restrict_members  # Ограничение участников
#     can_promote_members = admin_data.can_promote_members  # Назначение администраторов
#     can_change_info = admin_data.can_change_info  # Изменение информации чата
#     can_invite_users = admin_data.can_invite_users  # Приглашение пользователей
#     can_post_messages = admin_data.can_post_messages  # Отправка сообщений (каналы)
#     can_edit_messages = admin_data.can_edit_messages  # Редактирование сообщений
#     can_pin_messages = admin_data.can_pin_messages  # Закрепление сообщений
#     can_manage_topics = admin_data.can_manage_topics  # Управление темами (форумы)
    
#     # Только для creator
#     is_anonymous = admin_data.is_anonymous  # Анонимность
#     custom_title = admin_data.custom_title  # Кастомный титул