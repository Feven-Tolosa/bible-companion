
import logging
import os

from dotenv import load_dotenv
from telegram import ReplyKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

MENU = [
    ["📖 Holy Bible", "🔎 Bible Search"],
    ["📚 Study Guides", "🏛️ Christian History"],
    ["✨ Daily Verse", "🔖 My Bookmarks"],
    ["ℹ️ Help"],
]


async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    keyboard = ReplyKeyboardMarkup(
        MENU,
        resize_keyboard=True,
    )

    await update.message.reply_text(
        "Welcome to Bible Companion! 📖\n\n"
        "Explore the Holy Bible, biblical references, "
        "Christian history, and Bible study guides.\n\n"
        "Choose an option below to begin.",
        reply_markup=keyboard,
    )


async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    await update.message.reply_text(
        "Available commands:\n\n"
        "/start - Open the main menu\n"
        "/help - Get help\n\n"
        "You can also use the menu buttons."
    )


async def handle_menu(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    message = update.message.text

    responses = {
        "📖 Holy Bible": "The Bible reading section is coming soon.",
        "🔎 Bible Search": "Biblical reference search is coming soon.",
        "📚 Study Guides": "Bible study guides are coming soon.",
        "🏛️ Christian History": "Christian history resources are coming soon.",
        "✨ Daily Verse": "Daily Bible verses are coming soon.",
        "🔖 My Bookmarks": "Your saved verses will appear here.",
        "ℹ️ Help": "Use /help to see available commands.",
    }

    await update.message.reply_text(
        responses.get(message, "Please choose an option from the menu.")
    )


def main() -> None:
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN is missing from your .env file.")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_menu)
    )

    print("Bible Companion is running...")

    app.run_polling()


if __name__ == "__main__":
    main()
