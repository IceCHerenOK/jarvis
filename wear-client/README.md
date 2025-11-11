# Wear Client (Galaxy Watch 5 Pro)

Задача клиента на часах:
1. Запросить разрешение на микрофон.
2. Запустить foreground service.
3. Сэмплировать аудио 16kHz mono (1 сек чанки).
4. Отправлять чанки на телефон:
   - либо через Wear OS Data Layer (рекомендуется),
   - либо через WebSocket на `ws://PHONE_IP:8000/audio-stream`.
5. При детекции "джарвис" отправить `POST /wake` на телефон.

Формат чанка (вариант):
```json
{
  "timestamp": 1731300000,
  "sample_rate": 16000,
  "data_base64": "...."
}
```

Телефон должен уметь принимать либо base64 JSON, либо raw PCM.
