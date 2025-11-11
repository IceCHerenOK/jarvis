from __future__ import annotations

from collections import deque


class AudioBuffer:
    def __init__(self, max_seconds: int, sample_rate: int = 16000, sample_width: int = 2):
        self.sample_rate = sample_rate
        self.sample_width = sample_width
        self.max_len = max_seconds * sample_rate * sample_width
        self.buffer = deque(maxlen=self.max_len)

    def add_chunk(self, raw_bytes: bytes):
        self.buffer.extend(raw_bytes)

    def get_last(self, seconds: int) -> bytes:
        need = seconds * self.sample_rate * self.sample_width
        data = list(self.buffer)[-need:]
        return bytes(data)
