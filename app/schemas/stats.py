from pydantic import BaseModel


class ChampionStatsResponse(BaseModel):
    champion: str
    games: int
    wins: int
    winrate: float
    kda: float