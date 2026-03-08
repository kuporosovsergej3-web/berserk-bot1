# -*- coding: utf-8 -*-
import telebot
from telebot import types

# ВСТАВЬ СВОЙ ТОКЕН СЮДА
TOKEN = '8678135971:AAGP4EodPqwhmU-qd1tG-QPeasQfI7wk95A'  # Твой Токен
bot = telebot.TeleBot(TOKEN)

# СЛОВАРЬ ДЛЯ ХРАНЕНИЯ НАСТРОЕК
user_settings = {}


# ============================================
# КОМАНДА /start
# ============================================
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup(row_width=2)

    btn1 = types.InlineKeyboardButton(text="⚔️ Активировать Берсерк-режим", callback_data="activate")
    btn2 = types.InlineKeyboardButton(text="📖 Показать пример", callback_data="example")
    btn3 = types.InlineKeyboardButton(text="📜 Словарь терминов", callback_data="dictionary")
    btn4 = types.InlineKeyboardButton(text="❌ Отключить", callback_data="deactivate")

    markup.add(btn1, btn2, btn3, btn4)

    welcome = "⚔️ ДОБРО ПОЖАЛОВАТЬ В ЭПОХУ БЕРСЕРКА ⚔️\n\n"
    welcome += "Этот бот поможет тебе погрузиться в мир аниме 1997 года:\n"
    welcome += "• Чаты станут Полем брани\n"
    welcome += "• Сообщения — Словами\n"
    welcome += "• Ты — Воином\n\n"
    welcome += "Команды:\n"
    welcome += "/start - Начать\n"
    welcome += "/language - Платформа переводов\n"
    welcome += "/help - Помощь\n\n"
    welcome += "Выбери свою судьбу:"

    bot.send_message(message.chat.id, welcome, reply_markup=markup)


# ============================================
# КОМАНДА /language
# ============================================
@bot.message_handler(commands=['language'])
def language_platform(message):
    text = "🌍 ПЛАТФОРМА ПЕРЕВОДОВ TELEGRAM 🌍\n\n"
    text += "Ты можешь создать СВОЙ ЯЗЫК для Telegram в стиле Берсерк!\n\n"
    text += "Ссылки для создания:\n"
    text += "• Android: https://translations.telegram.org/android/\n"
    text += "• iOS: https://translations.telegram.org/ios/\n"
    text += "• Desktop: https://translations.telegram.org/desktop/\n\n"
    text += "Создай язык Мидленда!"

    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton("🌍 Перейти на платформу", url="https://translations.telegram.org")
    markup.add(btn)

    bot.send_message(message.chat.id, text, reply_markup=markup)


# ============================================
# КОМАНДА /help
# ============================================
@bot.message_handler(commands=['help'])
def help_command(message):
    text = "🛡️ ПОМОЩЬ ВОИНУ 🛡️\n\n"
    text += "Команды бота:\n"
    text += "/start - Запустить бота\n"
    text += "/language - Платформа переводов\n"
    text += "/help - Это меню\n\n"
    text += "Как пользоваться:\n"
    text += "1. Нажми /start\n"
    text += "2. Нажми 'Активировать Берсерк-режим'\n"
    text += "3. Пиши любые сообщения"

    bot.send_message(message.chat.id, text)


# ============================================
# ОБРАБОТКА КНОПОК
# ============================================
@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    if call.data == "activate":
        user_settings[call.from_user.id] = {"berserk_mode": True}
        bot.answer_callback_query(call.id, "⚔️ Берсерк-режим АКТИВИРОВАН!")

        example = "⚔️ ТВОЙ НОВЫЙ ИНТЕРФЕЙС ⚔️\n\n"
        example += "📜 СВИТОК СУДЬБЫ\n"
        example += "├ Истинное имя: [твоё имя]\n"
        example += "├ Позывной: @username\n"
        example += "└ О своей душе: [твой статус]\n\n"
        example += "⚔️ ПОЛЕ БРАНИ\n"
        example += "├ Разговор у костра с Гриффитсом\n"
        example += "├ Отряд Соколы (24 воина)\n"
        example += "└ Глашатай Крик совы\n\n"
        example += "⚙️ КУЗНИЦА\n"
        example += "├ Священные тайны\n"
        example += "├ Крепостные стены\n"
        example += "├ Наречие\n"
        example += "├ Облик мира\n"
        example += "└ Сложить оружие"

        bot.send_message(call.message.chat.id, example)

    elif call.data == "example":
        bot.answer_callback_query(call.id, "📖 Показываю пример")

        msg_example = "📖 ПРИМЕР СООБЩЕНИЯ 📖\n\n"
        msg_example += "🦅 Гриффитс [Соратник]\n"
        msg_example += "Статус: На поле боя\n"
        msg_example += "Последний раз покинул лагерь: вчера\n\n"
        msg_example += "Последнее начертание:\n"
        msg_example += "«Соберём отряд у костра перед битвой»"

        bot.send_message(call.message.chat.id, msg_example)

    elif call.data == "dictionary":
        bot.answer_callback_query(call.id, "📜 Словарь терминов")

        dict_text = "📜 СЛОВАРЬ ТЕРМИНОВ 📜\n\n"
        dict_text += "• profile → СВИТОК СУДЬБЫ\n"
        dict_text += "• name → Истинное имя\n"
        dict_text += "• username → Позывной\n"
        dict_text += "• bio → О своей душе\n"
        dict_text += "• chats → ПОЛЕ БРАНИ\n"
        dict_text += "• message → Слово\n"
        dict_text += "• typing → Точит перо\n"
        dict_text += "• online → На поле боя\n"
        dict_text += "• send → Метнуть копьё\n"
        dict_text += "• settings → КУЗНИЦА"

        bot.send_message(call.message.chat.id, dict_text)

    elif call.data == "deactivate":
        if call.from_user.id in user_settings:
            del user_settings[call.from_user.id]
        bot.answer_callback_query(call.id, "❌ Берсерк-режим отключён")
        bot.send_message(call.message.chat.id, "❌ Ты вернулся в обычный мир...")

# ============================================
# ОБРАБОТКА ТЕКСТОВЫХ СООБЩЕНИЙ (С ТВОИМИ ФРАЗАМИ!)
# ============================================
@bot.message_handler(func=lambda message: True)
def echo(message):
   if message.from_user.id in user_settings and user_settings[message.from_user.id].get("berserk_mode"):
            text = message.text.lower()

            # ===== ТВОИ ФРАЗЫ И ПОСХАЛКИ =====
            if "берсекс" in text or "посхалка" in text:
                reply = "Услышал тебя, родной! Ты открыл посхалку! 🎉"

            elif "сколько тебе лет" in text:
                reply = "Немало! Столько же, сколько и самой тьме... 🌙"

            elif "как тебя зовут" in text:
                reply = "Настоящему воину не должно знать имя другого воина! 🎭"

            elif "почему" in text:
                reply = "Потому что так надо! ✠"

            elif "кто ты" in text:
                reply = "Я — таинственный незнакомец. Перевожу на язык древних. 📜"

            elif "помощь" in text or "help" in text:
                reply = "Напиши /help для списка команд. 📖"

            elif "язык" in text or "перевод" in text:
                reply = "Хочешь создать свой язык? Напиши /language 🌍"

            elif "берсерк" in text or "бесперс" in text:
                reply = "Режим берсерка активирован! ⚔️🔥"

            # ===== ПЕРСОНАЖИ =====
            elif "гатс" in text:
                reply = "Чёрный Мечник. Носит Драконоборец и клеймо жертвы. ⚔️"

            elif "гриффит" in text:
                reply = "Белый пид... ой Сокол. Тот, кто пожертвовал всем ради мечты... 🦅"

            elif "каска" in text:
                reply = "Единственная женщина в отряде Соколов. Хранительница. 💔"

            # ===== ОБЩИЕ ФРАЗЫ =====
            elif "привет" in text or "здравствуй" in text or "здарова" in text:
                reply = "Здравствуй, воин! ⚔️"

            elif "как дела" in text or "как ты" in text:
                reply = "Меч наточен, дух готов к битве! 🛡️"

            elif "пока" in text or "до свидания" in text:
                reply = "До встречи в новой сече! 🌑"

            # ===== ЕСЛИ НИЧЕГО НЕ ПОДОШЛО =====
            else:
                reply = f"Твоё слово услышано: «{message.text}»\n\n_Эхо разносится по полю брани..._"
            bot.reply_to(message, reply, parse_mode='Markdown')
   else:
            if message.text not in ["/start", "/language", "/help"]:
                username = message.from_user.first_name or "воин"
                bot.reply_to(message, f"⚔️ Напиши /start чтобы активировать Берсерк-режим, {username}!")

  # ============================================
  # ЗАПУСК БОТА
  # ============================================
   print("✅ БОТ БЕРСЕРК ЗАПУЩЕН!")
   print("📱 Команды: /start, /language, /help")
   print("🎉 Посхалка: напиши 'берсекс'")
   print("🛑 Нажми Ctrl+C чтобы остановить")

bot.infinity_polling()