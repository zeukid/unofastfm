import React from 'react';
import { useAuth } from '../context/AuthContext';
import '../styles/Header.css';

const Header = () => {
  const { isAuthenticated, user, login, logout } = useAuth();

  return (
    <header className="header">
      <div className="header-content">
        <h1 className="logo">🎙️ UnoFastFM</h1>
        <div className="auth-section">
          {isAuthenticated ? (
            <div className="user-info">
              <span className="user-name">{user?.user_id || 'User'}</span>
              <button className="btn-logout" onClick={logout}>
                Logout
              </button>
            </div>
          ) : (
            <button className="btn-login" onClick={login}>
              Connect Spotify
            </button>
          )}
        </div>
      </div>
    </header>
  );
};

export default Header;
