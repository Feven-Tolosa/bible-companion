
from functools import lru_cache
from pathlib import Path
import xml.etree.ElementTree as ET


BIBLE_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "amharic_bible.xml"
)


@lru_cache(maxsize=1)
def load_bible() -> ET.Element:
    if not BIBLE_FILE.exists():
        raise FileNotFoundError(
            f"Amharic Bible file not found: {BIBLE_FILE}"
        )

    tree = ET.parse(BIBLE_FILE)
    root = tree.getroot()

    old_testament = root.find("./testament[@name='Old']")
    new_testament = root.find("./testament[@name='New']")

    if old_testament is None or new_testament is None:
        raise ValueError("Invalid Amharic Bible structure.")

    if len(old_testament.findall("book")) != 39:
        raise ValueError("Expected 39 Old Testament books.")

    if len(new_testament.findall("book")) != 27:
        raise ValueError("Expected 27 New Testament books.")

    return root


def get_amharic_chapter(
    testament: str,
    book_index: int,
    chapter_number: int,
    verse_start: int | None = None,
    verse_end: int | None = None,
) -> list[tuple[int, str]]:
    testament_names = {
        "old": "Old",
        "new": "New",
    }

    testament_name = testament_names.get(testament)

    if testament_name is None:
        raise ValueError("Invalid testament.")

    root = load_bible()

    testament_element = root.find(
        f"./testament[@name='{testament_name}']"
    )

    if testament_element is None:
        raise ValueError("Testament not found.")

    books = testament_element.findall("book")

    if not 0 <= book_index < len(books):
        raise ValueError("Invalid book selection.")

    book = books[book_index]

    chapter = book.find(
        f"./chapter[@number='{chapter_number}']"
    )

    if chapter is None:
        raise ValueError("Chapter not found.")

    verses: list[tuple[int, str]] = []

    for verse in chapter.findall("verse"):
        number = verse.get("number")
        text = verse.text

        if number is None or text is None:
            continue

        verse_number = int(number)

        if verse_start is not None and verse_number < verse_start:
            continue

        if verse_end is not None and verse_number > verse_end:
            continue

        verses.append((verse_number, text.strip()))

    if not verses:
        raise ValueError("This chapter has no available verses.")

    return verses
