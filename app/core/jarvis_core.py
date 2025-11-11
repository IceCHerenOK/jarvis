import base64
from typing import Any, Dict

from app.core.audio_buffer import AudioBuffer
from app.core.intent_router import IntentRouter
from app.core.stt import STTService
from app.core.tts import TTSService
from app.handlers import calendar, pc, search, smart_home, weeek


class JarvisCore:
    def __init__(self, buffer: AudioBuffer, context_window_seconds: int | None = None) -> None:
        self.buffer = buffer
        self.stt = STTService()
        self.router = IntentRouter()
        self.tts = TTSService()
        self.last_context_text: str = ""
        self.context_window_seconds = context_window_seconds or 120

    def handle_wake(self) -> tuple[str, str, str]:
        audio = self.buffer.get_last(self.context_window_seconds)
        context_text = self.stt.transcribe(audio)
        self.last_context_text = context_text or ""

        reply_text = "Да, сэр."
        reply_audio = self.tts.synthesize_to_wav(reply_text)
codex/create-project-structure-for-jarvis-yy28j6
        reply_audio_b64 = (
            base64.b64encode(reply_audio).decode("utf-8") if reply_audio else ""
        )
main
        return self.last_context_text, reply_text, reply_audio_b64

    def handle_text_command(self, text: str, context: str | None = None) -> Dict[str, Any]:
        intent = self.router.route(text, context=context or self.last_context_text)
        result = self._dispatch(intent.intent, intent.params)
        result.setdefault("status", "ok")
        result.setdefault("intent", intent.intent)
        return result

    def handle_context_command(self) -> Dict[str, Any]:
        result = search.handle_from_context(self.last_context_text)
        result.setdefault("status", "ok")
        result.setdefault("intent", "search_from_context")
        return result

    def _dispatch(self, intent_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        if intent_name == "smart_home":
            return smart_home.handle(params)
        if intent_name == "add_task":
            return weeek.handle_add(params)
        if intent_name == "calendar_read":
            return calendar.handle_read()
        if intent_name == "search_from_context":
            return search.handle_from_context(self.last_context_text)
        if intent_name == "pc_control":
            return pc.handle(params)

        return {"status": "unhandled", "message": "Intent not recognised."}
