<div align="center">

# 📖 Bible Companion

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![python-telegram-bot](https://img.shields.io/badge/python--telegram--bot-22.8-26A5E4?logo=telegram&logoColor=white)](https://python-telegram-bot.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-39%20passing-brightgreen)](#testing)

**A Telegram bot for reading, searching, and studying the Bible in English and Amharic.**

[Features](#-features) • [Quick Start](#-quick-start) • [Usage](#-usage) • [Deployment](#-deployment) • [Contributing](#-contributing)

</div>

---

## ✨ Features

| Feature | Description |
|---|---|
| 📖 **Bible Reader** | Read KJV (English) and Amharic Bible by book and chapter |
| 🔎 **Keyword Search** | Search verses by word, phrase, or sentence |
| 📚 **Study Guides** | 8 categories of structured Bible study lessons |
| 🏛️ **Christian History** | 7 categories of historical articles |
| 📅 **Daily Verse** | Optional daily verse delivery |
| ⚙️ **Settings** | Per-user language and verse preferences |
| 📊 **Reading Progress** | Track completed chapters and overall progress |
| 🔖 **Bookmarks** | Save and revisit favorite passages |

## 🗺️ Navigation Flow

```mermaid
flowchart TD
    A[Start / Main Menu] --> B[📖 Holy Bible]
    A --> C[🔎 Bible Search]
    A --> D[📚 Study Guides]
    A --> E[🏛️ Christian History]
    A --> F[⚙️ Settings]
    A --> G[📊 Reading Progress]
    B --> H[English KJV]
    B --> I[Amharic Bible]
    H --> J[Select Book]
    I --> J
    J --> K[Select Chapter]
    K --> L[Read Verse / Mark Complete]
```

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create your environment file
cp .env.example .env
# then edit .env and set BOT_TOKEN=your_telegram_bot_token

# 3. Run the bot
python bot.py
```

> **Tip:** The bot exits at startup if `BOT_TOKEN` is missing.

## 📋 Requirements

- Python 3.9 or newer
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- Internet connection for English Bible lookup

## 🧭 Usage

### Reading the Bible

1. Tap **📖 Holy Bible**.
2. Choose **English (KJV)** or **Amharic**.
3. Select a book, then a chapter.
4. Read the chapter and tap **✅ Mark as Read** when finished.

You can also type a reference directly, such as `John 3:16` or `Genesis 1`.

### Bible Search

1. Tap **🔎 Bible Search**.
2. Choose a language.
3. Type a word or phrase.
4. Browse results with **⬅️ Prev** and **Next ➡️**.

Results are shown 5 verses at a time, up to 50 per search.

### Study Guides

1. Tap **📚 Study Guides**.
2. Choose a category.
3. Choose a lesson.
4. Read and navigate with **⬅️ Previous** and **Next ➡️**.

Categories: Life of Jesus Christ, Salvation and Grace, Faith and Repentance,
Prayer, The Holy Spirit, The Ten Commandments, Fruit of the Spirit, and
Christian Living.

### Christian History

1. Tap **🏛️ Christian History**.
2. Choose a language.
3. Choose a category and article.
4. Navigate with **⬅️ Previous** and **Next ➡️**.

Categories: Early Christianity, History of the Apostles, Early Church Fathers,
Protestant Reformation, Christianity in Ethiopia, Important Historical Events,
and Important Historical Figures.

### Settings

Access via **⚙️ Settings**. Options include:

- Preferred Bible language
- Daily verse on or off
- Preferred daily verse language

### Reading Progress

Access via **📊 Reading Progress**. Shows:

- Total completed chapters and percentage
- Old and New Testament progress
- List of completed chapters
- Remove a completed chapter

## 📚 Bible Text Sources

| Language | Source | File |
|---|---|---|
| English (KJV) | bible-api.com | `data/kjv.txt` |
| Amharic | Ethiopian Bibles repository | `data/amharic_bible.xml` |

The repository identifies the Amharic translation as public domain.
See the original repository README and license for details.

## 🧪 Testing

Run the test suite:

```bash
python -m unittest discover -s tests
```

Current status: **39 tests passing**.

## 🌐 Deployment

Use a host that supports long-running Python processes and persistent
storage. The JSON files in `data/` must survive restarts.

Recommended approach:

- Use a VPS or a platform with persistent disks.
- Run one instance only per bot token.
- Set `BOT_TOKEN` in the host environment or in `.env`.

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

- **Missing `BOT_TOKEN`**: the bot exits at startup.
- **Conflict error**: two instances are running; stop all and start one.
- **Network timeout**: retry after checking connectivity.

Security:

- `.env` is ignored by Git.
- Never commit real bot tokens.
- User data is not logged.

## 🤝 Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Run the tests.
5. Open a pull request.

## 📄 License

This project is provided as-is. See the repository for license details.

---

<div align="center">

Made with ❤️ for Bible readers everywhere.

</div>
EOF