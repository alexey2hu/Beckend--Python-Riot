import asyncio
import httpx
from app.core.config import settings


class RiotAPIError(Exception):
    pass


class RiotRateLimitError(Exception):
    pass


class RiotClient:
    BASE_URL = "https://europe.api.riotgames.com"
    PLATFORM_URL = "https://euw1.api.riotgames.com"

    def __init__(self):
        self.client = httpx.AsyncClient(
            headers={
                "X-Riot-Token": settings.riot_api_key,
            },
            timeout=httpx.Timeout(20.0), # Тут прям с запасом. 5 sec default реально маловато
        )

    async def get_account_by_riot_id(
        self,
        game_name: str,
        tag_line: str,
    ) -> dict:
        url = (
            f"{self.BASE_URL}"
            f"/riot/account/v1/accounts/by-riot-id/"
            f"{game_name}/{tag_line}"
        )

        # Один AsyncClient на процесс
        for attempt in range(3):
            response = await self.client.get(url)

            if response.status_code == 200:
                return response.json()

            if response.status_code == 404:
                raise RiotAPIError("Player not found")

            if response.status_code == 403:
                raise RiotAPIError("Invalid Riot API key")

            if response.status_code == 401:
                raise RiotAPIError("Expired Riot API key")

            if response.status_code == 429:
                retry_after = int(
                    response.headers.get("Retry-After", 1)
                )

                await asyncio.sleep(retry_after)
                continue

            if response.status_code >= 500:
                await asyncio.sleep(2 ** attempt)
                continue

            raise RiotAPIError(
                f"Unexpected Riot API error: "
                f"{response.status_code}"
            )

        raise RiotRateLimitError("Too many retries")

    # Получаем последние матчи
    async def get_match_ids_by_puuid(
            self,
            puuid: str,
            start: int = 0,
            count: int = 20,
    ):
        url = (
            f"{self.BASE_URL}"
            f"/lol/match/v5/matches/by-puuid/{puuid}/ids"
        )

        response = await self.client.get(
            url,
            params={
                "start": start,
                "count": count,
            },
        )

        if response.status_code == 200:
            return response.json()

        raise RiotAPIError(
            f"Failed to get match ids: {response.status_code}"
        )

    # Если нет сохраненного матча, качаем новый
    async def get_match(self, match_id: str):
        url = (
            f"{self.BASE_URL}"
            f"/lol/match/v5/matches/{match_id}"
        )

        response = await self.client.get(url)

        if response.status_code == 200:
            return response.json()

        raise RiotAPIError(
            f"Failed to get match: {response.status_code}"
        )

    async def get_ranked_stats(
            self,
            puuid: str,
    ):
        url = (
            f"{self.PLATFORM_URL}"
            f"/lol/league/v4/entries/by-puuid/{puuid}"
        )

        response = await self.client.get(url)

        if response.status_code == 200:
            return response.json()

        raise RiotAPIError(
            f"Failed to get ranked stats: {response.status_code}"
        )