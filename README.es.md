[English](README.md) · [Español](README.es.md) · [Русский](README.ru.md)

# geo-obsidian-bot

Bot ligero de captura en **Python 3.11+** (Telegram → **Obsidian**) pensado para trabajo de campo geológico y ambiental:
- **GPS → GeoJSON (`src/geo.py`):** Registra ubicaciones en un `FeatureCollection` GeoJSON estándar y crea una nota Markdown con frontmatter.
- **Transcripción de voz offline (`src/transcribe.py`):** Transcribe notas de voz localmente con `faster-whisper` (`int8` en CPU) sin APIs externas.
- **Indexado de PDFs (`pypdf`):** Guarda adjuntos y extrae vista previa de texto en Markdown.
- **Lista blanca:** Restringe el bot por IDs de Telegram desde `.env`.

## Licencia
MIT — Alex Emmanuel García Nolasco (`somniumilya`).
