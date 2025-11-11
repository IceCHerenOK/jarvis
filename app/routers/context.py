from fastapi import APIRouter, Depends

from app.dependencies import get_core

router = APIRouter()


@router.post("/search")
async def context_search(core=Depends(get_core)) -> dict:
    return core.handle_context_command()
