import pytest
from app.services.radio_state import RadioStateService
from app.models.radio import SpotifyTrack
@pytest.fixture
def radio_state():
    return RadioStateService()
@pytest.fixture
def sample_tracks():
    return [SpotifyTrack(id="1", name="Song 1", artist="Artist 1", album="Album 1",
                preview_url="http://example.com/preview1.mp3", image_url="http://example.com/image1.jpg",
                external_url="http://spotify.com/track/1"),
            SpotifyTrack(id="2", name="Song 2", artist="Artist 2", album="Album 2",
                preview_url="http://example.com/preview2.mp3", image_url="http://example.com/image2.jpg",
                external_url="http://spotify.com/track/2")]
def test_initialize_queue(radio_state, sample_tracks):
    radio_state.initialize_queue(sample_tracks)
    assert radio_state.state.songs_queue == sample_tracks
    assert radio_state.state.current_song_index == 0
def test_start_playback(radio_state, sample_tracks):
    radio_state.initialize_queue(sample_tracks)
    assert radio_state.start_playback() is True
    assert radio_state.state.is_playing is True
def test_advance_track(radio_state, sample_tracks):
    radio_state.initialize_queue(sample_tracks)
    radio_state.advance_track()
    assert radio_state.state.current_song_index == 1
    assert radio_state.state.songs_played_count == 1
def test_should_play_news(radio_state, sample_tracks):
    radio_state.initialize_queue(sample_tracks)
    assert radio_state.should_play_news() is False
    radio_state.state.songs_played_count = 3
    assert radio_state.should_play_news() is True
