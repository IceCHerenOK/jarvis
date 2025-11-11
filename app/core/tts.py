from __future__ import annotations


class TTSService:
    """Simple TTS stub that returns placeholder audio bytes."""

    def synthesize_to_wav(self, text: str) -> bytes:
        """Return placeholder audio data for the caller to play."""

        return b""

    def speak(self, text: str) -> None:
        print(f"[TTS]: {text}")
