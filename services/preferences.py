import json
from pathlib import Path

PREFS_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "user_preferences.json"
)

DEFAULTS = {
    "bible_language": None,
    "daily_verse_enabled": True,
    "daily_verse_language": None,
}


def _load_all() -> dict:
    if not PREFS_FILE.exists():
        return {}

    try:
        with PREFS_FILE.open(encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, json.JSONDecodeError, ValueError):
        return {}

    if not isinstance(data, dict):
        return {}

    return data


def _save_all(data: dict) -> None:
    PREFS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with PREFS_FILE.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def get_preferences(user_id: int) -> dict:
    all_data = _load_all()
    user_data = all_data.get(str(user_id), {})

    if not isinstance(user_data, dict):
        user_data = {}

    preferences = dict(DEFAULTS)
    preferences.update(user_data)

    return preferences


def set_preference(user_id: int, key: str, value) -> dict:
    all_data = _load_all()
    user_data = all_data.get(str(user_id), {})

    if not isinstance(user_data, dict):
        user_data = {}

    user_data[key] = value
    all_data[str(user_id)] = user_data

    _save_all(all_data)

    return get_preferences(user_id)