import requests

from app.config import settings


def handle(params: dict) -> dict:
    text = params.get("text", "").lower()
    cmd = "ping"
    if "выключ" in text:
        cmd = "shutdown"
    elif "музыку" in text or "плей" in text:
        cmd = "play"

    response = requests.post(settings.pc_server_url, json={"cmd": cmd})
    if response.status_code == 200:
        return {"intent": "pc_control", "message": f"команда на ПК: {cmd}"}
    return {"intent": "pc_control", "message": f"ПК не ответил: {response.status_code}"}
