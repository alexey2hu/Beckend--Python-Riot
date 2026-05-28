from sqlalchemy.ext.asyncio import AsyncSession

from app.clients.riot import RiotClient
from app.repositories.player import PlayerRepository


class PlayerService:
    def __init__(
        self,
        session: AsyncSession,
    ):
        self.session = session
        self.riot_client = RiotClient()
        self.player_repository = PlayerRepository(
            session
        )

    async def sync_player(
        self,
        game_name: str,
        tag_line: str,
    ):
        account = await self.riot_client.get_account_by_riot_id(
            game_name=game_name,
            tag_line=tag_line,
        )

        puuid = account["puuid"]

        existing_player = (
            await self.player_repository.get_by_puuid(
                puuid
            )
        )

        if existing_player:
            return existing_player

        return await self.player_repository.create(
            puuid=puuid,
            game_name=account["gameName"],
            tag_line=account["tagLine"],
        )