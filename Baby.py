
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# Токен Telegram-бота
TOKEN ="9174352524:AAFSqHMVEukfYY3b7MJJ8YTfTmIyiqKNch0"

# Имя автора бота
AUTHOR = "Бекберген Абдолла"  

# Список случайных шуток
jokes = [
    "Почему программист не любит природу? Там слишком много багов! 😂",
    "Программист заходит в магазин и покупает 0 бутылок молока. Ошибок нет! 😄",
    "Почему Python такой спокойный? Потому что у него всё под контролем! 🐍",
    "Сколько программистов нужно, чтобы заменить лампочку? Ни одного — это аппаратная проблема! 💡",
    "Почему компьютер замёрз? Потому что оставил Windows открытым! 😂",
]


# Создаём меню с inline-кнопками
def get_keyboard():
    keyboard = [
        [InlineKeyboardButton("ℹ️ О боте", callback_data="about")],
        [InlineKeyboardButton("😂 Шутка", callback_data="joke")],
        [InlineKeyboardButton("👤 Автор", callback_data="author")],
    ]
    return InlineKeyboardMarkup(keyboard)


# Обрабатываем команду /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! 👋\n"
        "Я Telegram-бот.\n"
        "Выбери нужную кнопку:",
        reply_markup=get_keyboard()
    )


# Обрабатываем нажатия на inline-кнопки
async def button_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query

    # Подтверждаем получение нажатия кнопки
    await query.answer()

    # Определяем, какая кнопка была нажата
    if query.data == "about":
        text = (
            "ℹ️ О боте\n\n"
            "Я простой Telegram-бот, созданный на Python.\n"
            "Могу рассказать о себе, пошутить и показать автора."
        )

    elif query.data == "joke":
        # Выбираем случайную шутку из списка
        text = "😂 Случайная шутка:\n\n" + random.choice(jokes)

    elif query.data == "author":
        text = f"👤 Автор бота:\n\n{AUTHOR}"

    else:
        text = "Неизвестная команда."
        
    # Отправляем ответ отдельным сообщением
    # Inline-кнопки остаются в предыдущем сообщении
    await query.message.reply_text(text)


# Запускаем Telegram-бота
def main():
    # Создаём приложение
    app = ApplicationBuilder().token(TOKEN).build()

    # Регистрируем обработчик команды /start
    app.add_handler(CommandHandler("start", start))

    # Регистрируем обработчик inline-кнопок
    app.add_handler(CallbackQueryHandler(button_handler))

    # Запускаем бота в режиме polling
    print("Бот запущен!")
    app.run_polling()


if __name__ == "__main__":
    main()
