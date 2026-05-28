from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.match import Match


class MatchRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    # Проверяем есть ли матч
    async def get_by_match_id(
        self,
        match_id: str,
    ) -> Match | None:
        query = select(Match).where(
            Match.match_id == match_id
        )

        result = await self.session.execute(query)

        return result.scalar_one_or_none()

    # Сохраняем матч
    async def create(
        self,
        match_id: str,
        queue_id: int,
        game_duration: int,
        patch: str,
        raw_json: dict,
    ) -> Match:

        match = Match(
            match_id=match_id,
            queue_id=queue_id,
            game_duration=game_duration,
            patch=patch,
            raw_json=raw_json,
        )

        self.session.add(match)

        await self.session.commit()

        return match