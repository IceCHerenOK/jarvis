"""Speech-to-text service backed by faster-whisper when available."""

from __future__ import annotations

import io
from typing import Optional

try:
    import numpy as np
    import soundfile as sf

    _NUMPY_AVAILABLE = True
except Exception:  # pragma: no cover - handled gracefully when dependency missing
    np = None  # type: ignore[assignment]
    sf = None  # type: ignore[assignment]
    _NUMPY_AVAILABLE = False

try:
    from faster_whisper import WhisperModel

    _WHISPER_AVAILABLE = True
except Exception:  # pragma: no cover - handled gracefully when dependency missing
    WhisperModel = None  # type: ignore[assignment]
    _WHISPER_AVAILABLE = False


class STTService:
    """Transcribes PCM audio using faster-whisper when possible."""

    def __init__(self, sample_rate: int = 16000, model_size: str = "base") -> None:
        self.sample_rate = sample_rate
        self._model: Optional[WhisperModel] = None
        if _WHISPER_AVAILABLE:
            # "int8" keeps CPU usage lower on Android-class hardware.
            self._model = WhisperModel(model_size, compute_type="int8")

    def transcribe(self, audio_bytes: bytes) -> str:
        """Return recognised text for the provided PCM audio chunk."""

        if not audio_bytes:
            return ""

        if not self._model or not _NUMPY_AVAILABLE or sf is None:
            # Dependency not installed or model failed to load.
            return ""

        # PCM int16 little-endian -> float32 waveform for whisper.
        pcm = np.frombuffer(audio_bytes, dtype="<i2").astype("float32") / 32768.0
        if pcm.size == 0:
            return ""

        wav_buffer = io.BytesIO()
        sf.write(wav_buffer, pcm, self.sample_rate, format="WAV")
        wav_buffer.seek(0)

        segments, _info = self._model.transcribe(wav_buffer, language="ru")
        text = " ".join(segment.text.strip() for segment in segments if segment.text)
        return text.strip()
