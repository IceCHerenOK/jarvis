from typing import Any, Dict

from pydantic import BaseModel


class Intent(BaseModel):
    intent: str
    params: Dict[str, Any] = {}
