from typing import Optional

from pydantic import BaseModel


class CommandRequest(BaseModel):
    text: str
    context: Optional[str] = None


class CommandResponse(BaseModel):
    status: str
    intent: Optional[str] = None
    message: Optional[str] = None
