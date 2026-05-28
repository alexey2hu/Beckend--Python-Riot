from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.match_participant import MatchParticipantRepository
from app.services.history import MatchHistoryService
from app.schemas.history import MatchHistoryItem
from app.api.dependencies.db import get_db


router = APIRouter(
    prefix="/api/v1/players",
    tags=["History"],
)

@router.get(
    "/{puuid}/matches",
    response_model=list[MatchHistoryItem],
)
async def get_match_history(
    puuid: str,
    db: AsyncSession = Depends(get_db),
):

    repository = MatchParticipantRepository(db)
    service = MatchHistoryService(repository)

    return await service.get_match_history(puuid)