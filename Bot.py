import json
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN") or "ВАШ_НОВЫЙ_ТОКЕН_ИЗ_BOTFATHER"
USERS_FILE = "users.json"


def load_users():
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)
                if isinstance(data, dict):
                    return data
        except (json.JSONDecodeError, OSError):
            pass

    return {}


def save_users():
    with open(USERS_FILE, "w", encoding="utf-8") as file:
        json.dump(users, file, ensure_ascii=False, indent=2)


users = load_users()


def get_or_create_user(user_id: str):
    if user_id not in users:
        users[user_id] = {
            "name": "Абдолла",
            "color": "Красный",
        }
        save_users()
    return users[user_id]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    get_or_create_user(user_id)

    await update.message.reply_text(
        "Привет! Я бот, который запоминает данные!\n\n"
        "/name Имя — сохранить имя\n"
        "/color Цвет — сохранить любимый цвет\n"
        "/profile — посмотреть профиль"
    )


async def set_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)

    if not context.args:
        await update.message.reply_text(
            "Напиши имя сразу после команды. Например: /name Абдолла"
        )
        return

    name = " ".join(context.args)
    user = get_or_create_user(user_id)
    user["name"] = name
    save_users()

    await update.message.reply_text(f"Имя сохранено: {name}")


async def set_color(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)

    if not context.args:
        await update.message.reply_text(
            "Напиши цвет сразу после команды. Например: /color Красный"
        )
        return

    color = " ".join(context.args)
    user = get_or_create_user(user_id)
    user["color"] = color
    save_users()

    await update.message.reply_text(f"Любимый цвет сохранён: {color}")


async def profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)

    if user_id not in users:
        await update.message.reply_text(
            "У тебя пока нет профиля. Введи /start"
        )
        return

    user = users[user_id]

    await update.message.reply_text(
        "👤 Твой профиль:\n\n"
        f"Имя: {user['Абдолла']}\n"
        f"Любимый цвет: {user['Красный']}"
    )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("name", set_name))
    app.add_handler(CommandHandler("color", set_color))
    app.add_handler(CommandHandler("profile", profile))

    print("Бот запущен!")
    app.run_polling()


if __name__ == "__main__":
    main()