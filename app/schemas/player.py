from pydantic import BaseModel


class PlayerResponse(BaseModel):
    puuid: str
    game_name: str
    tag_line: str


class RankedStatsResponse(BaseModel):
    queueType: str
    tier: str
    rank: str
    leaguePoints: int
    wins: int
    losses: int