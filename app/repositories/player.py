from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.player import Player


class PlayerRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_puuid(
        self,
        puuid: str,
    ) -> Player | None:
        stmt = select(Player).where(
            Player.puuid == puuid
        )

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()

    async def create(
        self,
        puuid: str,
        game_name: str,
        tag_line: str,
    ) -> Player:
        player = Player(
            puuid=puuid,
            game_name=game_name,
            tag_line=tag_line,
        )

        self.session.add(player)

        await self.session.commit()

        return player