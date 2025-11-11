def handle_read() -> dict:
    # здесь должна быть интеграция с Google Calendar API
    # пока возвращаем заглушку
    return {
        "intent": "calendar_read",
        "message": "сегодня пусто (заглушка, подключи Google Calendar)",
    }
