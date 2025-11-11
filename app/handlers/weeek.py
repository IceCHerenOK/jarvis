import requests

from app.config import settings

BASE_URL = "https://api.weeek.net/public/v1"


def _headers() -> dict:
    return {"Authorization": f"Bearer {settings.weeek_token}"}


def handle_add(params: dict) -> dict:
    text = params.get("text", "")
    lower = text.lower()
    for prefix in ("добавь в вик", "добавь в weeek", "добавь задачу", "создай задачу"):
        if prefix in lower:
            text = lower.replace(prefix, "").strip()
            break

    payload = {"name": text or "Без названия"}
    response = requests.post(f"{BASE_URL}/tasks", json=payload, headers=_headers())
    if response.status_code == 200:
        return {"intent": "add_task", "message": f"добавил задачу: {text}"}
    return {"intent": "add_task", "message": f"не смог добавить задачу ({response.status_code})"}
