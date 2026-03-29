import aiohttp, logging
from typing import List, Optional
from app.models.radio import SpotifyTrack
logger = logging.getLogger(__name__)
class SpotifyAPIService:
    def __init__(self, base_url: str = "https://api.spotify.com/v1"):
        self.base_url = base_url
    async def get_user_top_tracks(self, access_token: str, time_range: str = "short_term",
                                  limit: int = 50) -> List[SpotifyTrack]:
        try:
            headers = {"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"}
            async with aiohttp.ClientSession() as session:
                url = f"{self.base_url}/me/top/tracks"
                params = {"time_range": time_range, "limit": min(limit, 50)}
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        tracks = []
                        for item in data.get("items", []):
                            track = SpotifyTrack(
                                id=item.get("id", ""), name=item.get("name", ""),
                                artist=", ".join([a.get("name", "") for a in item.get("artists", [])]),
                                album=item.get("album", {}).get("name", ""),
                                preview_url=item.get("preview_url"),
                                image_url=item.get("album", {}).get("images", [{}])[0].get("url"),
                                external_url=item.get("external_urls", {}).get("spotify", ""))
                            tracks.append(track)
                        return tracks
                    else:
                        logger.error(f"Failed to fetch tracks: {response.status}")
                        return []
        except Exception as e:
            logger.error(f"Error fetching top tracks: {e}")
            return []
    async def get_user_profile(self, access_token: str) -> Optional[dict]:
        try:
            headers = {"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"}
            async with aiohttp.ClientSession() as session:
                url = f"{self.base_url}/me"
                async with session.get(url, headers=headers) as response:
                    return await response.json() if response.status == 200 else None
        except Exception as e:
            logger.error(f"Error fetching profile: {e}")
            return None
