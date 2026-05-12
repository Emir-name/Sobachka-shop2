import telebot
from telebot import types

# === НАСТРОЙКИ ===
BOT_TOKEN = "8491169202:AAGvDcvw886zCaZlWFhvMJuJ6whLSsIZgDg"
ADMIN_ID = 8494475782

bot = telebot.TeleBot(BOT_TOKEN)

# хранение тикетов
tickets = {}

# /start
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "👋 Введи свой тикет:")

# получение тикета
@bot.message_handler(func=lambda message: True)
def handle_ticket(message):
    user_id = message.from_user.id
    ticket_code = message.text.strip()

    tickets[ticket_code] = user_id

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("✅ Принять", callback_data=f"ok|{ticket_code}"),
        types.InlineKeyboardButton("❌ Отклонить", callback_data=f"no|{ticket_code}")
    )

    bot.send_message(
        ADMIN_ID,
        f"📩 Новый тикет\n\n"
        f"🎟 Код: {ticket_code}\n"
        f"👤 User ID: {user_id}",
        reply_markup=markup
    )

    bot.send_message(message.chat.id, "✅ Тикет отправлен на проверку!")

# кнопки админа
@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    try:
        action, ticket_code = call.data.split("|")
        user_id = tickets.get(ticket_code)

        if not user_id:
            bot.answer_callback_query(call.id, "Тикет не найден")
            return

        if action == "ok":
            bot.send_message(user_id, "✅ Оплата подтверждена! Донат выдан.")
            bot.edit_message_text("✔ Принято", call.message.chat.id, call.message.message_id)

        elif action == "no":
            bot.send_message(user_id, "❌ Оплата отклонена.")
            bot.edit_message_text("✖ Отклонено", call.message.chat.id, call.message.message_id)

    except Exception as e:
        print(e)

bot.polling()