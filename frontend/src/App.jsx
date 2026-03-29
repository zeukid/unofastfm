import React from 'react';
import Header from './components/Header';
import Home from './pages/Home';
import { AuthProvider } from './context/AuthContext';
import './App.css';

function App() {
  return (
    <AuthProvider>
      <div className="app">
        <Header />
        <main className="main-content">
          <Home />
        </main>
        <footer className="footer">
          <p>UnoFastFM © 2024 | Powered by FastAPI, React, AWS Bedrock & Polly</p>
        </footer>
      </div>
    </AuthProvider>
  );
}

export default App;
