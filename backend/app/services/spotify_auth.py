import aiohttp, secrets, logging, jwt
from typing import Optional, Tuple
from datetime import datetime, timedelta
logger = logging.getLogger(__name__)
class SpotifyAuthService:
    def __init__(self, client_id: str, client_secret: str, redirect_uri: str, jwt_secret: str):
        self.client_id = client_id
        self.client_secret = client_secret
        self.redirect_uri = redirect_uri
        self.jwt_secret = jwt_secret
        self.auth_url = "https://accounts.spotify.com/authorize"
        self.token_url = "https://accounts.spotify.com/api/token"
        self._state_cache: dict[str, str] = {}
    def generate_auth_url(self) -> Tuple[str, str]:
        state = secrets.token_urlsafe(32)
        self._state_cache[state] = datetime.now().isoformat()
        scopes = ["user-read-private", "user-read-email", "user-top-read"]
        auth_url = (f"{self.auth_url}?client_id={self.client_id}&response_type=code&"
            f"redirect_uri={self.redirect_uri}&state={state}&scope={' '.join(scopes)}")
        return auth_url, state
    def validate_state(self, state: str) -> bool:
        if state not in self._state_cache:
            return False
        created_at = datetime.fromisoformat(self._state_cache[state])
        if datetime.now() - created_at > timedelta(minutes=10):
            del self._state_cache[state]
            return False
        del self._state_cache[state]
        return True
    async def exchange_code_for_tokens(self, code: str) -> Optional[dict]:
        try:
            async with aiohttp.ClientSession() as session:
                data = {"grant_type": "authorization_code", "code": code,
                    "redirect_uri": self.redirect_uri, "client_id": self.client_id,
                    "client_secret": self.client_secret}
                async with session.post(self.token_url, data=data) as response:
                    return await response.json() if response.status == 200 else None
        except Exception as e:
            logger.error(f"Error exchanging code: {e}")
            return None
    async def refresh_access_token(self, refresh_token: str) -> Optional[dict]:
        try:
            async with aiohttp.ClientSession() as session:
                data = {"grant_type": "refresh_token", "refresh_token": refresh_token,
                    "client_id": self.client_id, "client_secret": self.client_secret}
                async with session.post(self.token_url, data=data) as response:
                    return await response.json() if response.status == 200 else None
        except Exception as e:
            logger.error(f"Error refreshing token: {e}")
            return None
    def create_jwt_token(self, user_id: str, refresh_token: str) -> str:
        payload = {"user_id": user_id, "refresh_token": refresh_token,
            "exp": datetime.utcnow() + timedelta(days=30), "iat": datetime.utcnow()}
        return jwt.encode(payload, self.jwt_secret, algorithm="HS256")
    def verify_jwt_token(self, token: str) -> Optional[dict]:
        try:
            return jwt.decode(token, self.jwt_secret, algorithms=["HS256"])
        except jwt.ExpiredSignatureError:
            logger.warning("JWT expired")
            return None
        except jwt.InvalidTokenError as e:
            logger.warning(f"Invalid JWT: {e}")
            return None
