from app.clients.riot import RiotClient
from app.repositories.match import MatchRepository

from app.repositories.match_participant import (
    MatchParticipantRepository,
)


class MatchService:

    def __init__(
            self,
            riot_client,
            match_repository,
            participant_repository,
    ):
        self.riot_client = riot_client
        self.match_repository = match_repository
        self.participant_repository = participant_repository

    async def sync_matches_for_puuid(
        self,
        puuid: str,
    ):

        match_ids = await self.riot_client.get_match_ids_by_puuid(
            puuid=puuid,
            count=20,
        )

        saved_matches = []

        for match_id in match_ids:

            existing_match = (
                await self.match_repository.get_by_match_id(
                    match_id
                )
            )

            if existing_match:
                continue

            riot_match = await self.riot_client.get_match(
                match_id
            )

            info = riot_match["info"]

            patch = ".".join(
                info["gameVersion"].split(".")[:2]
            )

            match = await self.match_repository.create(
                match_id=riot_match["metadata"]["matchId"],
                queue_id=info["queueId"],
                game_duration=info["gameDuration"],
                patch=patch,
                raw_json=riot_match,
            )

            saved_matches.append(match)

            participants_data = []

            for participant in info["participants"]:
                participants_data.append({
                    "match_id": match.match_id,
                    "puuid": participant["puuid"],
                    "champion_name": participant["championName"],
                    "team_position": participant["teamPosition"],
                    "kills": participant["kills"],
                    "deaths": participant["deaths"],
                    "assists": participant["assists"],
                    "win": participant["win"],
                    "total_damage_dealt": participant[
                        "totalDamageDealtToChampions"
                    ],
                    "gold_earned": participant["goldEarned"],
                    "total_minions_killed": participant[
                        "totalMinionsKilled"
                    ],
                })

            await self.participant_repository.create_many(
                participants_data
            )

        return saved_matches