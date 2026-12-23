[English](README.md) · [Español](README.es.md) · [Русский](README.ru.md)

# geo-obsidian-bot

Лёгкий Telegram-бот на **Python 3.11+** для полевых заметок в **Obsidian**:
- **GPS → GeoJSON (`src/geo.py`):** Сохраняет геолокации в стандартный GeoJSON `FeatureCollection` и заметку Markdown.
- **Локальная расшифровка голоса (`src/transcribe.py`):** Офлайн-транскрибация через `faster-whisper` (`int8` на CPU).
- **Индексация PDF (`pypdf`):** Извлекает текст первых страниц в Markdown.
- **Белый список пользователей** через `.env`.

## Лицензия
MIT — Alex Emmanuel García Nolasco (`somniumilya`).
