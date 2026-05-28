from fastapi import APIRouter

from app.db.session import AsyncSessionLocal

from app.repositories.stats import StatsRepository

from app.schemas.stats import ChampionStatsResponse


router = APIRouter(
    prefix="/api/v1/players",
    tags=["Stats"],
)


@router.get(
    "/{puuid}/stats/champions",
    response_model=list[ChampionStatsResponse],
)
async def get_champion_stats(
    puuid: str,
):

    async with AsyncSessionLocal() as session:

        repo = StatsRepository(session)

        rows = await repo.get_champion_stats(
            puuid
        )

        result = []

        for row in rows:

            games = row.games
            wins = row.wins or 0

            deaths = row.deaths or 1

            kda = round(
                (row.kills + row.assists)
                / max(deaths, 1),
                2,
            )

            winrate = round(
                wins / games * 100,
                2,
            )

            result.append(
                ChampionStatsResponse(
                    champion=row.champion_name,
                    games=games,
                    wins=wins,
                    winrate=winrate,
                    kda=kda,
                )
            )

        return result