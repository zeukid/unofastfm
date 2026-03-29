import logging
from app.models.radio import RadioState, SpotifyTrack
logger = logging.getLogger(__name__)
class RadioStateService:
    def __init__(self):
        self.state = RadioState()
    def initialize_queue(self, tracks: list[SpotifyTrack]):
        self.state.songs_queue = tracks
        self.state.current_song_index = 0
        self.state.songs_played_count = 0
        self.state.is_playing = False
        logger.info(f"Radio queue initialized with {len(tracks)} tracks")
    def start_playback(self):
        if not self.state.songs_queue:
            logger.warning("Cannot start playback: queue is empty")
            return False
        self.state.is_playing = True
        return True
    def stop_playback(self):
        self.state.is_playing = False
    def get_current_track(self) -> SpotifyTrack | None:
        if not self.state.songs_queue or self.state.current_song_index >= len(self.state.songs_queue):
            return None
        return self.state.songs_queue[self.state.current_song_index]
    def get_next_track(self) -> SpotifyTrack | None:
        next_index = self.state.current_song_index + 1
        return self.state.songs_queue[next_index] if next_index < len(self.state.songs_queue) else None
    def advance_track(self):
        self.state.current_song_index += 1
        self.state.songs_played_count += 1
        logger.info(f"Advanced to track {self.state.current_song_index + 1}")
    def should_play_news(self) -> bool:
        return self.state.songs_played_count > 0 and self.state.songs_played_count % self.state.next_news_at_song == 0
    def get_status(self) -> dict:
        current = self.get_current_track()
        return {"is_playing": self.state.is_playing, "current_song_index": self.state.current_song_index,
            "songs_played_count": self.state.songs_played_count, "total_songs": len(self.state.songs_queue),
            "should_play_news": self.should_play_news(),
            "current_track": {"name": current.name, "artist": current.artist, "album": current.album,
                "image_url": current.image_url} if current else None}
    def reset(self):
        self.state.reset()
        logger.info("Radio state reset")
