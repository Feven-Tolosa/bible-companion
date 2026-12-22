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

## Local Development

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file from `.env.example`:

```text
BOT_TOKEN=your_telegram_bot_token
```

Then start the bot:

```bash
python bot.py
```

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

## Bible Keyword Search

You can search the Bible by a word, several words, or a phrase.

How to search:

1. Open the bot and tap `🔎 Bible Search`.
2. Choose English (KJV) or Amharic.
3. Type a word or phrase, such as `Faith` or `Jesus Christ`.
4. The bot returns matching verses with their reference.

Examples:

- `Faith`
- `Love`
- `Jesus Christ`
- `The Lord is my shepherd`

Results are shown 5 verses at a time, up to 50 results
per search. Use the `⬅️ Prev` and `Next ➡️` buttons
to move through pages.

Search uses the bundled Bible text files, so no extra
API configuration is needed.

## Bible Study Guides

The bot includes organized Bible study guides.

Categories:

1. Life of Jesus Christ
2. Salvation and Grace
3. Faith and Repentance
4. Prayer
5. The Holy Spirit
6. The Ten Commandments
7. Fruit of the Spirit
8. Christian Living

How to use:

1. Tap `📚 Study Guides` in the main menu.
2. Choose a category.
3. Choose a lesson.
4. Read the lesson and navigate with
   `⬅️ Previous` and `Next ➡️`.

Each lesson includes an introduction, objectives,
Bible passages, explanation, key lessons,
discussion questions, applications, and a summary.

Supported language: English. Amharic content is
not available yet; the bot shows a clear message.

To add a new lesson, edit `services/study_guides.py`
and add an entry to the chosen category.

## Christian History Resources

The bot includes Christian history articles.

Categories:

1. Early Christianity
2. History of the Apostles
3. Early Church Fathers
4. Protestant Reformation
5. Christianity in Ethiopia
6. Important Christian Historical Events
7. Important Christian Historical Figures

How to use:

1. Tap `🏛️ Christian History` in the main menu.
2. Choose a language.
3. Choose a category and article.
4. Navigate with `⬅️ Previous` and `Next ➡️`.

Supported language: English. Amharic content is
not available yet; the bot shows a clear message.

## User Settings

The bot stores per-user preferences in
`data/user_preferences.json`.

Settings include:

- Preferred Bible language (English or Amharic).
- Daily verse enabled or disabled.
- Preferred daily verse language.

Access via `⚙️ Settings` in the main menu.

## Reading Progress

The bot tracks completed Bible chapters per user in
`data/reading_progress.json`.

Features:

- Mark a chapter as read while reading.
- View total completed chapters and percentage.
- Old and New Testament progress.
- List and remove completed chapters.

## Bible Text Sources

- English: King James Version (KJV)
  Source: bible-api.com

- Amharic: Amharic Bible
  Source: Ethiopian Bibles repository
  File: original/AmharicBible.xml

The repository identifies the Amharic translation as public domain.
See the original repository README and license for source details.

## Production Deployment

For production, use a host that supports long-running Python
processes and persistent storage. The JSON files in `data/`
must survive restarts, so use a persistent disk or volume.

Recommended approach:

- Use a VPS or a platform with persistent disks (for example
  Railway with a volume, Render with a disk, or a small VPS).
- Run one instance only per bot token.
- Set `BOT_TOKEN` in the host environment or a `.env` file.

Start command:

```bash
python bot.py
```

Persistent files:

- `data/user_preferences.json`
- `data/reading_progress.json`
- `data/kjv.txt`
- `data/amharic_bible.xml`

Do not delete these files during redeployment.

Troubleshooting:

- Missing `BOT_TOKEN`: the bot exits at startup.
- Conflict error: two instances are running; stop all and start one.
- Network timeout: retry after checking connectivity.

Security:

- `.env` is ignored by Git.
- Never commit real bot tokens.
- User data is not logged.