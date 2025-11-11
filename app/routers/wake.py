from fastapi import APIRouter
from pydantic import BaseModel

from app.dependencies import get_core

router = APIRouter()


class WakeRequest(BaseModel):
    source: str = "watch"


@router.post("/")
def wake(req: WakeRequest) -> dict[str, str]:
    core = get_core()
    context_text, reply_text, reply_audio_b64 = core.handle_wake()
    return {
        "status": "ok",
        "context_text": context_text,
        "reply_text": reply_text,
        "reply_audio_base64": reply_audio_b64,
    }
