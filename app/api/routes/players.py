from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.dependencies.db import get_db
from app.services.player import PlayerService
from app.clients.riot import RiotClient
from app.schemas.player import (
    PlayerResponse,
    RankedStatsResponse,
)


router = APIRouter(
    prefix="/api/v1/players",
    tags=["Players"],
)


@router.post(
    "/sync",
    response_model=PlayerResponse,
)
async def sync_player(
    game_name: str,
    tag_line: str,
    db: AsyncSession = Depends(get_db),
):
    service = PlayerService(db)

    player = await service.sync_player(
        game_name=game_name,
        tag_line=tag_line,
    )

    return PlayerResponse(
        puuid=player.puuid,
        game_name=player.game_name,
        tag_line=player.tag_line,
    )


@router.get(
    "/{puuid}/ranked",
    response_model=list[RankedStatsResponse],
)
async def get_ranked(
    puuid: str,
):
    client = RiotClient()

    ranked = await client.get_ranked_stats(
        puuid
    )

    return ranked