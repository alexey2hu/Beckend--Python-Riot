from sqlalchemy.ext.asyncio import AsyncSession

from app.models.match_participant import MatchParticipant

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.match import Match


class MatchParticipantRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_many(
        self,
        participants: list[dict],
    ):

        objects = [
            MatchParticipant(**participant)
            for participant in participants
        ]

        self.session.add_all(objects)

        await self.session.commit()

    async def get_match_history_by_puuid(
            self,
            puuid: str,
    ):
        query = (
            select(MatchParticipant)
            .options(
                selectinload(MatchParticipant.match) # safe async loading
            )
            .where(
                MatchParticipant.puuid == puuid
            )
            .order_by(
                MatchParticipant.match_id.desc()
            )
        )

        result = await self.session.execute(query)

        return result.scalars().all()