from fastapi import APIRouter, Depends

from app.dependencies import get_core
from app.models.command import CommandRequest, CommandResponse

router = APIRouter()


@router.post("/", response_model=CommandResponse)
async def handle_command(
    request: CommandRequest,
    core=Depends(get_core),
) -> CommandResponse:
    result = core.handle_text_command(request.text, context=request.context)
    return CommandResponse(**result)
