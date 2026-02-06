from aiogram import Router, Bot
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandObject, Command
from aiogram.enums import ParseMode
import sqlite3
import re

bot = Bot(token='8394311266:AAED9EVZNsSan3J8zHiigQkdvY9ViyCvhfs')
con = sqlite3.connect("games.db")
router = Router()
keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="💳 Оплатить онлайн", url="https://www.tbank.ru/cf/4ojOY8jAajE"),
    ]
])

def print_normal_date(date, tuple_list: list):
    times = list(set([user[1] for user in tuple_list]))
    times.sort()
    finaly_print = (f'<b>Играем в СПОРТИВНУЮ МАФИЮ {date}</b>\n'
        f'<b>Красный пр-т 99, кафе Критика.</b>\n'
        f'<b>Стоимость игрового вечера: 100руб.</b>\n\n'
        f'<b>Оплата:</b>\n'
        f'• <b>Онлайн</b> по кнопке ниже 💳\n'
        f'• <b>Наличные</b> 💵 при встрече @aleks_getcourse или @MebelProfe\n'
        f'• <b>Сбер/Тиньков</b> по номеру: <code>89059590071</code>\n\n'
        f'<b>В комментарии к переводу указывайте свой ник!</b>\n')
    
    for time in times:
        users_info = [(user[0], user[2]) for user in tuple_list if user[1] == time]
        finaly_print += (f"\n<b>{time}</b>\n"
                         f"Количество игроков: {len(users_info)}:\n")
        for user_info in users_info:
            finaly_print += f"{user_info[0].capitalize()} ({'@' + user_info[1] if user_info[1] != 'None' else 'unknown'})\n"
        finaly_print += "\n"
    
    # Добавляем инструкцию в виде цитаты
    finaly_print += (
        f'<b>Инструкция по записи:</b>\n'
        f'<blockquote expandable>'
        f'• Для записи ответьте на это сообщение: +(пробел)ник.\n'
        f'• По умолчанию запись на 19:00\n'
        f'• Чтобы перезаписаться на другое время ответьте на это сообщение: +(пробел)ник время.\n'
        f'• Время в формате ЧЧ:ММ или ЧЧ.ММ\n'
        f'• Для удаление записи ответьте на это сообщение знаком минус: -'
        f'</blockquote>'
    )
    
    return finaly_print

async def edit_message_text(chat_id, message_id, new_text):
    await bot.edit_message_text(
        chat_id=chat_id, 
        message_id=message_id, 
        text=new_text,        
        reply_markup=keyboard,
        parse_mode=ParseMode.HTML
    )

@router.message(Command('add'))
async def add_handler(message: Message, command: CommandObject):
    await bot.delete_message(int(message.chat.id), int(message.message_id))
    if command.args is None:
        await message.answer("Ошибка: не переданы аргументы")
        return
    
    date_of_game = command.args
    cur = con.cursor()
    data = cur.execute(f"SELECT date FROM games WHERE chat_id = \"{message.chat.id}\" and date=\"{date_of_game}\"")
    if len(data.fetchall()) != 0:
        await message.answer(f'Запись уже ведется')
        return
    
    # Создаем сообщение с инструкцией в виде цитаты
    msg_text = (
        f'<b>Играем в СПОРТИВНУЮ МАФИЮ {date_of_game}</b>\n'
        f'<b>Красный пр-т 99, кафе Критика.</b>\n'
        f'<b>Стоимость игрового вечера: 100руб.</b>\n\n'
        f'<b>Оплата:</b>\n'
        f'• <b>Онлайн</b> по кнопке ниже 💳\n'
        f'• <b>Наличные</b> 💵 при встрече @aleks_getcourse или @MebelProfe\n'
        f'• <b>Сбер/Тиньков</b> по номеру: <code>89059590071</code>\n\n'
        f'<b>В комментарии к переводу указывайте свой ник!</b>\n\n'
        f'<b>Инструкция по записи:</b>\n'
        f'<blockquote expandable>'
        f'• Для записи ответьте на это сообщение: +(пробел)ник.\n'
        f'• По умолчанию запись на 19:00\n'
        f'• Чтобы перезаписаться на другое время ответьте на это сообщение: +(пробел)ник время.\n'
        f'• Время в формате ЧЧ:ММ или ЧЧ.ММ\n'
        f'•  Для удаление записи ответьте на это сообщение знаком минус: -'
        f'</blockquote>'
    )

    msg = await message.answer(
        msg_text,
        reply_markup=keyboard,
        parse_mode=ParseMode.HTML
    )
    
    await bot.pin_chat_message(int(message.chat.id), int(msg.message_id))
    cur.execute(f"INSERT INTO games VALUES (\"{date_of_game}\", {int(msg.message_id)}, {int(msg.chat.id)})")
    con.commit()

@router.message(Command('close'))
async def close_handler(message: Message):
    try:
        based_msg_id = message.reply_to_message.message_id
    except:
        return
    await bot.unpin_chat_message(chat_id=int(message.chat.id), message_id=int(based_msg_id))
    await bot.delete_message(int(message.chat.id), int(message.message_id))

@router.message()
async def add_gamer(message: Message):
    cur = con.cursor()
    username = message.from_user.username
    data = cur.execute(f"SELECT date FROM games WHERE chat_id={int(message.chat.id)}")
    if len(data.fetchall()) == 0:
        return
    try:
        new_command = message.text.split(' ')
    except:
        return
    is_update = False
    try:
        based_msg_id = message.reply_to_message.message_id
    except:
        return
    if new_command[0] == '-':
        try:
            cur.execute(f"DELETE FROM gamers where chat_id={int(message.chat.id)} and user_id={int(message.from_user.id)} and msg_id={int(based_msg_id)}")
            con.commit()
            is_update = True
        except:
            return
    elif new_command[0] == '+':
        time_is_set = False
        time = '19:00'
        if bool(re.match(r'^\d\d[.:]\d\d\Z', new_command[-1])):
            time = new_command[-1].replace('.', ':')
            time_is_set = True
        if time_is_set:
            nickname = ' '.join(new_command[1:-1])
        else:
            nickname = ' '.join(new_command[1:])
        if len(nickname) > 20:
            await message.answer(f'{nickname} слишком большой, в записи отказано!')
            return
        if len([i for i in nickname if ((i.isascii() == True) or (i >= 'А' and i <= 'я'))]) == 0:
            await message.answer(f'{nickname} введен некоректно, используйте общепринятые символы.\n')
            return
        nicknames = cur.execute(f"SELECT nickname FROM gamers WHERE user_id=\"{int(message.from_user.id)}\" and chat_id={int(message.chat.id)} and msg_id={int(based_msg_id)}")
        if len(nicknames.fetchall()) == 0:
            try:
                cur.execute(f"INSERT INTO gamers VALUES (\"{nickname.lower()}\", \"{time}\", \"{int(message.from_user.id)}\", \"{int(message.chat.id)}\", \"{username}\", \"{int(based_msg_id)}\")")
            except:
                return
        else:
            cur.execute(f"UPDATE gamers SET time = \"{time}\", nickname = \"{nickname.lower()}\" WHERE chat_id={int(message.chat.id)} and user_id={int(message.from_user.id)} and msg_id={int(based_msg_id)}")
        con.commit()
        is_update = True
    else:
        pass
    if is_update:
        tuple_of_gamers = cur.execute(f"SELECT nickname, time, username FROM gamers where chat_id={int(message.chat.id)} and msg_id={int(based_msg_id)}").fetchall()
        data = cur.execute(f"SELECT * FROM games where chat_id={int(message.chat.id)} and msg_id={int(based_msg_id)}").fetchone()
        new_text = print_normal_date(data[0], tuple_of_gamers)
        try:
            await edit_message_text(data[2], data[1], new_text)
            await bot.delete_message(int(message.chat.id), int(message.message_id))
        except:
            return