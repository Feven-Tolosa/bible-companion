import re
import unicodedata
from dataclasses import dataclass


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

AMHARIC_BOOK_NAMES = [
    "ኦሪት ዘፍጥረት",
    "ኦሪት ዘውጻት",
    "ኦሪት ዘሌዋውያን",
    "ኦሪት ዘኍልቍ",
    "ኦሪት ዘዳግም",
    "ኢያሱ",
    "መሳፍንት",
    "ሩት",
    "1 ሳሙኤል",
    "2 ሳሙኤል",
    "1 ነገሥት",
    "2 ነገሥት",
    "1 ዜና መዋዕለ",
    "2 ዜና መዋዕለ",
    "ዕዝራ",
    "ነሐምያ",
    "አስቴር",
    "ኢዮብ",
    "መዝሙር",
    "ምሳሌ",
    "መክብብ",
    "መዝሙረ መዝሙር",
    "ኢሳይያስ",
    "ኤርምያስ",
    "ላይ ውርጅብና",
    "ሕዝቅኤል",
    "ዳንኤል",
    "ሆሴዕ",
    "ዮኤል",
    "አሞስ",
    "ዐብድያስ",
    "ዮናስ",
    "ሚክያስ",
    "ናሆም",
    "ሐባቋቁም",
    "ሶፍኒያስ",
    "ሐጌ",
    "ዘካርያስ",
    "ሚልክያስ",
    "ማቴዎስ",
    "ማርቆስ",
    "ሉቃስ",
    "ዮሐንስ",
    "የሐዋርያት ሥራ",
    "ሮማውያን",
    "1 ቆሮንቶስ",
    "2 ቆሮንቶስ",
    "ገላትያውያን",
    "ኤፌሶን",
    "ፊልጲያውያን",
    "ቆሎሴውያን",
    "1 ቴስሎንቄውያን",
    "2 ቴስሎንቄውያን",
    "1 ጢሞቴዎስ",
    "2 ጢሞቴዎስ",
    "ጢተስ",
    "ፍሌሞን",
    "ዕብራውያን",
    "ያዕቆብ",
    "1 ጴጥሮስ",
    "2 ጴጥሮስ",
    "1 ዮሐንስ",
    "2 ዮሐንስ",
    "3 ዮሐንስ",
    "ይሁዳ",
    "ራእይ",
]

ENGLISH_ALIASES = {
    "gen": "Genesis",
    "ex": "Exodus",
    "lev": "Leviticus",
    "num": "Numbers",
    "deut": "Deuteronomy",
    "josh": "Joshua",
    "judg": "Judges",
    "ps": "Psalms",
    "psalm": "Psalms",
    "prov": "Proverbs",
    "ecc": "Ecclesiastes",
    "song": "Song of Solomon",
    "isa": "Isaiah",
    "jer": "Jeremiah",
    "lam": "Lamentations",
    "ezek": "Ezekiel",
    "dan": "Daniel",
    "hos": "Hosea",
    "obad": "Obadiah",
    "mic": "Micah",
    "nah": "Nahum",
    "hab": "Habakkuk",
    "zeph": "Zephaniah",
    "hag": "Haggai",
    "zech": "Zechariah",
    "mal": "Malachi",
    "mt": "Matthew",
    "matt": "Matthew",
    "mk": "Mark",
    "lk": "Luke",
    "jn": "John",
    "jhn": "John",
    "rom": "Romans",
    "1cor": "1 Corinthians",
    "2cor": "2 Corinthians",
    "gal": "Galatians",
    "eph": "Ephesians",
    "phil": "Philippians",
    "col": "Colossians",
    "1thess": "1 Thessalonians",
    "2thess": "2 Thessalonians",
    "1tim": "1 Timothy",
    "2tim": "2 Timothy",
    "philem": "Philemon",
    "heb": "Hebrews",
    "jas": "James",
    "1pet": "1 Peter",
    "2pet": "2 Peter",
    "1jn": "1 John",
    "2jn": "2 John",
    "3jn": "3 John",
    "rev": "Revelation",
}

AMHARIC_ALIASES = {
    "ዘፍጥረት": "Genesis",
    "ዘጥቅዓት": "Genesis",
    "ዘውጻት": "Exodus",
    "ዘውጸአት": "Exodus",
    "ዘሌዋውያን": "Leviticus",
    "ዘኍልቍ": "Numbers",
    "ዘዳግም": "Deuteronomy",
    "መዝሙራት": "Psalms",
    "የሰሎሞንመዝሙር": "Song of Solomon",
    "የኤርምያስላይውርጅብና": "Lamentations",
    "ሥራየሐዋርያት": "Acts",
    "የዮሐንስራእይ": "Revelation",
}

ETHIOPIC_VALUES = {
    "፩": 1,
    "፪": 2,
    "፫": 3,
    "፬": 4,
    "፭": 5,
    "፮": 6,
    "፯": 7,
    "፰": 8,
    "፱": 9,
    "፲": 10,
    "፳": 20,
    "፴": 30,
    "፵": 40,
    "፶": 50,
    "፷": 60,
    "፸": 70,
    "፹": 80,
    "፺": 90,
    "፻": 100,
}

REFERENCE_PATTERN = re.compile(
    r"^(?P<book>.+?)\s+(?P<chapter>[0-9፩-፻]+)"
    r"(?:\s*[:.]\s*(?P<verse>[0-9፩-፻]+)"
    r"(?:\s*[-–]\s*(?P<end>[0-9፩-፻]+))?)?$"
)


@dataclass(frozen=True)
class BibleReference:
    book: str
    testament: str
    book_index: int
    chapter: int
    verse_start: int | None
    verse_end: int | None


def _ethiopic_to_int(value: str) -> int | None:
    total = 0

    for char in value:
        digit = ETHIOPIC_VALUES.get(char)

        if digit is None:
            return None

        total += digit

    return total or None


def _to_int(value: str | None) -> int | None:
    if value is None:
        return None

    if all(char in ETHIOPIC_VALUES for char in value):
        return _ethiopic_to_int(value)

    if value.isascii() and value.isdigit():
        return int(value)

    return None


def _normalize_book(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).strip().casefold()
    value = re.sub(r"[\s\-\.,፡:]", "", value)

    match = re.match(r"([፩-፻]+)(.+)", value)

    if match and match.group(2):
        number = _ethiopic_to_int(match.group(1))

        if number is not None:
            value = f"{number}{match.group(2)}"

    return value


ALL_BOOKS = list(OLD_TESTAMENT) + list(NEW_TESTAMENT)

if len(AMHARIC_BOOK_NAMES) != len(ALL_BOOKS):
    raise ValueError("Amharic book list does not match English book list.")

BOOK_INDEX = {}

for position, name in enumerate(ALL_BOOKS):
    testament = "old" if position < len(OLD_TESTAMENT) else "new"
    book_index = (
        position
        if testament == "old"
        else position - len(OLD_TESTAMENT)
    )

    BOOK_INDEX[_normalize_book(name)] = (testament, book_index)
    BOOK_INDEX[_normalize_book(AMHARIC_BOOK_NAMES[position])] = (
        testament,
        book_index,
    )

for alias, name in ENGLISH_ALIASES.items():
    BOOK_INDEX[_normalize_book(alias)] = BOOK_INDEX[
        _normalize_book(name)
    ]

for alias, name in AMHARIC_ALIASES.items():
    BOOK_INDEX[_normalize_book(alias)] = BOOK_INDEX[
        _normalize_book(name)
    ]


def parse_reference(text: str) -> BibleReference | None:
    normalized = unicodedata.normalize("NFKC", text).strip()
    normalized = normalized.replace("፡", ":").replace("–", "-")

    match = REFERENCE_PATTERN.match(normalized)

    if match is None:
        return None

    located = BOOK_INDEX.get(_normalize_book(match.group("book")))

    if located is None:
        return None

    testament, book_index = located
    chapter = _to_int(match.group("chapter"))
    verse_start = _to_int(match.group("verse"))
    verse_end = _to_int(match.group("end")) or verse_start

    chapter_count = TESTAMENTS[testament][
        list(TESTAMENTS[testament])[book_index]
    ]

    if chapter is None or not 1 <= chapter <= chapter_count:
        return None

    if verse_start is not None and (
        verse_start < 1 or verse_end < verse_start
    ):
        return None

    canonical_book = list(TESTAMENTS[testament])[book_index]

    return BibleReference(
        book=canonical_book,
        testament=testament,
        book_index=book_index,
        chapter=chapter,
        verse_start=verse_start,
        verse_end=verse_end,
    )
