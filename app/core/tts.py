class TTSService:
    """
    Здесь заглушка: мы просто возвращаем пустой wav.
    Codex должен заменить это на реальный генератор wav/ogg
    (например, через Android TTS или внешний сервис),
    и вернуть байты, которые часы проиграют.
    """

    def synthesize_to_wav(self, text: str) -> bytes:
        # TODO: generate real WAV
        # пока вернём пустой байтовый массив
        return b""

    def speak(self, text: str) -> None:
        # для отладки
        print(f"[TTS]: {text}")
