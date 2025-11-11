from __future__ import annotations


def handle_from_context(context: str):
    if not context:
        return {
            "intent": "search_from_context",
            "message": "контекст пуст, сэр.",
        }

    snippet = context[-200:]
    return {
        "intent": "search_from_context",
        "message": f"в последнем разговоре было: {snippet}",
    }
