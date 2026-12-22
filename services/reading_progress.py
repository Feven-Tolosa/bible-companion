import json
from pathlib import Path

from services.bible_reference import TESTAMENTS, AMHARIC_BOOK_NAMES

PREFS_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "reading_progress.json"
)

TOTAL_OT_CHAPTERS = sum(TESTAMENTS["old"].values())
TOTAL_NT_CHAPTERS = sum(TESTAMENTS["new"].values())
TOTAL_CHAPTERS = TOTAL_OT_CHAPTERS + TOTAL_NT_CHAPTERS


def _load_all() -> dict:
    if not PREFS_FILE.exists():
        return {}

    try:
        with PREFS_FILE.open(encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, ValueError):
        return {}

    if not isinstance(data, dict):
        return {}

    return data


def _save_all(data: dict) -> None:
    PREFS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with PREFS_FILE.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def _user_list(user_id: int) -> list:
    all_data = _load_all()
    user_data = all_data.get(str(user_id), {})

    if not isinstance(user_data, dict):
        user_data = {}

    completed = user_data.get("completed", [])

    if not isinstance(completed, list):
        completed = []

    return completed


def get_completed(user_id: int) -> list:
    return list(_user_list(user_id))


def _entry_key(entry: dict) -> tuple:
    return (
        entry.get("lang"),
        entry.get("testament"),
        entry.get("book_index"),
        entry.get("chapter"),
    )


def mark_chapter(
    user_id: int,
    lang: str,
    testament: str,
    book_index: int,
    chapter: int,
) -> bool:
    all_data = _load_all()
    user_data = all_data.get(str(user_id), {})

    if not isinstance(user_data, dict):
        user_data = {}

    completed = user_data.get("completed", [])

    if not isinstance(completed, list):
        completed = []

    new_entry = {
        "lang": lang,
        "testament": testament,
        "book_index": book_index,
        "chapter": chapter,
    }

    new_key = (
        new_entry.get("testament"),
        new_entry.get("book_index"),
        new_entry.get("chapter"),
    )

    if new_key in {
        (
            item.get("testament"),
            item.get("book_index"),
            item.get("chapter"),
        )
        for item in completed
        if isinstance(item, dict)
    }:
        return False

    completed.append(new_entry)
    user_data["completed"] = completed
    all_data[str(user_id)] = user_data

    _save_all(all_data)

    return True


def remove_chapter(user_id: int, index: int) -> bool:
    all_data = _load_all()
    user_data = all_data.get(str(user_id), {})

    if not isinstance(user_data, dict):
        return False

    completed = user_data.get("completed", [])

    if not isinstance(completed, list):
        return False

    if index < 0 or index >= len(completed):
        return False

    del completed[index]
    user_data["completed"] = completed
    all_data[str(user_id)] = user_data

    _save_all(all_data)

    return True


def book_name(lang: str, testament: str, book_index: int) -> str:
    if lang == "am":
        global_index = book_index + (
            0 if testament == "old" else 39
        )
        if 0 <= global_index < len(AMHARIC_BOOK_NAMES):
            return AMHARIC_BOOK_NAMES[global_index]

    books = list(TESTAMENTS[testament])
    if 0 <= book_index < len(books):
        return books[book_index]

    return "Unknown"


def get_stats(user_id: int) -> dict:
    completed = _user_list(user_id)

    unique = {
        (
            item.get("testament"),
            item.get("book_index"),
            item.get("chapter"),
        )
        for item in completed
        if isinstance(item, dict)
    }

    ot_completed = sum(
        1 for key in unique if key[0] == "old"
    )
    nt_completed = sum(
        1 for key in unique if key[0] == "new"
    )
    total_completed = len(unique)

    percentage = 0.0

    if TOTAL_CHAPTERS:
        percentage = (total_completed / TOTAL_CHAPTERS) * 100

    per_book = {}

    for (testament, book_index, chapter) in unique:
        key = (testament, book_index)
        per_book[key] = per_book.get(key, 0) + 1

    return {
        "total_completed": total_completed,
        "total_chapters": TOTAL_CHAPTERS,
        "ot_completed": ot_completed,
        "nt_completed": nt_completed,
        "ot_total": TOTAL_OT_CHAPTERS,
        "nt_total": TOTAL_NT_CHAPTERS,
        "percentage": percentage,
        "per_book": per_book,
    }