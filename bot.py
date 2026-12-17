
from services.amharic_bible import get_amharic_chapter
from services.bible_reference import (
    TESTAMENTS,
    AMHARIC_BOOK_NAMES,
    parse_reference,
)
import xml.etree.ElementTree as ET
import logging
import os
from datetime import date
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

DAILY_VERSES = [
    "John 3:16",
    "Psalm 23:1-4",
    "Philippians 4:13",
    "Romans 8:28",
    "Proverbs 3:5-6",
    "Isaiah 41:10",
    "Matthew 11:28",
    "Joshua 1:9",
    "Psalm 46:1",
    "Jeremiah 29:11",
    "Romans 12:2",
    "1 Corinthians 13:4-7",
    "Hebrews 11:1",
    "Matthew 6:33",
    "Psalm 119:105",
    "James 1:5",
    "Galatians 5:22-23",
    "2 Timothy 1:7",
    "Psalm 27:1",
    "John 14:6",
    "Romans 5:8",
    "Ephesians 2:8-9",
    "Micah 6:8",
    "Lamentations 3:22-23",
    "1 Peter 5:7",
    "Isaiah 40:31",
    "Matthew 5:16",
    "Colossians 3:23",
    "Psalm 121:1-2",
    "Revelation 21:4",
    "John 1:1",
]

LANGUAGE_MENU = [
    ["🇬🇧 English (KJV)", "🇪🇹 Amharic"],
    ["⬅️ Main Menu"],
]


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


def amharic_testament_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "📜 ብሉይ ኪዳን",
                callback_data="am:ot",
            ),
            InlineKeyboardButton(
                "✝️ አዲስ ኪዳን",
                callback_data="am:nt",
            ),
        ],
        [
            InlineKeyboardButton(
                "✍️ ጥቅስ አስገባ",
                callback_data="am:manual",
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

def get_amharic_books_keyboard(
    testament: str,
    page: int = 0,
) -> InlineKeyboardMarkup:
    books = list(TESTAMENTS[testament].keys())

    start = page * BOOKS_PER_PAGE
    page_books = books[start:start + BOOKS_PER_PAGE]

    keyboard = []

    for index in range(0, len(page_books), 2):
        row = []

        for offset in range(2):
            position = index + offset

            if position < len(page_books):
                book_index = start + position

                row.append(
                    InlineKeyboardButton(
                        page_books[position],
                        callback_data=(
                            f"am:book:{testament}:{book_index}"
                        ),
                    )
                )

        keyboard.append(row)

    navigation = []

    if page > 0:
        navigation.append(
            InlineKeyboardButton(
                "⬅️ Previous",
                callback_data=f"am:books:{testament}:{page - 1}",
            )
        )

    if start + BOOKS_PER_PAGE < len(books):
        navigation.append(
            InlineKeyboardButton(
                "Next ➡️",
                callback_data=f"am:books:{testament}:{page + 1}",
            )
        )

    if navigation:
        keyboard.append(navigation)

    keyboard.append([
        InlineKeyboardButton(
            "⬅️ Back",
            callback_data="am:back",
        )
    ])

    return InlineKeyboardMarkup(keyboard)


def get_amharic_chapters_keyboard(
    testament: str,
    book_index: int,
    page: int = 0,
) -> InlineKeyboardMarkup:
    book = list(TESTAMENTS[testament].keys())[book_index]
    chapter_count = TESTAMENTS[testament][book]

    start = page * CHAPTERS_PER_PAGE + 1
    end = min(start + CHAPTERS_PER_PAGE, chapter_count + 1)

    keyboard = []
    row = []

    for chapter in range(start, end):
        row.append(
            InlineKeyboardButton(
                str(chapter),
                callback_data=(
                    f"am:read:{testament}:{book_index}:{chapter}"
                ),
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
                callback_data=(
                    f"am:chapters:{testament}:{book_index}:{page - 1}"
                ),
            )
        )

    if end <= chapter_count:
        navigation.append(
            InlineKeyboardButton(
                "Next ➡️",
                callback_data=(
                    f"am:chapters:{testament}:{book_index}:{page + 1}"
                ),
            )
        )

    if navigation:
        keyboard.append(navigation)

    keyboard.append([
        InlineKeyboardButton(
            "⬅️ Back to Books",
            callback_data=f"am:books:{testament}:0",
        )
    ])

    return InlineKeyboardMarkup(keyboard)

def daily_verse_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "🇬🇧 English (KJV)",
                callback_data="daily:english",
            ),
        ],
        [
            InlineKeyboardButton(
                "🇪🇹 Amharic",
                callback_data="daily:amharic",
            ),
        ],
    ])

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    context.user_data.pop("awaiting_reference", None)
    context.user_data.pop("reference_mode", None)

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
    context.user_data.pop("reference_mode", None)

    await update.message.reply_text(
        "📖 Welcome to the Holy Bible!\n\n"
        "Choose your preferred language:",
        reply_markup=language_keyboard(),
    )


async def show_daily_verse(message: Message) -> None:
    await message.reply_text(
        "✨ Daily Verse\n\n"
        "Choose your preferred Bible language:",
        reply_markup=daily_verse_keyboard(),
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


async def read_amharic_chapter(
    message: Message,
    testament: str,
    book_index: int,
    chapter_number: int,
    reference: str | None = None,
    verse_start: int | None = None,
    verse_end: int | None = None,
) -> None:
    book = list(TESTAMENTS[testament])[book_index]

    try:
        verses = get_amharic_chapter(
            testament,
            book_index,
            chapter_number,
            verse_start,
            verse_end,
        )

        title = reference or f"{book} {chapter_number}"

        await message.reply_text(
            f"📖 {title}\n"
            "መጽሐፍ ቅዱስ — አማርኛ"
        )

        chapter_text = ""

        for verse_number, verse_text in verses:
            line = f"{verse_number}. {verse_text}\n\n"

            if len(chapter_text) + len(line) > 3500:
                await message.reply_text(chapter_text)
                chapter_text = ""

            chapter_text += line

        if chapter_text:
            await message.reply_text(
                chapter_text,
                reply_markup=InlineKeyboardMarkup([
                    [
                        InlineKeyboardButton(
                            "⬅️ ወደ ምዕራፎች",
                            callback_data=(
                                f"am:chapters:{testament}:{book_index}:0"
                            ),
                        )
                    ]
                ]),
            )

    except (FileNotFoundError, ET.ParseError, OSError, ValueError):
        logger.exception("Could not read Amharic Bible chapter.")

        await message.reply_text(
            "የመጽሐፍ ቅዱስ ምዕራፉን ማግኘት አልተቻለም። "
            "እባክዎ እንደገና ይሞክሩ።"
        )


async def read_amharic_reference(
    message: Message,
    text: str,
) -> None:
    parsed = parse_reference(text)

    if parsed is None:
        await message.reply_text(
            "ጥቅሱን ማወቅ አልተቻለም።\n\n"
            "ምሳሌዎች፡\n"
            "ዮሐንስ 3:16\n"
            "John 3:16\n"
            "ዘፍጥረት 1\n"
            "Genesis 1\n"
            "1 ጴጥሮስ 1:3-5"
        )
        return

    await read_amharic_chapter(
        message,
        parsed.testament,
        parsed.book_index,
        parsed.chapter,
        reference=text.strip(),
        verse_start=parsed.verse_start,
        verse_end=parsed.verse_end,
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
     # DAILY VERSE LANGUAGE SELECTION

    if data == "daily:english":
        await send_daily_verse(query.message, "english")
        return

    if data == "daily:amharic":
        await send_daily_verse(query.message, "amharic")
        return

    # AMHARIC BIBLE NAVIGATION

    if data in ("am:ot", "am:nt"):
        testament = "old" if data == "am:ot" else "new"

        title = (
            "📜 ብሉይ ኪዳን"
            if testament == "old"
            else "✝️ አዲስ ኪዳን"
        )

        await query.edit_message_text(
            f"{title}\n\nChoose a book:",
            reply_markup=get_amharic_books_keyboard(testament),
        )
        return

    if data.startswith("am:books:"):
        _, _, testament, page_text = data.split(":")
        page = int(page_text)

        await query.edit_message_text(
            "📖 Select a Bible book:",
            reply_markup=get_amharic_books_keyboard(
                testament,
                page,
            ),
        )
        return

    if data.startswith("am:book:"):
        _, _, testament, index_text = data.split(":")
        book_index = int(index_text)

        book = list(TESTAMENTS[testament].keys())[book_index]
        chapter_count = TESTAMENTS[testament][book]

        await query.edit_message_text(
            f"📖 {book}\n\n"
            f"ምዕራፎች: {chapter_count}\n"
            "Choose a chapter:",
            reply_markup=get_amharic_chapters_keyboard(
                testament,
                book_index,
            ),
        )
        return

    if data.startswith("am:chapters:"):
        _, _, testament, index_text, page_text = data.split(":")
        book_index = int(index_text)
        page = int(page_text)

        book = list(TESTAMENTS[testament].keys())[book_index]

        await query.edit_message_text(
            f"📖 {book}\n\nChoose a chapter:",
            reply_markup=get_amharic_chapters_keyboard(
                testament,
                book_index,
                page,
            ),
        )
        return

    if data.startswith("am:read:"):
        _, _, testament, index_text, chapter_text = data.split(":")

        await read_amharic_chapter(
            query.message,
            testament,
            int(index_text),
            int(chapter_text),
        )
        return

    if data == "am:manual":
        context.user_data["awaiting_reference"] = True
        context.user_data["reference_mode"] = "amharic"

        await query.message.reply_text(
            "✍️ ጥቅስ አስገባ\n\n"
            "You can type a reference in English or Amharic.\n\n"
            "ምሳሌዎች / Examples:\n"
            "ዮሐንስ 3:16\n"
            "John 3:16\n"
            "ዘፍጥረት 1\n"
            "Genesis 1\n"
            "1 ጴጥሮስ 1:3-5"
        )
        return

    if data == "am:back":
        await query.edit_message_text(
            "🇪🇹 የአማርኛ መጽሐፍ ቅዱስ\n\n"
            "የትኛውን ኪዳን ማንበብ ይፈልጋሉ?",
            reply_markup=amharic_testament_keyboard(),
        )
        return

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
        context.user_data["reference_mode"] = "english"

        await read_kjv(
            query.message,
            f"{book} {chapter}",
        )
        return

    if data == "manual":
        context.user_data["awaiting_reference"] = True
        context.user_data["reference_mode"] = "english"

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
    if update.message is None or update.message.text is None:
        return

    message = update.message.text.strip()

    if message == "📖 Holy Bible":
        await show_bible_menu(update, context)
        return

    if message == "⬅️ Main Menu":
        context.user_data.pop("awaiting_reference", None)
        context.user_data.pop("reference_mode", None)

        await update.message.reply_text(
            "Welcome back to the main menu!",
            reply_markup=main_keyboard(),
        )
        return

    if message == "🇬🇧 English (KJV)":
        context.user_data["awaiting_reference"] = True
        context.user_data["reference_mode"] = "english"

        await update.message.reply_text(
            "📖 English Bible — King James Version\n\n"
            "You can browse the Bible using the buttons below, "
            "or type any reference manually.\n\n"
            "Examples: Genesis 1, John 3:16, Psalm 23",
            reply_markup=testament_keyboard(),
        )
        return

    if message == "🇪🇹 Amharic":
        context.user_data["awaiting_reference"] = True
        context.user_data["reference_mode"] = "amharic"

        await update.message.reply_text(
            "🇪🇹 የአማርኛ መጽሐፍ ቅዱስ\n\n"
            "የትኛውን ኪዳን ማንበብ ይፈልጋሉ?\n"
            "You can also enter a reference manually "
            "in English or Amharic.",
            reply_markup=amharic_testament_keyboard(),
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
        await show_daily_verse(update.message)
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
        if context.user_data.get("reference_mode") == "amharic":
            await read_amharic_reference(update.message, message)
        else:
            await read_kjv(update.message, message)
        return

    await update.message.reply_text(
        "Please choose an option from the menu.",
        reply_markup=main_keyboard(),
    )


async def send_daily_verse(
    message: Message,
    language: str,
) -> None:
    reference = DAILY_VERSES[
        date.today().toordinal() % len(DAILY_VERSES)
    ]

    today = date.today().isoformat()

    if language == "english":
        await message.reply_text(
            f"✨ Daily Verse ({today})\n"
            f"📖 {reference}\n"
            "King James Version (KJV)"
        )

        await read_kjv(message, reference)
        return

    if language == "amharic":
        parsed = parse_reference(reference)

        if parsed is None:
            await message.reply_text(
                "የዛሬን ጥቅስ ማግኘት አልተቻለም።"
            )
            return

        book_index = parsed.book_index

        if parsed.testament == "new":
            book_index += 39

        amharic_reference = (
            f"{AMHARIC_BOOK_NAMES[book_index]} "
            f"{parsed.chapter}"
        )

        if parsed.verse_start is not None:
            amharic_reference += f":{parsed.verse_start}"

            if parsed.verse_end != parsed.verse_start:
                amharic_reference += f"-{parsed.verse_end}"

        await message.reply_text(
            f"✨ የዕለቱ ጥቅስ ({today})\n"
            f"📖 {amharic_reference}\n"
            "የአማርኛ መጽሐፍ ቅዱስ"
        )

        await read_amharic_chapter(
            message,
            parsed.testament,
            parsed.book_index,
            parsed.chapter,
            reference=amharic_reference,
            verse_start=parsed.verse_start,
            verse_end=parsed.verse_end,
        )
        return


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
