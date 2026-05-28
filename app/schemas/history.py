from pydantic import BaseModel


class MatchHistoryItem(BaseModel):
    match_id: str
    champion_name: str
    kills: int
    deaths: int
    assists: int
    win: bool