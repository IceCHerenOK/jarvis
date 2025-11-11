from pydantic import BaseModel, Field


class AudioChunk(BaseModel):
    """Payload schema for audio chunks coming from the watch."""

    timestamp: int = Field(..., description="Unix epoch milliseconds when the chunk was recorded")
    sample_rate: int = Field(..., description="Sample rate of the PCM payload, Hz")
    data_base64: str = Field(..., description="Base64-encoded 16-bit mono PCM data")
