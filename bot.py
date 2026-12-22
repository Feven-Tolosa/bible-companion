from keyboards.daily_verse import daily_verse_keyboard

from services.amharic_bible import get_amharic_chapter

from services.bible_reference import (

    TESTAMENTS,

    parse_reference,

)

from services.daily_verse import (

    get_daily_verse,

    get_amharic_daily_reference,

)

from services.bible_search import (

    highlight,

    search_amharic,

    search_kjv,

)

from services.study_guides import (

    STUDY_CATEGORIES,

    get_category,

    get_lesson,

)

from services.christian_history import (

    HISTORY_CATEGORIES,

    get_article,

    get_category as get_history_category,

)

from services.preferences import (

    get_preferences,

    set_preference,

)

from services.reading_progress import (

    TOTAL_CHAPTERS,

    TOTAL_NT_CHAPTERS,

    TOTAL_OT_CHAPTERS,

    book_name,

    get_completed,

    get_stats,

    mark_chapter,

    remove_chapter,

)

import html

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

import utils.transport
import utils.session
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

    ["✨ Daily Verse", "📊 Reading Progress"],

    ["⚙️ Settings", "ℹ️ Help"],

]





LANGUAGE_MENU = [

    ["🇬🇧 English (KJV)", "🇪🇹 Amharic"],

    ["⬅️ Main Menu"],

]





BOOKS_PER_PAGE = 12

CHAPTERS_PER_PAGE = 20

SEARCH_RESULTS_PER_PAGE = 5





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





async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    context.user_data.pop("awaiting_reference", None)
    context.user_data.pop("reference_mode", None)
    context.user_data.pop("awaiting_search", None)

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



    user_id = update.effective_user.id

    prefs = get_preferences(user_id)

    language = prefs.get("bible_language")



    if language == "english":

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



    if language == "amharic":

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
            parsed = parse_reference(reference)
            markup = None

            if parsed is not None:
                markup = InlineKeyboardMarkup(
                    [
                        [
                            InlineKeyboardButton(
                                "✅ Mark as Read",
                                callback_data=(
                                    "progress:mark:en:"
                                    f"{parsed.testament}:"
                                    f"{parsed.book_index}:"
                                    f"{parsed.chapter}"
                                ),
                            )
                        ]
                    ]
                )

            await message.reply_text(
                chapter_text, reply_markup=markup
            )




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
                            "✅ Mark as Read",
                            callback_data=(
                                "progress:mark:am:"
                                f"{testament}:{book_index}:"
                                f"{chapter_number}"
                            ),
                        )
                    ],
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





async def send_search_page(

    target,

    context: ContextTypes.DEFAULT_TYPE,

    page: int,

    edit: bool = False,

) -> None:

    results = context.user_data.get("search_results", [])

    query = context.user_data.get("search_query", "")



    if not results:

        text = f"🔎 No verses found for \"{query}\"."

        markup = InlineKeyboardMarkup([

            [

                InlineKeyboardButton(

                    "⬅️ Back to Main Menu",

                    callback_data="search:main",

                )

            ]

        ])



        if edit:

            await target.edit_message_text(

                text, reply_markup=markup

            )

        else:

            await target.reply_text(text, reply_markup=markup)

        return



    total = len(results)

    page_count = (total - 1) // SEARCH_RESULTS_PER_PAGE

    page = max(0, min(page, page_count))

    context.user_data["search_page"] = page



    start = page * SEARCH_RESULTS_PER_PAGE

    end = min(start + SEARCH_RESULTS_PER_PAGE, total)



    lines = [

        f"🔎 Search: {query}",

        f"Showing {start + 1}-{end} of {total}",

        "",

    ]



    for result in results[start:end]:

        reference = html.escape(result["reference"])

        verse_text = highlight(result["text"], query)

        lines.append(f"<b>{reference}</b>")

        lines.append(verse_text)

        lines.append("")



    body = "\n".join(lines).strip()



    navigation = []



    if page > 0:

        navigation.append(

            InlineKeyboardButton(

                "⬅️ Prev",

                callback_data=f"search:page:{page - 1}",

            )

        )



    if end < total:

        navigation.append(

            InlineKeyboardButton(

                "Next ➡️",

                callback_data=f"search:page:{page + 1}",

            )

        )



    rows = []



    if navigation:

        rows.append(navigation)



    rows.append(

        [

            InlineKeyboardButton(

                "🔍 New Search",

                callback_data="search:again",

            ),

            InlineKeyboardButton(

                "⬅️ Back to Main Menu",

                callback_data="search:main",

            ),

        ]

    )



    markup = InlineKeyboardMarkup(rows)



    if edit:

        await target.edit_message_text(

            body,

            reply_markup=markup,

            parse_mode="HTML",

        )

    else:

        await target.reply_text(

            body,

            reply_markup=markup,

            parse_mode="HTML",

        )





async def show_study_categories(target) -> None:

    rows = []



    for index, category in enumerate(STUDY_CATEGORIES):

        rows.append(

            [

                InlineKeyboardButton(

                    category["title"],

                    callback_data=f"study:cat:{index}",

                )

            ]

        )



    rows.append(

        [

            InlineKeyboardButton(

                "⬅️ Back to Main Menu",

                callback_data="study:main",

            )

        ]

    )



    await target.reply_text(

        "📚 Bible Study Guides\n\n"

        "Choose a category:",

        reply_markup=InlineKeyboardMarkup(rows),

    )





async def show_study_lessons(target, cat_index: int) -> None:

    category = get_category(cat_index)



    if category is None:

        await target.reply_text("Category not found.")

        return



    rows = []



    for index, lesson in enumerate(category["lessons"]):

        rows.append(

            [

                InlineKeyboardButton(

                    lesson["title"],

                    callback_data=(

                        f"study:lesson:{cat_index}:{index}"

                    ),

                )

            ]

        )



    rows.append(

        [

            InlineKeyboardButton(

                "⬅️ Back to Categories",

                callback_data="study:cats",

            )

        ]

    )



    await target.reply_text(

        f"📚 {category['title']}\n\n"

        f"{category['description']}\n\n"

        "Choose a lesson:",

        reply_markup=InlineKeyboardMarkup(rows),

    )





def _lesson_text(lesson: dict, language: str) -> str:

    if language != "english":

        return (

            "This lesson is currently available in English only."

        )



    lines = []

    lines.append(f"📖 {lesson['title']}")

    lines.append("")

    lines.append("Introduction:")

    lines.append(lesson["intro"])

    lines.append("")

    lines.append("Learning objectives:")



    for item in lesson["objectives"]:

        lines.append(f"- {item}")



    lines.append("")

    lines.append("Main Bible passages:")



    for ref in lesson["passages"]:

        lines.append(f"- {ref}")



    lines.append("")

    lines.append("Explanation:")

    lines.append(lesson["explanation"])

    lines.append("")

    lines.append("Key lessons:")



    for item in lesson["key_lessons"]:

        lines.append(f"- {item}")



    lines.append("")

    lines.append("Discussion questions:")



    for item in lesson["questions"]:

        lines.append(f"- {item}")



    lines.append("")

    lines.append("Practical applications:")



    for item in lesson["applications"]:

        lines.append(f"- {item}")



    lines.append("")

    lines.append("Summary:")

    lines.append(lesson["summary"])



    return "\n".join(lines)





async def show_study_lesson(

    target,

    cat_index: int,

    les_index: int,

    language: str = "english",

    edit: bool = False,

) -> None:

    lesson = get_lesson(cat_index, les_index)



    if lesson is None:

        text = "Lesson not found."

        markup = InlineKeyboardMarkup(

            [

                [

                    InlineKeyboardButton(

                        "⬅️ Back to Categories",

                        callback_data="study:cats",

                    )

                ]

            ]

        )



        if edit:

            await target.edit_message_text(text, reply_markup=markup)

        else:

            await target.reply_text(text, reply_markup=markup)

        return



    category = get_category(cat_index)

    lesson_count = len(category["lessons"])



    text = _lesson_text(lesson, language)



    navigation = []



    if les_index > 0:

        navigation.append(

            InlineKeyboardButton(

                "⬅️ Previous",

                callback_data=(

                    f"study:lesson:{cat_index}:{les_index - 1}"

                ),

            )

        )



    if les_index + 1 < lesson_count:

        navigation.append(

            InlineKeyboardButton(

                "Next ➡️",

                callback_data=(

                    f"study:lesson:{cat_index}:{les_index + 1}"

                ),

            )

        )



    rows = []



    if navigation:

        rows.append(navigation)



    rows.append(

        [

            InlineKeyboardButton(

                "⬅️ Back to Lessons",

                callback_data=f"study:cat:{cat_index}",

            )

        ]

    )

    rows.append(

        [

            InlineKeyboardButton(

                "⬅️ Back to Main Menu",

                callback_data="study:main",

            )

        ]

    )



    markup = InlineKeyboardMarkup(rows)



    # Split long text if needed.

    if len(text) <= 3800:

        if edit:

            await target.edit_message_text(

                text, reply_markup=markup

            )

        else:

            await target.reply_text(text, reply_markup=markup)

        return



    # Send in chunks.

    chunks = []

    current = ""



    for line in text.split("\n"):

        if len(current) + len(line) + 1 > 3800:

            chunks.append(current)

            current = line

        else:

            current = f"{current}\n{line}" if current else line



    if current:

        chunks.append(current)



    for index, chunk in enumerate(chunks):

        if index == len(chunks) - 1:

            await target.reply_text(chunk, reply_markup=markup)

        else:

            await target.reply_text(chunk)





async def show_history_categories(target) -> None:

    rows = []



    for index, category in enumerate(HISTORY_CATEGORIES):

        rows.append(

            [

                InlineKeyboardButton(

                    category["title"],

                    callback_data=f"history:cat:{index}",

                )

            ]

        )



    rows.append(

        [

            InlineKeyboardButton(

                "⬅️ Back to Main Menu",

                callback_data="history:main",

            )

        ]

    )



    await target.reply_text(

        "🏛️ Christian History\n\n"

        "Choose a category:",

        reply_markup=InlineKeyboardMarkup(rows),

    )





async def show_history_articles(target, cat_index: int) -> None:

    category = get_history_category(cat_index)



    if category is None:

        await target.reply_text("Category not found.")

        return



    rows = []



    for index, article in enumerate(category["articles"]):

        rows.append(

            [

                InlineKeyboardButton(

                    article["title"],

                    callback_data=(

                        f"history:article:{cat_index}:{index}"

                    ),

                )

            ]

        )



    rows.append(

        [

            InlineKeyboardButton(

                "⬅️ Back to Categories",

                callback_data="history:cats",

            )

        ]

    )



    await target.reply_text(

        f"🏛️ {category['title']}\n\n"

        f"{category['description']}\n\n"

        "Choose an article:",

        reply_markup=InlineKeyboardMarkup(rows),

    )





def _history_text(article: dict, language: str) -> str:

    if language != "english":

        return (

            "This article is currently available in English only."

        )



    lines = []

    lines.append(f"🏛️ {article['title']}")

    lines.append(f"Period: {article['period']}")

    lines.append("")

    lines.append("Introduction:")

    lines.append(article["intro"])

    lines.append("")

    lines.append("Historical background:")

    lines.append(article["background"])

    lines.append("")



    if article.get("people"):

        lines.append("Important people:")

        for person in article["people"]:

            lines.append(f"- {person}")

        lines.append("")



    if article.get("events"):

        lines.append("Major events:")

        for event in article["events"]:

            lines.append(f"- {event}")

        lines.append("")



    lines.append("Historical significance:")

    lines.append(article["significance"])

    lines.append("")

    lines.append("Key lessons:")



    for item in article["lessons"]:

        lines.append(f"- {item}")



    lines.append("")



    if article.get("references"):

        lines.append("Related Bible references:")

        for ref in article["references"]:

            lines.append(f"- {ref}")

        lines.append("")



    if article.get("sources"):

        lines.append("Sources and further reading:")

        for source in article["sources"]:

            lines.append(f"- {source}")



    return "\n".join(lines)





async def show_history_article(

    target,

    cat_index: int,

    art_index: int,

    language: str = "english",

    edit: bool = False,

) -> None:

    article = get_article(cat_index, art_index)



    if article is None:

        text = "Article not found."

        markup = InlineKeyboardMarkup(

            [

                [

                    InlineKeyboardButton(

                        "⬅️ Back to Categories",

                        callback_data="history:cats",

                    )

                ]

            ]

        )



        if edit:

            await target.edit_message_text(text, reply_markup=markup)

        else:

            await target.reply_text(text, reply_markup=markup)

        return



    category = get_history_category(cat_index)

    article_count = len(category["articles"])



    text = _history_text(article, language)



    navigation = []



    if art_index > 0:

        navigation.append(

            InlineKeyboardButton(

                "⬅️ Previous",

                callback_data=(

                    f"history:article:{cat_index}:{art_index - 1}"

                ),

            )

        )



    if art_index + 1 < article_count:

        navigation.append(

            InlineKeyboardButton(

                "Next ➡️",

                callback_data=(

                    f"history:article:{cat_index}:{art_index + 1}"

                ),

            )

        )



    rows = []



    if navigation:

        rows.append(navigation)



    rows.append(

        [

            InlineKeyboardButton(

                "⬅️ Back to Articles",

                callback_data=f"history:cat:{cat_index}",

            )

        ]

    )

    rows.append(

        [

            InlineKeyboardButton(

                "⬅️ Back to Main Menu",

                callback_data="history:main",

            )

        ]

    )



    markup = InlineKeyboardMarkup(rows)



    if len(text) <= 3800:

        if edit:

            await target.edit_message_text(

                text, reply_markup=markup

            )

        else:

            await target.reply_text(text, reply_markup=markup)

        return



    chunks = []

    current = ""



    for line in text.split("\n"):

        if len(current) + len(line) + 1 > 3800:

            chunks.append(current)

            current = line

        else:

            current = f"{current}\n{line}" if current else line



    if current:

        chunks.append(current)



    for index, chunk in enumerate(chunks):

        if index == len(chunks) - 1:

            await target.reply_text(chunk, reply_markup=markup)

        else:

            await target.reply_text(chunk)





async def show_settings(target, user_id: int, edit: bool = False) -> None:

    prefs = get_preferences(user_id)



    bible_language = prefs.get("bible_language") or "Not set"

    daily_enabled = "Enabled" if prefs.get(

        "daily_verse_enabled", True

    ) else "Disabled"

    daily_language = prefs.get(

        "daily_verse_language"

    ) or "Not set"



    text = (

        "⚙️ Settings\n\n"

        f"Preferred Bible language: {bible_language}\n"

        f"Daily verse: {daily_enabled}\n"

        f"Daily verse language: {daily_language}\n\n"

        "Choose an option:"

    )



    rows = []

    rows.append(

        [

            InlineKeyboardButton(

                "🇬🇧 English Bible",

                callback_data="prefs:bible:english",

            ),

            InlineKeyboardButton(

                "🇪🇹 Amharic Bible",

                callback_data="prefs:bible:amharic",

            ),

        ]

    )



    if prefs.get("daily_verse_enabled", True):

        rows.append(

            [

                InlineKeyboardButton(

                    "Disable Daily Verse",

                    callback_data="prefs:daily:disable",

                )

            ]

        )

    else:

        rows.append(

            [

                InlineKeyboardButton(

                    "Enable Daily Verse",

                    callback_data="prefs:daily:enable",

                )

            ]

        )



    rows.append(

        [

            InlineKeyboardButton(

                "🇬🇧 Daily Verse English",

                callback_data="prefs:dailylang:english",

            ),

            InlineKeyboardButton(

                "🇪🇹 Daily Verse Amharic",

                callback_data="prefs:dailylang:amharic",

            ),

        ]

    )

    rows.append(

        [

            InlineKeyboardButton(

                "⬅️ Back to Main Menu",

                callback_data="prefs:main",

            )

        ]

    )



    markup = InlineKeyboardMarkup(rows)



    if edit:

        await target.edit_message_text(text, reply_markup=markup)

    else:

        await target.reply_text(text, reply_markup=markup)





async def show_reading_progress(target, user_id: int) -> None:
    stats = get_stats(user_id)

    text = (
        "📊 Reading Progress\n\n"
        f"Completed: {stats['total_completed']} / "
        f"{stats['total_chapters']} chapters\n"
        f"Percentage: {stats['percentage']:.1f}%\n\n"
        f"Old Testament: {stats['ot_completed']} / "
        f"{stats['ot_total']}\n"
        f"New Testament: {stats['nt_completed']} / "
        f"{stats['nt_total']}\n\n"
        "Choose an option:"
    )

    rows = [
        [
            InlineKeyboardButton(
                "📋 Completed Chapters",
                callback_data="progress:completed:0",
            )
        ],
        [
            InlineKeyboardButton(
                "⬅️ Back to Main Menu",
                callback_data="progress:main",
            )
        ],
    ]

    await target.reply_text(
        text, reply_markup=InlineKeyboardMarkup(rows)
    )


COMPLETED_PAGE_SIZE = 8


async def show_completed_chapters(
    target,
    user_id: int,
    page: int,
    edit: bool = False,
) -> None:
    completed = get_completed(user_id)

    if not completed:
        text = "No chapters marked as read yet."
        markup = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        "⬅️ Back to Progress",
                        callback_data="progress:view",
                    )
                ]
            ]
        )

        if edit:
            await target.edit_message_text(text, reply_markup=markup)
        else:
            await target.reply_text(text, reply_markup=markup)
        return

    total = len(completed)
    page_count = (total - 1) // COMPLETED_PAGE_SIZE
    page = max(0, min(page, page_count))

    start = page * COMPLETED_PAGE_SIZE
    end = min(start + COMPLETED_PAGE_SIZE, total)

    lines = [
        f"📋 Completed Chapters ({start + 1}-{end} of {total})",
        "",
    ]

    rows = []

    for index in range(start, end):
        item = completed[index]
        name = book_name(
            item.get("lang", "en"),
            item.get("testament", "old"),
            item.get("book_index", 0),
        )
        chapter = item.get("chapter")
        lines.append(f"{index + 1}. {name} {chapter}")
        rows.append(
            [
                InlineKeyboardButton(
                    f"❌ Remove {name} {chapter}",
                    callback_data=f"progress:remove:{index}",
                )
            ]
        )

    text = "\n".join(lines)

    navigation = []

    if page > 0:
        navigation.append(
            InlineKeyboardButton(
                "⬅️ Prev",
                callback_data=f"progress:completed:{page - 1}",
            )
        )

    if end < total:
        navigation.append(
            InlineKeyboardButton(
                "Next ➡️",
                callback_data=f"progress:completed:{page + 1}",
            )
        )

    if navigation:
        rows.append(navigation)

    rows.append(
        [
            InlineKeyboardButton(
                "⬅️ Back to Progress",
                callback_data="progress:view",
            )
        ]
    )

    markup = InlineKeyboardMarkup(rows)

    if edit:
        await target.edit_message_text(
            text, reply_markup=markup
        )
    else:
        await target.reply_text(text, reply_markup=markup)


async def handle_callback(

    update: Update,

    context: ContextTypes.DEFAULT_TYPE,

) -> None:

    query = update.callback_query



    if query is None or query.data is None:

        return



    await query.answer()



    data = query.data

    # READING PROGRESS

    if data == "progress:view":
        user_id = update.effective_user.id
        await show_reading_progress(query.message, user_id)
        return

    if data.startswith("progress:completed:"):
        page = int(data.split(":")[-1])
        user_id = update.effective_user.id
        await show_completed_chapters(
            query.message, user_id, page, edit=True
        )
        return

    if data.startswith("progress:remove:"):
        index = int(data.split(":")[-1])
        user_id = update.effective_user.id
        remove_chapter(user_id, index)
        await show_completed_chapters(
            query.message, user_id, 0, edit=True
        )
        return

    if data.startswith("progress:mark:"):
        parts = data.split(":")
        # progress:mark:lang:testament:book_index:chapter
        lang = parts[2]
        testament = parts[3]
        book_index = int(parts[4])
        chapter = int(parts[5])
        user_id = update.effective_user.id

        added = mark_chapter(
            user_id, lang, testament, book_index, chapter
        )

        if added:
            await query.answer("Marked as read.")
        else:
            await query.answer("Already marked.")
        return

    if data == "progress:main":
        await query.message.reply_text(
            "Welcome back to the main menu!",
            reply_markup=main_keyboard(),
        )
        return

    # USER PREFERENCES



    if data.startswith("prefs:"):

        user_id = update.effective_user.id



        if data == "prefs:bible:english":

            set_preference(user_id, "bible_language", "english")

            await show_settings(query.message, user_id, edit=True)

            return



        if data == "prefs:bible:amharic":

            set_preference(user_id, "bible_language", "amharic")

            await show_settings(query.message, user_id, edit=True)

            return



        if data == "prefs:daily:enable":

            set_preference(user_id, "daily_verse_enabled", True)

            await show_settings(query.message, user_id, edit=True)

            return



        if data == "prefs:daily:disable":

            set_preference(user_id, "daily_verse_enabled", False)

            await show_settings(query.message, user_id, edit=True)

            return



        if data == "prefs:dailylang:english":

            set_preference(

                user_id, "daily_verse_language", "english"

            )

            await show_settings(query.message, user_id, edit=True)

            return



        if data == "prefs:dailylang:amharic":

            set_preference(

                user_id, "daily_verse_language", "amharic"

            )

            await show_settings(query.message, user_id, edit=True)

            return



        if data == "prefs:main":

            await query.message.reply_text(

                "Welcome back to the main menu!",

                reply_markup=main_keyboard(),

            )

            return



    # BIBLE STUDY GUIDES



    if data == "study:lang:english":

        context.user_data["study_language"] = "english"

        await show_study_categories(query.message)

        return



    if data == "study:lang:amharic":

        context.user_data["study_language"] = "amharic"

        await show_study_categories(query.message)

        return



    if data == "study:cats":

        await show_study_categories(query.message)

        return



    if data == "study:main":

        await query.message.reply_text(

            "Welcome back to the main menu!",

            reply_markup=main_keyboard(),

        )

        return



    if data.startswith("study:cat:"):

        cat_index = int(data.split(":")[-1])

        await show_study_lessons(query.message, cat_index)

        return



    if data.startswith("study:lesson:"):

        _, _, cat_text, les_text = data.split(":")

        cat_index = int(cat_text)

        les_index = int(les_text)

        language = context.user_data.get(

            "study_language", "english"

        )

        await show_study_lesson(

            query.message,

            cat_index,

            les_index,

            language,

            edit=False,

        )

        return



    # CHRISTIAN HISTORY



    if data == "history:lang:english":

        context.user_data["history_language"] = "english"

        await show_history_categories(query.message)

        return



    if data == "history:lang:amharic":

        context.user_data["history_language"] = "amharic"

        await show_history_categories(query.message)

        return



    if data == "history:cats":

        await show_history_categories(query.message)

        return



    if data == "history:main":

        await query.message.reply_text(

            "Welcome back to the main menu!",

            reply_markup=main_keyboard(),

        )

        return



    if data.startswith("history:cat:"):

        cat_index = int(data.split(":")[-1])

        await show_history_articles(query.message, cat_index)

        return



    if data.startswith("history:article:"):

        _, _, cat_text, art_text = data.split(":")

        cat_index = int(cat_text)

        art_index = int(art_text)

        language = context.user_data.get(

            "history_language", "english"

        )

        await show_history_article(

            query.message,

            cat_index,

            art_index,

            language,

            edit=False,

        )

        return



    # BIBLE SEARCH



    if data == "search:lang:english":

        context.user_data["awaiting_search"] = True

        context.user_data["search_language"] = "english"



        await query.edit_message_text(

            "🔎 Bible Search — English (KJV)\n\n"

            "Type a word or phrase to search.\n\n"

            "Examples:\n"

            "Faith\n"

            "Love\n"

            "Jesus Christ\n"

            "The Lord is my shepherd",

            reply_markup=InlineKeyboardMarkup([

                [

                    InlineKeyboardButton(

                        "⬅️ Back to Main Menu",

                        callback_data="search:main",

                    )

                ]

            ]),

        )

        return



    if data == "search:lang:amharic":

        context.user_data["awaiting_search"] = True

        context.user_data["search_language"] = "amharic"



        await query.edit_message_text(

            "🔎 Bible Search — Amharic\n\n"

            "Type a word or phrase to search.\n\n"

            "ምሳሌዎች / Examples:\n"

            "ፍቅር\n"

            "እምነት",

            reply_markup=InlineKeyboardMarkup([

                [

                    InlineKeyboardButton(

                        "⬅️ Back to Main Menu",

                        callback_data="search:main",

                    )

                ]

            ]),

        )

        return



    if data.startswith("search:page:"):

        page = int(data.split(":")[-1])

        await send_search_page(

            query.message,

            context,

            page,

            edit=True,

        )

        return



    if data == "search:again":

        language = context.user_data.get(

            "search_language", "english"

        )

        context.user_data["awaiting_search"] = True



        if language == "amharic":

            prompt = (

                "🔎 Bible Search — Amharic\n\n"

                "Type a word or phrase to search."

            )

        else:

            prompt = (

                "🔎 Bible Search — English (KJV)\n\n"

                "Type a word or phrase to search."

            )



        await query.edit_message_text(

            prompt,

            reply_markup=InlineKeyboardMarkup([

                [

                    InlineKeyboardButton(

                        "⬅️ Back to Main Menu",

                        callback_data="search:main",

                    )

                ]

            ]),

        )

        return



    if data == "search:main":

        context.user_data.pop("awaiting_search", None)

        context.user_data.pop("search_results", None)

        context.user_data.pop("search_query", None)

        context.user_data.pop("search_page", None)



        await query.message.reply_text(

            "Welcome back to the main menu!",

            reply_markup=main_keyboard(),

        )

        return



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
        context.user_data.pop("awaiting_search", None)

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

        user_id = update.effective_user.id

        prefs = get_preferences(user_id)

        language = prefs.get("bible_language")



        if language in ("english", "amharic"):

            context.user_data["awaiting_search"] = True

            context.user_data["search_language"] = language



            await update.message.reply_text(

                "🔎 Bible Search\n\n"

                "Type a word or phrase to search.",

                reply_markup=InlineKeyboardMarkup([

                    [

                        InlineKeyboardButton(

                            "⬅️ Back to Main Menu",

                            callback_data="search:main",

                        )

                    ]

                ]),

            )

            return



        await update.message.reply_text(

            "🔎 Bible Search\n\n"

            "Choose a language to search:",

            reply_markup=InlineKeyboardMarkup([

                [

                    InlineKeyboardButton(

                        "🇬🇧 English (KJV)",

                        callback_data="search:lang:english",

                    )

                ],

                [

                    InlineKeyboardButton(

                        "🇪🇹 Amharic",

                        callback_data="search:lang:amharic",

                    )

                ],

            ]),

        )

        return



    if message == "📚 Study Guides":

        await update.message.reply_text(

            "📚 Bible Study Guides\n\n"

            "Choose a language:",

            reply_markup=InlineKeyboardMarkup([

                [

                    InlineKeyboardButton(

                        "🇬🇧 English",

                        callback_data="study:lang:english",

                    )

                ],

                [

                    InlineKeyboardButton(

                        "🇪🇹 Amharic",

                        callback_data="study:lang:amharic",

                    )

                ],

            ]),

        )

        return



    if message == "🏛️ Christian History":

        await update.message.reply_text(

            "🏛️ Christian History\n\n"

            "Choose a language:",

            reply_markup=InlineKeyboardMarkup([

                [

                    InlineKeyboardButton(

                        "🇬🇧 English",

                        callback_data="history:lang:english",

                    )

                ],

                [

                    InlineKeyboardButton(

                        "🇪🇹 Amharic",

                        callback_data="history:lang:amharic",

                    )

                ],

            ]),

        )

        return



    if message == "✨ Daily Verse":

        user_id = update.effective_user.id

        prefs = get_preferences(user_id)



        if not prefs.get("daily_verse_enabled", True):

            await update.message.reply_text(

                "Daily verse is disabled in Settings."

            )

            return



        language = prefs.get("daily_verse_language")



        if language in ("english", "amharic"):

            await send_daily_verse(update.message, language)

            return



        await show_daily_verse(update.message)

        return

    if message == "📊 Reading Progress":

        user_id = update.effective_user.id

        await show_reading_progress(update.message, user_id)

        return



    if message == "🔖 My Bookmarks":

        await update.message.reply_text(

            "Your saved verses will appear here."

        )

        return



    if message == "⚙️ Settings":

        user_id = update.effective_user.id

        await show_settings(update.message, user_id)

        return



    if message == "ℹ️ Help":

        await help_command(update, context)

        return



    if context.user_data.get("awaiting_search"):

        language = context.user_data.get(

            "search_language", "english"

        )

        query = message.strip()



        if not query:

            await update.message.reply_text(

                "Please enter a word or phrase to search."

            )

            return



        if len(query) > 80:

            await update.message.reply_text(

                "Search term is too long. "

                "Please use 80 characters or fewer."

            )

            return



        if language == "amharic":
            try:
                results = search_amharic(query)
            except (OSError, ValueError, ET.ParseError):
                await update.message.reply_text(
                    "Search is temporarily unavailable. "
                    "Please try again later."
                )
                return
        else:
            results = search_kjv(query)



        context.user_data["search_results"] = results

        context.user_data["search_query"] = query

        context.user_data["search_page"] = 0

        context.user_data.pop("awaiting_search", None)



        await send_search_page(update.message, context, 0)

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

    reference = get_daily_verse()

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

        result = get_amharic_daily_reference(reference)



        if result is None:

            await message.reply_text(

                "የዛሬን ጥቅስ ማግኘት አልተቻለም።"

            )

            return



        amharic_reference, parsed = result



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



def main() -> None:
    if not BOT_TOKEN:
        raise ValueError(
            "BOT_TOKEN is missing from your .env file."
        )

    logger.info("Starting Bible Companion...")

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
    logger.info("Bible Companion is running.")

    app.run_polling()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("Bible Companion stopped by user.")
    except Exception:
        logger.exception("Bible Companion stopped unexpectedly.")
        raise

