from fastapi import FastAPI, HTTPException, status, Cookie, Response
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
import logging
from app.config import (FRONTEND_URL, AWS_REGION, BEDROCK_MODEL_ID, SPOTIFY_CLIENT_ID,
    SPOTIFY_CLIENT_SECRET, SPOTIFY_REDIRECT_URI, JWT_SECRET, NEWSAPI_KEY,
    POLLY_VOICE_ID, POLLY_ENGINE, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY)
from app.services.llm import LLMService
from app.services.tts import TTSService
from app.services.news import NewsService
from app.services.spotify_auth import SpotifyAuthService
from app.services.spotify_api import SpotifyAPIService
from app.services.audio_pipeline import AudioPipelineService
from app.services.radio_state import RadioStateService
from app.utils.logger import setup_logging
from app.utils.error_handlers import (handle_spotify_auth_error, handle_audio_generation_error,
    handle_invalid_request_error)
setup_logging()
logger = logging.getLogger(__name__)
app = FastAPI(title="UnoFastFM Radio API", description="FastAPI backend for AI-powered radio",
    version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=[FRONTEND_URL], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"])
llm_service = LLMService(region=AWS_REGION, model_id=BEDROCK_MODEL_ID)
tts_service = TTSService(region=AWS_REGION, voice_id=POLLY_VOICE_ID, engine=POLLY_ENGINE)
news_service = NewsService(api_key=NEWSAPI_KEY)
spotify_auth_service = SpotifyAuthService(client_id=SPOTIFY_CLIENT_ID,
    client_secret=SPOTIFY_CLIENT_SECRET, redirect_uri=SPOTIFY_REDIRECT_URI, jwt_secret=JWT_SECRET)
spotify_api_service = SpotifyAPIService()
audio_pipeline = AudioPipelineService(llm_service=llm_service, tts_service=tts_service)
radio_state = RadioStateService()
current_spotify_user = None



@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "UnoFastFM Radio API"}


@app.get("/api/config")
async def get_config():
    return {"frontend_url": FRONTEND_URL, "polly_voice": POLLY_VOICE_ID, "news_interval_songs": 3}
@app.get("/api/auth/spotify/login")
async def spotify_login():
    try:
        auth_url, state = spotify_auth_service.generate_auth_url()
        return {"auth_url": auth_url}
    except Exception as e:
        logger.error(f"Error generating auth URL: {e}")
        raise handle_spotify_auth_error("Failed to generate authorization URL")
@app.get("/api/auth/spotify/callback")
async def spotify_callback(code: str, state: str, response: Response):
    try:
        global current_spotify_user
        if not spotify_auth_service.validate_state(state):
            raise handle_invalid_request_error("Invalid state token")
        token_data = await spotify_auth_service.exchange_code_for_tokens(code)
        if not token_data:
            raise handle_spotify_auth_error("Failed to exchange authorization code")
        user_profile = await spotify_api_service.get_user_profile(token_data["access_token"])
        if not user_profile:
            raise handle_spotify_auth_error("Failed to retrieve user profile")
        jwt_token = spotify_auth_service.create_jwt_token(user_id=user_profile["id"],
            refresh_token=token_data["refresh_token"])
        response.set_cookie(key="spotify_auth", value=jwt_token, httponly=True, secure=False,
            samesite="lax", max_age=30*24*60*60)
        tracks = await spotify_api_service.get_user_top_tracks(
            access_token=token_data["access_token"], time_range="short_term", limit=50)
        if tracks:
            radio_state.initialize_queue(tracks)
            logger.info(f"Initialized radio with {len(tracks)} tracks for {user_profile['id']}")
        current_spotify_user = {
            "user_id": user_profile["id"],
            "display_name": user_profile.get("display_name", "User"),
            "access_token": token_data["access_token"],
            "refresh_token": token_data["refresh_token"],
        }
        return {"redirect_to": FRONTEND_URL, "status": "authenticated"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in Spotify callback: {e}")
        raise handle_spotify_auth_error(f"Authentication failed: {str(e)}")
@app.get("/api/auth/spotify/check")
async def check_spotify_auth(spotify_auth: str = Cookie(None)):
    try:
        if not spotify_auth:
            return {"authenticated": False, "user": None}
        payload = spotify_auth_service.verify_jwt_token(spotify_auth)
        if not payload:
            return {"authenticated": False, "user": None}
        return {"authenticated": True, "user": {"user_id": payload.get("user_id")}}
    except Exception as e:
        logger.error(f"Error checking auth: {e}")
        return {"authenticated": False, "user": None}
@app.get("/api/radio/stream")
async def get_radio_stream(spotify_auth: str = Cookie(None)):
    try:
        if not spotify_auth:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
        payload = spotify_auth_service.verify_jwt_token(spotify_auth)
        if not payload:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication expired")
        if not radio_state.state.songs_queue:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No songs in queue")
        audio_chunks = []
        if radio_state.should_play_news():
            headlines = await news_service.get_top_headlines(country="us", category=None, limit=3)
            if headlines:
                newscast_audio = await audio_pipeline.generate_newscast_audio(headlines)
                if newscast_audio:
                    audio_chunks.append(newscast_audio)
                    logger.info("Added newscast to stream")
        current_track = radio_state.get_current_track()
        if current_track:
            announcement_audio = await audio_pipeline.generate_announcement_audio(
                current_song=current_track, previous_song=None)
            if announcement_audio:
                audio_chunks.append(announcement_audio)
                logger.info(f"Added announcement for {current_track.name}")
        radio_state.advance_track()
        if audio_chunks:
            combined_audio = await audio_pipeline.combine_audio_streams(audio_chunks)
            return StreamingResponse(iter([combined_audio]), media_type="audio/mpeg",
                headers={"Content-Disposition": "inline"})
        else:
            raise handle_audio_generation_error("Failed to generate audio stream")
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating radio stream: {e}")
        raise handle_audio_generation_error(f"Failed to generate stream: {str(e)}")
@app.post("/api/radio/play")
async def play_radio(spotify_auth: str = Cookie(None)):
    try:
        if not spotify_auth:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
        if not radio_state.start_playback():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot start playback")
        return {"status": "playing"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error starting playback: {e}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
@app.post("/api/radio/pause")
async def pause_radio(spotify_auth: str = Cookie(None)):
    try:
        if not spotify_auth:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
        radio_state.stop_playback()
        return {"status": "paused"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error pausing playback: {e}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
@app.post("/api/radio/next")
async def skip_to_next(spotify_auth: str = Cookie(None)):
    try:
        if not spotify_auth:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
        radio_state.advance_track()
        current = radio_state.get_current_track()
        return {"status": "skipped", "current_track": {
            "name": current.name if current else None,
            "artist": current.artist if current else None}}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error skipping track: {e}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
@app.get("/api/radio/status")
async def get_radio_status(spotify_auth: str = Cookie(None)):
    try:
        if not spotify_auth:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
        return radio_state.get_status()
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting radio status: {e}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
