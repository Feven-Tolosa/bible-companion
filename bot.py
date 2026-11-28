
import logging
import os
from urllib.parse import quote

import httpx
from dotenv import load_dotenv
from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    ReplyKeyboardMarkup,
    Update,
)
from telegram.ext import (
    Application,
    CallbackQueryHandler,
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


# Bible books and their chapter counts
OLD_TESTAMENT = {
    "Genesis": 50,
    "Exodus": 40,
    "Leviticus": 27,
    "Numbers": 36,
    "Deuteronomy": 34,
    "Joshua": 24,
    "Judges": 21,
    "Ruth": 4,
    "1 Samuel": 31,
    "2 Samuel": 24,
    "1 Kings": 22,
    "2 Kings": 25,
    "1 Chronicles": 29,
    "2 Chronicles": 36,
    "Ezra": 10,
    "Nehemiah": 13,
    "Esther": 10,
    "Job": 42,
    "Psalms": 150,
    "Proverbs": 31,
    "Ecclesiastes": 12,
    "Song of Solomon": 8,
    "Isaiah": 66,
    "Jeremiah": 52,
    "Lamentations": 5,
    "Ezekiel": 48,
    "Daniel": 12,
    "Hosea": 14,
    "Joel": 3,
    "Amos": 9,
    "Obadiah": 1,
    "Jonah": 4,
    "Micah": 7,
    "Nahum": 3,
    "Habakkuk": 3,
    "Zephaniah": 3,
    "Haggai": 2,
    "Zechariah": 14,
    "Malachi": 4,
}

NEW_TESTAMENT = {
    "Matthew": 28,
    "Mark": 16,
    "Luke": 24,
    "John": 21,
    "Acts": 28,
    "Romans": 16,
    "1 Corinthians": 16,
    "2 Corinthians": 13,
    "Galatians": 6,
    "Ephesians": 6,
    "Philippians": 4,
    "Colossians": 4,
    "1 Thessalonians": 5,
    "2 Thessalonians": 3,
    "1 Timothy": 6,
    "2 Timothy": 4,
    "Titus": 3,
    "Philemon": 1,
    "Hebrews": 13,
    "James": 5,
    "1 Peter": 5,
    "2 Peter": 3,
    "1 John": 5,
    "2 John": 1,
    "3 John": 1,
    "Jude": 1,
    "Revelation": 22,
}

TESTAMENTS = {
    "old": OLD_TESTAMENT,
    "new": NEW_TESTAMENT,
}

BOOKS_PER_PAGE = 12
CHAPTERS_PER_PAGE = 20


def main_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(MENU, resize_keyboard=True)


def language_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        LANGUAGE_MENU,
        resize_keyboard=True,
    )


def testament_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "📜 Old Testament",
                callback_data="testament:old",
            ),
            InlineKeyboardButton(
                "✝️ New Testament",
                callback_data="testament:new",
            ),
        ],
        [
            InlineKeyboardButton(
                "✍️ Enter Reference Manually",
                callback_data="manual",
            )
        ],
    ])


def get_books_keyboard(
    testament: str,
    page: int = 0,
) -> InlineKeyboardMarkup:
    books = list(TESTAMENTS[testament].keys())

    start = page * BOOKS_PER_PAGE
    page_books = books[start:start + BOOKS_PER_PAGE]

    keyboard = []

    for index in range(0, len(page_books), 2):
        row = [
            InlineKeyboardButton(
                page_books[index],
                callback_data=f"book:{testament}:{page_books[index]}",
            )
        ]

        if index + 1 < len(page_books):
            row.append(
                InlineKeyboardButton(
                    page_books[index + 1],
                    callback_data=f"book:{testament}:{page_books[index + 1]}",
                )
            )

        keyboard.append(row)

    navigation = []

    if page > 0:
        navigation.append(
            InlineKeyboardButton(
                "⬅️ Previous",
                callback_data=f"books:{testament}:{page - 1}",
            )
        )

    if start + BOOKS_PER_PAGE < len(books):
        navigation.append(
            InlineKeyboardButton(
                "Next ➡️",
                callback_data=f"books:{testament}:{page + 1}",
            )
        )

    if navigation:
        keyboard.append(navigation)

    keyboard.append([
        InlineKeyboardButton(
            "⬅️ Back to Testaments",
            callback_data="back:testaments",
        )
    ])

    return InlineKeyboardMarkup(keyboard)


def get_chapters_keyboard(
    testament: str,
    book: str,
    page: int = 0,
) -> InlineKeyboardMarkup:
    chapter_count = TESTAMENTS[testament][book]

    start = page * CHAPTERS_PER_PAGE + 1
    end = min(start + CHAPTERS_PER_PAGE, chapter_count + 1)

    keyboard = []
    row = []

    for chapter in range(start, end):
        row.append(
            InlineKeyboardButton(
                str(chapter),
                callback_data=f"read:{book}:{chapter}",
            )
        )

        if len(row) == 5:
            keyboard.append(row)
            row = []

    if row:
        keyboard.append(row)

    navigation = []

    if page > 0:
        navigation.append(
            InlineKeyboardButton(
                "⬅️ Previous",
                callback_data=f"chapters:{testament}:{book}:{page - 1}",
            )
        )

    if end <= chapter_count:
        navigation.append(
            InlineKeyboardButton(
                "Next ➡️",
                callback_data=f"chapters:{testament}:{book}:{page + 1}",
            )
        )

    if navigation:
        keyboard.append(navigation)

    keyboard.append([
        InlineKeyboardButton(
            "⬅️ Back to Books",
            callback_data=f"books:{testament}:0",
        )
    ])

    return InlineKeyboardMarkup(keyboard)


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
    message: Message,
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
                await message.reply_text(
                    "I couldn't find that Bible reference.\n"
                    "Try Genesis 1 or John 3:16."
                )
                return

            if response.status_code == 429:
                await message.reply_text(
                    "Too many requests. Please wait a little."
                )
                return

            response.raise_for_status()
            data = response.json()

        verses = data.get("verses", [])

        if not verses:
            await message.reply_text(
                "No verses were found. Please check your reference."
            )
            return

        reference_title = data.get("reference", reference)

        await message.reply_text(
            f"📖 {reference_title}\n"
            "King James Version (KJV)"
        )

        chapter_text = ""

        for verse in verses:
            verse_number = verse.get("verse", "")
            verse_text = verse.get("text", "").strip()

            line = f"{verse_number}. {verse_text}\n\n"

            if len(chapter_text) + len(line) > 3800:
                await message.reply_text(chapter_text)
                chapter_text = ""

            chapter_text += line

        if chapter_text:
            await message.reply_text(chapter_text)

    except httpx.TimeoutException:
        await message.reply_text(
            "The Bible service took too long to respond. Try again."
        )

    except httpx.HTTPStatusError:
        logger.exception("Bible API HTTP error.")

        await message.reply_text(
            "The Bible service is temporarily unavailable."
        )

    except (httpx.RequestError, ValueError):
        logger.exception("Bible API request failed.")

        await message.reply_text(
            "Unable to retrieve the Bible passage. Please try again."
        )


async def handle_callback(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    query = update.callback_query

    if query is None or query.data is None:
        return

    await query.answer()

    data = query.data

    if data == "testament:old" or data == "testament:new":
        testament = data.split(":")[1]

        title = (
            "Old Testament — 39 Books"
            if testament == "old"
            else "New Testament — 27 Books"
        )

        await query.edit_message_text(
            f"📖 {title}\n\nSelect a book:",
            reply_markup=get_books_keyboard(testament),
        )
        return

    if data.startswith("books:"):
        _, testament, page_text = data.split(":")
        page = int(page_text)

        title = (
            "Old Testament"
            if testament == "old"
            else "New Testament"
        )

        await query.edit_message_text(
            f"📖 {title}\n\nSelect a book:",
            reply_markup=get_books_keyboard(testament, page),
        )
        return

    if data.startswith("book:"):
        _, testament, book = data.split(":", 2)

        chapter_count = TESTAMENTS[testament][book]

        await query.edit_message_text(
            f"📖 {book}\n\n"
            f"This book has {chapter_count} chapters.\n"
            "Choose a chapter:",
            reply_markup=get_chapters_keyboard(
                testament,
                book,
            ),
        )
        return

    if data.startswith("chapters:"):
        _, testament, book, page_text = data.split(":", 3)
        page = int(page_text)

        await query.edit_message_text(
            f"📖 {book}\n\nChoose a chapter:",
            reply_markup=get_chapters_keyboard(
                testament,
                book,
                page,
            ),
        )
        return

    if data.startswith("read:"):
        _, book, chapter_text = data.split(":", 2)
        chapter = int(chapter_text)

        context.user_data["awaiting_reference"] = True

        await read_kjv(
            query.message,
            f"{book} {chapter}",
        )
        return

    if data == "manual":
        context.user_data["awaiting_reference"] = True

        await query.message.reply_text(
            "✍️ Enter any Bible reference manually.\n\n"
            "Examples:\n"
            "Genesis 1\n"
            "John 3:16\n"
            "Psalm 23\n"
            "Romans 8:28-39"
        )
        return

    if data == "back:testaments":
        await query.edit_message_text(
            "📖 Choose a testament:",
            reply_markup=testament_keyboard(),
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
        "You can browse books and chapters using buttons "
        "or enter Bible references manually."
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
            "You can browse the Bible using the buttons below, "
            "or type any reference manually.\n\n"
            "Examples: Genesis 1, John 3:16, Psalm 23",
            reply_markup=testament_keyboard(),
        )
        return

    if message == "🇪🇹 Amharic":
        await update.message.reply_text(
            "🇪🇹 The Amharic Bible is currently being integrated."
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

    # Preserve the existing manual reference lookup.
    if context.user_data.get("awaiting_reference"):
        await read_kjv(update.message, message)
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

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("bible", show_bible_menu))

    app.add_handler(
        CallbackQueryHandler(handle_callback)
    )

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
