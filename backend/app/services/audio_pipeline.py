import logging, io
from typing import Optional
from app.services.llm import LLMService
from app.services.tts import TTSService
from app.models.radio import SpotifyTrack
logger = logging.getLogger(__name__)
class AudioPipelineService:
    def __init__(self, llm_service: LLMService, tts_service: TTSService):
        self.llm = llm_service
        self.tts = tts_service
    async def generate_newscast_audio(self, news_items: list[dict]) -> Optional[bytes]:
        try:
            newscast_text = await self.llm.generate_newscast(news_items)
            if not newscast_text:
                logger.warning("LLM failed to generate newscast text")
                return None
            audio_bytes = await self.tts.synthesize_speech(newscast_text)
            return audio_bytes
        except Exception as e:
            logger.error(f"Error generating newscast audio: {e}")
            return None
    async def generate_announcement_audio(self, current_song: SpotifyTrack,
                                         previous_song: Optional[SpotifyTrack] = None) -> Optional[bytes]:
        try:
            announcement_text = await self.llm.generate_announcement(
                current_song=current_song.name, artist=current_song.artist,
                previous_song=previous_song.name if previous_song else None,
                previous_artist=previous_song.artist if previous_song else None)
            if not announcement_text:
                logger.warning("LLM failed to generate announcement text")
                return None
            audio_bytes = await self.tts.synthesize_speech(announcement_text)
            return audio_bytes
        except Exception as e:
            logger.error(f"Error generating announcement audio: {e}")
            return None
    async def combine_audio_streams(self, audio_chunks: list[bytes]) -> bytes:
        combined = io.BytesIO()
        for chunk in audio_chunks:
            if chunk:
                combined.write(chunk)
        return combined.getvalue()
