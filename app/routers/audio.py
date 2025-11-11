import base64

from fastapi import APIRouter
from pydantic import BaseModel

from app.dependencies import get_buffer

router = APIRouter()


class AudioChunk(BaseModel):
    timestamp: int
    sample_rate: int
    data_base64: str


@router.post("/")
async def push_audio(chunk: AudioChunk) -> dict[str, str]:
    buf = get_buffer()
    raw = base64.b64decode(chunk.data_base64)
    buf.add_chunk(raw)
    return {"status": "ok"}
