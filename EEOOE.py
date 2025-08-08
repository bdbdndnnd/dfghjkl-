import os
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

API_TOKEN = os.getenv("API_TOKEN")
if not API_TOKEN:
    raise ValueError("Установи переменную окружения API_TOKEN")

GROUP_ID = "@hhhltewcbut"  # Твоя группа для пересылки заявок

start_keyboard = ReplyKeyboardMarkup(
    [[KeyboardButton("🚀 Хочу попробовать")]], resize_keyboard=True
)

agree_keyboard = ReplyKeyboardMarkup(
    [[KeyboardButton("✅ Согласен"), KeyboardButton("❌ Нет")]], resize_keyboard=True
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Если вы ищете работу без вложений — нажмите кнопку ниже.",
        reply_markup=start_keyboard
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🚀 Хочу попробовать":
        await update.message.reply_text(
            "💼 Описание работы:\n\n"
            "1️⃣ Вы находите заказчика, который нуждается в отзывах.\n"
            "2️⃣ Вы публикуете заказы в нашем канале, который мы вам предоставляем.\n"
            "3️⃣ Клиенты пишут вам, и вы объясняете им, как правильно написать отзыв.\n"
            "4️⃣ Вы самостоятельно назначаете цену за отзыв.\n\n"
            "💰 Например:\n"
            "• Заказчик платит 100 ₽ за отзыв.\n"
            "• Вы платите исполнителю 50 ₽.\n"
            "• Остальное — ваша прибыль.\n"
            "• При этом 15% с каждого выполненного отзыва вы отдаёте нам как комиссию.\n\n"
            "🔔 Комиссия начисляется только с реально выполненных и подтверждённых отзывов.\n\n"
            "📌 Если вы не можете найти заказчиков, мы пришлём бесплатный пример, где можно брать отзывы бесплатно.",
            reply_markup=agree_keyboard
        )

    elif text == "✅ Согласен":
        await update.message.reply_text(
            "📌 Все ссылки:\n\n"
            "👥 Чат работников: https://t.me/+Z3K-xYr6Cxo4YjJi\n"
            "📢 Канал заказов: Stellary2\n"
            "📲 Связь с менеджером: @mashi_kss"
        )

    elif text == "❌ Нет":
        await update.message.reply_text("Хорошо, если передумаете — нажмите /start 😉")

    else:
        # Пересылка всех прочих сообщений в группу
        user = update.message.from_user
        username = user.username if user.username else user.id
        msg_text = update.message.text or "<пустое сообщение>"
        await context.bot.send_message(
            chat_id=GROUP_ID,
            text=f"Заявка от @{username}:\n\n{msg_text}"
        )
        # НЕ отвечаем пользователю — как просил


def main():
    app = ApplicationBuilder().token(API_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, button_handler))

    app.run_polling()


if __name__ == "__main__":
    main()

