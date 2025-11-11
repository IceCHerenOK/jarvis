from pydantic import BaseSettings


class Settings(BaseSettings):
    """Runtime configuration for the Jarvis core service."""

    yandex_token: str = "YA_TOKEN"
    weeek_token: str = "WEEEK_TOKEN"
    google_credentials_file: str = "creds.json"
    pc_server_url: str = "http://192.168.0.10:5050/pc"
    buffer_seconds: int = 120
    sample_rate: int = 16_000

    class Config:
        env_file = ".env"


settings = Settings()
