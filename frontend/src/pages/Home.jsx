import React from 'react';
import { useAuth } from '../context/AuthContext';
import RadioPlayer from '../components/RadioPlayer';
import '../styles/Home.css';

const Home = () => {
  const { isAuthenticated, loading, login } = useAuth();

  if (loading) {
    return (
      <div className="home-container">
        <div className="loading">Loading...</div>
      </div>
    );
  }

  if (!isAuthenticated) {
    return (
      <div className="home-container">
        <div className="login-section">
          <h2>Welcome to UnoFastFM</h2>
          <p>Your AI-powered music and news radio station</p>
          <p className="description">
            UnoFastFM combines curated news headlines with your favorite Spotify tracks.
            Powered by AI, every newscast is delivered by a radio jockey with personality.
          </p>
          <button className="btn-spotify-login" onClick={login}>
            📻 Connect with Spotify to Start
          </button>
          <div className="features">
            <div className="feature">
              <h3>🗞️ AI News</h3>
              <p>Personalized news delivered with personality</p>
            </div>
            <div className="feature">
              <h3>🎵 Your Music</h3>
              <p>Play your top Spotify tracks</p>
            </div>
            <div className="feature">
              <h3>🎙️ Radio DJ</h3>
              <p>Smart announcements between songs</p>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="home-container">
      <div className="radio-section">
        <h2>Now Playing</h2>
        <RadioPlayer />
      </div>
    </div>
  );
};

export default Home;
