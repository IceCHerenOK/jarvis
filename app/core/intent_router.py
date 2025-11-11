from __future__ import annotations

from app.models.intent import Intent


class IntentRouter:
    """Very lightweight intent classification stub."""

    def route(self, text: str, context: str | None = None) -> Intent:
        lowered = text.lower()

        if any(keyword in lowered for keyword in ("включи", "выключи", "свет")):
            return Intent(intent="smart_home", params={"command": text})
        if "weeek" in lowered or "в вик" in lowered or "задач" in lowered:
            return Intent(intent="add_task", params={"text": text})
        if "что он сказал" in lowered or "найди про это" in lowered:
            return Intent(intent="search_from_context")
        if "календар" in lowered or "расписание" in lowered:
            return Intent(intent="calendar_read")
        if "комп" in lowered or "пк" in lowered:
            return Intent(intent="pc_control", params={"command": text})

        return Intent(intent="fallback", params={"text": text, "context": context})
