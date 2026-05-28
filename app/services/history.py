from app.repositories.match_participant import (
    MatchParticipantRepository,
)

class MatchHistoryService:

    def __init__(
        self,
        repository: MatchParticipantRepository,
    ):
        self.repository = repository

    async def get_match_history(
            self,
            puuid: str,
            limit: int = 20,
            offset: int = 0,
    ):

        participants = (
            await self.repository.get_match_history_by_puuid(
                puuid
            )
        )

        return [
            MatchHistoryItem(
                match_id=participant.match.match_id,
                champion_name=participant.champion_name,
                kills=participant.kills,
                deaths=participant.deaths,
                assists=participant.assists,
                win=participant.win,
                queue_id=participant.match.queue_id,
                patch=participant.match.patch,
            )
            for participant in participants
        ]