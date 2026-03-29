import React, { useState, useRef, useEffect } from 'react';
import { radioService } from '../services/api';
import '../styles/RadioPlayer.css';

const RadioPlayer = () => {
  const [isPlaying, setIsPlaying] = useState(false);
  const [currentTrack, setCurrentTrack] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const audioRef = useRef(null);

  useEffect(() => {
    const fetchStatus = async () => {
      try {
        const status = await radioService.getStatus();
        setCurrentTrack(status.current_track);
      } catch (err) {
        console.error('Error fetching status:', err);
        setError('Failed to load radio status');
      }
    };

    fetchStatus();
  }, []);

  const handlePlay = async () => {
    try {
      setIsLoading(true);
      setError(null);

      const audioBlob = await radioService.getStream();
      const audioUrl = URL.createObjectURL(audioBlob);

      if (audioRef.current) {
        audioRef.current.src = audioUrl;
        audioRef.current.play();
        setIsPlaying(true);
      }

      await radioService.play();
    } catch (err) {
      console.error('Error playing radio:', err);
      setError('Failed to play radio. Please check your authentication.');
      setIsPlaying(false);
    } finally {
      setIsLoading(false);
    }
  };

  const handlePause = async () => {
    try {
      if (audioRef.current) {
        audioRef.current.pause();
      }
      setIsPlaying(false);
      await radioService.pause();
    } catch (err) {
      console.error('Error pausing radio:', err);
      setError('Failed to pause radio');
    }
  };

  const handleNext = async () => {
    try {
      setIsLoading(true);
      setError(null);

      const result = await radioService.next();

      const audioBlob = await radioService.getStream();
      const audioUrl = URL.createObjectURL(audioBlob);

      if (audioRef.current) {
        audioRef.current.src = audioUrl;
        if (isPlaying) {
          audioRef.current.play();
        }
      }

      const status = await radioService.getStatus();
      setCurrentTrack(status.current_track);
    } catch (err) {
      console.error('Error skipping to next:', err);
      setError('Failed to skip track');
    } finally {
      setIsLoading(false);
    }
  };

  const handleAudioEnd = async () => {
    try {
      const audioBlob = await radioService.getStream();
      const audioUrl = URL.createObjectURL(audioBlob);

      if (audioRef.current) {
        audioRef.current.src = audioUrl;
        audioRef.current.play();
      }

      const status = await radioService.getStatus();
      setCurrentTrack(status.current_track);
    } catch (err) {
      console.error('Error loading next stream:', err);
      setIsPlaying(false);
    }
  };

  return (
    <div className="radio-player">
      <div className="player-card">
        {currentTrack && (
          <div className="track-info">
            {currentTrack.image_url && (
              <img src={currentTrack.image_url} alt={currentTrack.name} className="album-art" />
            )}
            <div className="track-details">
              <h2 className="track-name">{currentTrack.name}</h2>
              <p className="artist-name">{currentTrack.artist}</p>
              <p className="album-name">{currentTrack.album}</p>
            </div>
          </div>
        )}

        <audio ref={audioRef} onEnded={handleAudioEnd} />

        <div className="controls">
          <button
            className="btn btn-prev"
            onClick={handleNext}
            disabled={isLoading}
            title="Skip to next"
          >
            ⏭️
          </button>

          {!isPlaying ? (
            <button
              className="btn btn-play"
              onClick={handlePlay}
              disabled={isLoading}
              title="Play"
            >
              {isLoading ? '⏳' : '▶️'}
            </button>
          ) : (
            <button
              className="btn btn-pause"
              onClick={handlePause}
              disabled={isLoading}
              title="Pause"
            >
              ⏸️
            </button>
          )}

          <button
            className="btn btn-next"
            onClick={handleNext}
            disabled={isLoading}
            title="Next track"
          >
            ⏭️
          </button>
        </div>

        {error && <div className="error-message">{error}</div>}
        {isLoading && <div className="loading-message">Loading...</div>}
      </div>
    </div>
  );
};

export default RadioPlayer;
