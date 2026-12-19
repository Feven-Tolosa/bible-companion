
from datetime import date

from services.bible_reference import (
    AMHARIC_BOOK_NAMES,
    BibleReference,
    parse_reference,
)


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


def get_daily_verse() -> str:
    """Return the Bible reference selected for today."""

    index = date.today().toordinal() % len(DAILY_VERSES)
    return DAILY_VERSES[index]


def get_amharic_daily_reference(
    reference: str,
) -> tuple[str, BibleReference] | None:
    """Convert an English Bible reference into its Amharic book name."""

    parsed = parse_reference(reference)

    if parsed is None:
        return None

    book_index = parsed.book_index

    if parsed.testament == "new":
        book_index += 39

    amharic_reference = (
        f"{AMHARIC_BOOK_NAMES[book_index]} {parsed.chapter}"
    )

    if parsed.verse_start is not None:
        amharic_reference += f":{parsed.verse_start}"

        if parsed.verse_end != parsed.verse_start:
            amharic_reference += f"-{parsed.verse_end}"

    return amharic_reference, parsed
