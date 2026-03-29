from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime
@dataclass
class SpotifyTrack:
    id: str
    name: str
    artist: str
    album: str
    preview_url: Optional[str]
    image_url: Optional[str]
    external_url: str
@dataclass
class RadioState:
    is_playing: bool = False
    current_song_index: int = 0
    songs_queue: List[SpotifyTrack] = field(default_factory=list)
    songs_played_count: int = 0
    next_news_at_song: int = 3
    last_news_generated_at: Optional[datetime] = None
    playback_position_seconds: float = 0.0
    def reset(self):
        self.is_playing = False
        self.current_song_index = 0
        self.songs_played_count = 0
        self.last_news_generated_at = None
        self.playback_position_seconds = 0.0
@dataclass
class SpotifyUser:
    user_id: str
    display_name: str
    access_token: str
    refresh_token: str
    expires_at: datetime
