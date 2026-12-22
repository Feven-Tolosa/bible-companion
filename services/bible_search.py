import html
import re
from functools import lru_cache
from pathlib import Path

from services.amharic_bible import load_bible
from services.bible_reference import AMHARIC_BOOK_NAMES


KJV_FILE = (
    Path(__file__).resolve().parent.parent / "data" / "kjv.txt"
)

MAX_RESULTS = 50


@lru_cache(maxsize=1)
def load_kjv_verses() -> list[dict]:
    """Load all KJV verses from the bundled text file."""
    verses: list[dict] = []

    if not KJV_FILE.exists():
        return verses

    with KJV_FILE.open(encoding="utf-8") as file:
        for line in file:
            line = line.rstrip("\n")

            match = re.match(
                r"^(.+?) (\d+):(\d+) (.*)$",
                line,
            )

            if match is None:
                continue

            book, chapter, verse, text = match.groups()

            verses.append(
                {
                    "reference": f"{book} {chapter}:{verse}",
                    "book": book,
                    "chapter": int(chapter),
                    "verse": int(verse),
                    "text": text,
                }
            )

    return verses


def _words(query: str) -> list[str]:
    return [word for word in query.split() if word]


def _matches(verse_text: str, query: str) -> bool:
    normalized = " ".join(query.split()).strip()

    if not normalized:
        return False

    if re.search(re.escape(normalized), verse_text, re.IGNORECASE):
        return True

    words = _words(normalized)

    if len(words) <= 1:
        return False

    lowered = verse_text.casefold()

    return all(word.casefold() in lowered for word in words)


def search_kjv(query: str) -> list[dict]:
    """Return KJV verses whose text contains the query."""
    normalized = " ".join(query.split()).strip()

    if not normalized:
        return []

    if len(normalized) > 80:
        normalized = normalized[:80]

    results: list[dict] = []

    for verse in load_kjv_verses():
        if _matches(verse["text"], normalized):
            results.append(verse)

            if len(results) >= MAX_RESULTS:
                break

    return results


@lru_cache(maxsize=1)
def load_amharic_verses() -> list[dict]:
    """Load all Amharic verses from the bundled XML file."""
    verses: list[dict] = []
    root = load_bible()

    testament_map = {"Old": 0, "New": 39}

    for testament_name, offset in testament_map.items():
        testament_element = root.find(
            f"./testament[@name='{testament_name}']"
        )

        if testament_element is None:
            continue

        for book_index, book in enumerate(
            testament_element.findall("book")
        ):
            global_index = offset + book_index
            book_name = AMHARIC_BOOK_NAMES[global_index]

            for chapter in book.findall("chapter"):
                chapter_number = int(chapter.get("number", "0"))

                for verse in chapter.findall("verse"):
                    number = verse.get("number")
                    text = verse.text

                    if number is None or text is None:
                        continue

                    verses.append(
                        {
                            "reference": (
                                f"{book_name} {chapter_number}:{number}"
                            ),
                            "book": book_name,
                            "chapter": chapter_number,
                            "verse": int(number),
                            "text": text.strip(),
                        }
                    )

    return verses


def search_amharic(query: str) -> list[dict]:
    """Return Amharic verses whose text contains the query."""
    normalized = " ".join(query.split()).strip()

    if not normalized:
        return []

    if len(normalized) > 80:
        normalized = normalized[:80]

    results: list[dict] = []

    for verse in load_amharic_verses():
        if _matches(verse["text"], normalized):
            results.append(verse)

            if len(results) >= MAX_RESULTS:
                break

    return results


def highlight(text: str, query: str) -> str:
    """Escape HTML and bold the matching query text."""
    safe_text = html.escape(text)
    normalized = " ".join(query.split()).strip()

    if not normalized:
        return safe_text

    # Try exact phrase first.
    pattern = re.compile(re.escape(normalized), re.IGNORECASE)

    if pattern.search(text):
        def replace(match: re.Match) -> str:
            return f"<b>{html.escape(match.group(0))}</b>"

        return pattern.sub(replace, safe_text)

    # Fall back to highlighting each word.
    words = _words(normalized)

    if len(words) <= 1:
        return safe_text

    word_pattern = re.compile(
        "|".join(re.escape(word) for word in words),
        re.IGNORECASE,
    )

    def replace_word(match: re.Match) -> str:
        return f"<b>{html.escape(match.group(0))}</b>"

    return word_pattern.sub(replace_word, safe_text)