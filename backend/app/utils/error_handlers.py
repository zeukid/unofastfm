import logging
from fastapi import HTTPException, status
from pydantic import BaseModel
logger = logging.getLogger(__name__)
class ErrorResponse(BaseModel):
    error: str
    message: str
    status_code: int
class SpotifyAuthException(Exception):
    pass
class AudioGenerationException(Exception):
    pass
def handle_spotify_auth_error(detail: str) -> HTTPException:
    logger.error(f"Spotify auth error: {detail}")
    return HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=detail)
def handle_audio_generation_error(detail: str) -> HTTPException:
    logger.error(f"Audio generation error: {detail}")
    return HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=detail)
def handle_invalid_request_error(detail: str) -> HTTPException:
    logger.error(f"Invalid request: {detail}")
    return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)
