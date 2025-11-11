from functools import lru_cache

from app.config import settings
from app.core.audio_buffer import AudioBuffer
from app.core.jarvis_core import JarvisCore


@lru_cache(maxsize=1)
def get_buffer() -> AudioBuffer:
    return AudioBuffer(
        max_seconds=settings.buffer_seconds,
        sample_rate=settings.sample_rate,
    )


@lru_cache(maxsize=1)
def get_core() -> JarvisCore:
    return JarvisCore(
        buffer=get_buffer(),
        context_window_seconds=settings.buffer_seconds,
    )
