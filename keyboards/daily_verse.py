
from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def daily_verse_keyboard() -> InlineKeyboardMarkup:
    """Keyboard for selecting the Daily Verse language."""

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
