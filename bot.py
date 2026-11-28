
import logging
import os
from urllib.parse import quote

import httpx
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
BIBLE_API_URL = "https://bible-api.com"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger(__name__)

MENU = [
    ["📖 Holy Bible", "🔎 Bible Search"],
    ["📚 Study Guides", "🏛️ Christian History"],
    ["✨ Daily Verse", "🔖 My Bookmarks"],
    ["ℹ️ Help"],
]

LANGUAGE_MENU = [
    ["🇬🇧 English (KJV)", "🇪🇹 Amharic"],
    ["⬅️ Main Menu"],
]


def main_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(MENU, resize_keyboard=True)


def language_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        LANGUAGE_MENU,
        resize_keyboard=True,
    )


async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    context.user_data.pop("awaiting_reference", None)

    await update.message.reply_text(
        "Welcome to Bible Companion! 📖\n\n"
        "Explore the Holy Bible, biblical references, "
        "Christian history, and Bible study guides.\n\n"
        "Choose an option below to begin.",
        reply_markup=main_keyboard(),
    )


async def show_bible_menu(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    context.user_data.pop("awaiting_reference", None)

    await update.message.reply_text(
        "📖 Welcome to the Holy Bible!\n\n"
        "Choose your preferred language:",
        reply_markup=language_keyboard(),
    )


async def read_kjv(
    update: Update,
    reference: str,
) -> None:
    encoded_reference = quote(reference, safe="")

    url = (
        f"{BIBLE_API_URL}/{encoded_reference}"
        "?translation=kjv"
    )

    try:
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.get(url)

            if response.status_code == 404:
                await update.message.reply_text(
                    "I couldn't find that Bible reference.\n"
                    "Try an example: Genesis 1 or John 3:16."
                )
                return

            if response.status_code == 429:
                await update.message.reply_text(
                    "Too many requests. Please wait a little "
                    "before trying again."
                )
                return

            response.raise_for_status()
            data = response.json()

        verses = data.get("verses", [])

        if not verses:
            await update.message.reply_text(
                "No verses were found. Please check your reference."
            )
            return

        reference_title = data.get("reference", reference)

        await update.message.reply_text(
            f"📖 {reference_title}\n"
            "King James Version (KJV)"
        )

        chapter_text = ""

        for verse in verses:
            verse_number = verse.get("verse", "")
            verse_text = verse.get("text", "").strip()

            line = f"{verse_number}. {verse_text}\n\n"

            if len(chapter_text) + len(line) > 3800:
                await update.message.reply_text(chapter_text)
                chapter_text = ""

            chapter_text += line

        if chapter_text:
            await update.message.reply_text(chapter_text)

    except httpx.TimeoutException:
        await update.message.reply_text(
            "The Bible service took too long to respond. "
            "Please try again."
        )

    except httpx.HTTPStatusError:
        logger.exception("Bible API returned an HTTP error.")

        await update.message.reply_text(
            "The Bible service is temporarily unavailable."
        )

    except (httpx.RequestError, ValueError):
        logger.exception("Could not retrieve Bible passage.")

        await update.message.reply_text(
            "Unable to retrieve the Bible passage. Please try again."
        )


async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    await update.message.reply_text(
        "Available commands:\n\n"
        "/start - Open the main menu\n"
        "/bible - Read the Holy Bible\n"
        "/help - Get help\n\n"
        "You can also use the menu buttons."
    )


async def handle_menu(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    message = update.message.text.strip()

    if message == "📖 Holy Bible":
        await show_bible_menu(update, context)
        return

    if message == "⬅️ Main Menu":
        context.user_data.pop("awaiting_reference", None)

        await update.message.reply_text(
            "Welcome back to the main menu!",
            reply_markup=main_keyboard(),
        )
        return

    if message == "🇬🇧 English (KJV)":
        context.user_data["awaiting_reference"] = True

        await update.message.reply_text(
            "📖 English Bible — King James Version\n\n"
            "Enter a Bible reference:\n\n"
            "Examples:\n"
            "Genesis 1\n"
            "John 3:16\n"
            "Psalm 23\n"
            "Romans 8:28-39"
        )
        return

    if message == "🇪🇹 Amharic":
        await update.message.reply_text(
            "🇪🇹 The Amharic Bible is currently being integrated.\n"
            "It will be available in a future update."
        )
        return

    if message == "🔎 Bible Search":
        await update.message.reply_text(
            "Biblical keyword search is coming soon."
        )
        return

    if message == "📚 Study Guides":
        await update.message.reply_text(
            "Bible study guides are coming soon."
        )
        return

    if message == "🏛️ Christian History":
        await update.message.reply_text(
            "Christian history resources are coming soon."
        )
        return

    if message == "✨ Daily Verse":
        await update.message.reply_text(
            "Daily Bible verses are coming soon."
        )
        return

    if message == "🔖 My Bookmarks":
        await update.message.reply_text(
            "Your saved verses will appear here."
        )
        return

    if message == "ℹ️ Help":
        await help_command(update, context)
        return

    if context.user_data.get("awaiting_reference"):
        await read_kjv(update, message)
        return

    await update.message.reply_text(
        "Please choose an option from the menu.",
        reply_markup=main_keyboard(),
    )



def main() -> None:
    if not BOT_TOKEN:
        raise ValueError(
            "BOT_TOKEN is missing from your .env file."
        )

    app = (
        Application.builder()
        .token(BOT_TOKEN)
        .connect_timeout(30)
        .read_timeout(30)
        .write_timeout(30)
        .pool_timeout(30)
        .get_updates_connect_timeout(30)
        .get_updates_read_timeout(30)
        .get_updates_write_timeout(30)
        .get_updates_pool_timeout(30)
        .build()
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("bible", show_bible_menu))

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_menu,
        )
    )

    print("Bible Companion is running...")

    app.run_polling()


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
