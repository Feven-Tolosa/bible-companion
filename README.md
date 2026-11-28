# Bible Companion

Bible Companion is a Telegram bot for reading and exploring the Bible in
English and Amharic. It provides a button-driven menu for browsing scripture
by testament, book, and chapter, as well as direct passage lookup by
reference (for example, `John 3:16` or `Genesis 1`).

The bot also includes a main menu with sections for Bible search, study
guides, Christian history, daily verses, and saved bookmarks, which are
being developed in future updates.

## Features

- Read the King James Version (KJV) through the bible-api.com service
- Read the Amharic Bible from a bundled local XML file
- Browse books and chapters with inline buttons or type a reference manually
- Switch between the main menu, English Bible, and Amharic Bible screens

## Getting Started

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file containing your Telegram bot token:

```text
BOT_TOKEN=your_telegram_bot_token
```

Then start the bot:

```bash
python bot.py
```

## Bible Text Sources

- English: King James Version (KJV)
  Source: bible-api.com

- Amharic: Amharic Bible
  Source: Ethiopian Bibles repository
  File: original/AmharicBible.xml

The repository identifies the Amharic translation as public domain.
See the original repository README and license for source details.