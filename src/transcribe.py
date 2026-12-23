"""Local offline voice transcription helper powered by faster-whisper."""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=1)
def _load_model():
    from faster_whisper import WhisperModel

    model_size = os.getenv("WHISPER_MODEL", "base")
    device = os.getenv("WHISPER_DEVICE", "cpu")
    compute_type = os.getenv("WHISPER_COMPUTE_TYPE", "int8")
    return WhisperModel(model_size, device=device, compute_type=compute_type)


def transcribe_audio(audio_path: Path, language: str | None = None) -> str:
    model = _load_model()
    segments, _info = model.transcribe(str(audio_path), language=language, vad_filter=True)
    return " ".join(seg.text.strip() for seg in segments if seg.text.strip()).strip()
