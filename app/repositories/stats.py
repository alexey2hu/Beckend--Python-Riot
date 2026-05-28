from sqlalchemy import (
    select,
    func,
    Integer,
)

from app.models.match_participant import (
    MatchParticipant,
)


class StatsRepository:

    def __init__(self, session):
        self.session = session

    async def get_champion_stats(
        self,
        puuid: str,
    ):
        query = (
            select(
                MatchParticipant.champion_name,

                func.count().label("games"),

                func.sum(
                    MatchParticipant.win.cast(Integer)
                ).label("wins"),

                func.sum(
                    MatchParticipant.kills
                ).label("kills"),

                func.sum(
                    MatchParticipant.deaths
                ).label("deaths"),

                func.sum(
                    MatchParticipant.assists
                ).label("assists"),
            )
            .where(
                MatchParticipant.puuid == puuid
            )
            .group_by(
                MatchParticipant.champion_name
            )
            .order_by(
                func.count().desc()
            )
        )

        result = await self.session.execute(query)

        return result.all()