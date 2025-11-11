from fastapi import FastAPI

from app.routers import audio, command, context, wake

app = FastAPI(title="Jarvis Core")

app.include_router(command.router, prefix="/command", tags=["command"])
app.include_router(audio.router, prefix="/audio", tags=["audio"])
app.include_router(wake.router, prefix="/wake", tags=["wake"])
app.include_router(context.router, prefix="/context", tags=["context"])


@app.get("/")
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}
