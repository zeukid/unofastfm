import aiohttp, logging
from typing import List, Optional
logger = logging.getLogger(__name__)
class NewsService:
    def __init__(self, api_key: str, base_url: str = "https://newsapi.org/v2"):
        self.api_key = api_key
        self.base_url = base_url
        self.session: Optional[aiohttp.ClientSession] = None
    async def get_top_headlines(self, country: str = "us", category: Optional[str] = None,
                                limit: int = 5) -> List[dict]:
        try:
            if not self.session:
                self.session = aiohttp.ClientSession()
            url = f"{self.base_url}/top-headlines"
            params = {"apiKey": self.api_key, "country": country, "pageSize": limit}
            if category:
                params["category"] = category
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    return [{"title": a.get("title", ""), "description": a.get("description", ""),
                        "url": a.get("url", ""), "source": a.get("source", {}).get("name", "")}
                        for a in data.get("articles", [])[:limit]]
                else:
                    logger.error(f"NewsAPI returned status {response.status}")
                    return []
        except Exception as e:
            logger.error(f"Error fetching headlines: {e}")
            return []
    async def close(self):
        if self.session:
            await self.session.close()
