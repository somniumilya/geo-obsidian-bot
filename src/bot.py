"""Minimal Telegram -> Obsidian Markdown + GeoJSON + Whisper capture bot."""
from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from pypdf import PdfReader
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

from geo import append_geojson_point
from transcribe import transcribe_audio

load_dotenv()

VAULT_DIR = Path(os.getenv("VAULT_DIR", "./vault")).expanduser().resolve()
INBOX_DIR = VAULT_DIR / os.getenv("INBOX_SUBDIR", "00_Inbox")
ATTACH_DIR = INBOX_DIR / "attachments"
GEOJSON_PATH = VAULT_DIR / os.getenv("GEOJSON_PATH", "field_points.geojson")
ALLOWED_IDS = {
    int(x.strip()) for x in os.getenv("TELEGRAM_ALLOWED_IDS", "").split(",") if x.strip().isdigit()
}


def is_authorized(update: Update) -> bool:
    user = update.effective_user
    return bool(user and (not ALLOWED_IDS or user.id in ALLOWED_IDS))


def write_markdown_note(title: str, body: str, tags: list[str] | None = None) -> Path:
    INBOX_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    path = INBOX_DIR / f"{stamp}_{title}.md"
    tag_line = ", ".join(tags or ["inbox", "telegram"])
    content = f"---\ncreated: {stamp}\ntags: [{tag_line}]\n---\n\n{body.strip()}\n"
    path.write_text(content, encoding="utf-8")
    return path


async def cmd_start(update: Update, _context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_authorized(update):
        return
    await update.message.reply_text(
        "Geo-Obsidian Bot ready. Send text, GPS location, voice notes, photos, or PDFs."
    )


async def on_text(update: Update, _context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_authorized(update) or not update.message or not update.message.text:
        return
    note = write_markdown_note("note", update.message.text, ["inbox", "note"])
    await update.message.reply_text(f"Saved: {note.name}")


async def on_location(update: Update, _context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_authorized(update) or not update.message or not update.message.location:
        return
    loc = update.message.location
    append_geojson_point(GEOJSON_PATH, loc.latitude, loc.longitude, {"source": "telegram"})
    note = write_markdown_note(
        "gps",
        f"# Field GPS Point\n\n- Latitude: `{loc.latitude:.6f}`\n- Longitude: `{loc.longitude:.6f}`",
        ["field", "gps", "geojson"],
    )
    await update.message.reply_text(f"GPS saved to GeoJSON + {note.name}")


async def on_voice(update: Update, _context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_authorized(update) or not update.message or not update.message.voice:
        return
    ATTACH_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    ogg = ATTACH_DIR / f"{stamp}_voice.ogg"
    tg_file = await update.message.voice.get_file()
    await tg_file.download_to_drive(str(ogg))
    text = transcribe_audio(ogg)
    note = write_markdown_note("voice", f"![[{ogg.name}]]\n\n{text}", ["inbox", "voice"])
    await update.message.reply_text(f"Transcribed -> {note.name}\n\n{text[:300]}")


async def on_pdf(update: Update, _context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_authorized(update) or not update.message or not update.message.document:
        return
    doc = update.message.document
    if not (doc.file_name or "").lower().endswith(".pdf"):
        return
    ATTACH_DIR.mkdir(parents=True, exist_ok=True)
    pdf_path = ATTACH_DIR / (doc.file_name or "document.pdf")
    tg_file = await doc.get_file()
    await tg_file.download_to_drive(str(pdf_path))
    reader = PdfReader(str(pdf_path))
    excerpt = "\n\n".join((p.extract_text() or "").strip() for p in reader.pages[:3]).strip()
    note = write_markdown_note(
        "pdf", f"# {pdf_path.name}\n\n![[{pdf_path.name}]]\n\n{excerpt[:2000]}", ["inbox", "pdf"]
    )
    await update.message.reply_text(f"PDF indexed ({len(reader.pages)} pages) -> {note.name}")


def main() -> None:
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(MessageHandler(filters.LOCATION, on_location))
    app.add_handler(MessageHandler(filters.VOICE, on_voice))
    app.add_handler(MessageHandler(filters.Document.PDF, on_pdf))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_text))
    app.run_polling()


if __name__ == "__main__":
    main()
