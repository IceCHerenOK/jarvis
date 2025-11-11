import requests

from app.config import settings

# простой словарь: фраза → id устройства
DEVICE_ALIASES = {
    "свет в комнате": "DEVICE_ID_1",
    "свет в зале": "DEVICE_ID_2",
}


def parse_command(text: str) -> tuple[str, bool]:
    text = text.lower()
    device = "свет в комнате"  # по умолчанию
    for key in DEVICE_ALIASES:
        if key in text:
            device = key
            break
    turn_on = "выключ" not in text  # если нет "выключ" — включаем
    return device, turn_on


def handle(params: dict) -> dict:
    text = params.get("command", "")
    device, turn_on = parse_command(text)
    device_id = DEVICE_ALIASES.get(device)
    if not device_id:
        return {"intent": "smart_home", "message": f"не знаю устройство: {device}"}

    url = "https://api.iot.yandex.net/v1.0/devices/actions"
    headers = {"Authorization": f"Bearer {settings.yandex_token}"}
    payload = {
        "devices": [
            {
                "id": device_id,
                "actions": [
                    {
                        "type": "devices.capabilities.on_off",
                        "state": {
                            "instance": "on",
                            "value": turn_on,
                        },
                    }
                ],
            }
        ]
    }
    response = requests.post(url, json=payload, headers=headers)
    if response.status_code == 200:
        action = "включил" if turn_on else "выключил"
        return {"intent": "smart_home", "message": f"{action} {device}"}
    return {"intent": "smart_home", "message": f"ошибка {response.status_code}"}
