[English](README.md) · [Español](README.es.md) · [Русский](README.ru.md)

# geo-obsidian-bot

Lightweight **Python 3.11+** Telegram capture bot for **Obsidian** vaults designed for geological/environmental fieldwork:
- **GPS → GeoJSON (`src/geo.py`):** Logs shared Telegram locations directly into a standard GeoJSON `FeatureCollection` plus a timestamped Markdown note.
- **Offline voice transcription (`src/transcribe.py`):** Transcribes voice notes locally via `faster-whisper` (`int8` on CPU) with zero cloud API costs.
- **PDF indexing (`pypdf`):** Saves attachments and extracts text previews into Markdown notes.
- **Whitelist access control:** Restricts bot usage to authorized Telegram user IDs via `.env`.

## Quick Start

```bash
cp .env.example .env   # fill in TELEGRAM_BOT_TOKEN, TELEGRAM_ALLOWED_IDS, VAULT_DIR
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
python src/bot.py
```

## License
MIT — Alex Emmanuel García Nolasco (`somniumilya`).
