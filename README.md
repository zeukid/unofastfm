# UnoFastFM - AI-Powered Music & News Radio

A FastAPI + React/Vite web application that combines AI-generated news broadcasts with Spotify music streaming. The backend generates personalized newscast audio using AWS services (Bedrock LLM, Polly TTS) and news headlines, while the frontend provides a modern radio player interface.

## Features

- 🎙️ **AI News Broadcaster**: Uses AWS Bedrock (Llama 2) to generate engaging newscast scripts styled like a radio DJ
- 🔊 **Voice Synthesis**: AWS Polly converts generated text to natural-sounding speech
- 🎵 **Spotify Integration**: Streams user's top tracks with seamless authentication
- 📰 **News Headlines**: Fetches current news from NewsAPI
- 🔐 **Secure Auth**: Spotify OAuth with JWT tokens stored in HTTP-only cookies
- 💾 **Session Persistence**: User authentication persists across page reloads
- ⚡ **Modern UI**: React + Vite frontend with responsive design and Context API state management

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    UnoFastFM System                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Frontend (React + Vite)          Backend (FastAPI)        │
│  ├─ RadioPlayer Component         ├─ Audio Pipeline        │
│  ├─ Auth Context                  │   ├─ LLM Service       │
│  ├─ API Client                    │   ├─ TTS Service       │
│  └─ Responsive Design             │   └─ Radio State       │
│                                   │                        │
│                                   ├─ Auth Routes           │
│                                   │   └─ Spotify OAuth     │
│                                   │                        │
│                                   ├─ Radio Routes          │
│                                   │   ├─ /stream           │
│                                   │   ├─ /play             │
│                                   │   └─ /status           │
│                                   │                        │
│                                   └─ Services             │
│                                       ├─ NewsAPI          │
│                                       ├─ Spotify API      │
│                                       ├─ AWS Bedrock      │
│                                       └─ AWS Polly        │
└─────────────────────────────────────────────────────────────┘
```

## Tech Stack

### Backend
- **Framework**: FastAPI
- **Server**: Uvicorn
- **AWS Services**: 
  - Bedrock (Llama 2 LLM)
  - Polly (Text-to-Speech)
- **Authentication**: JWT + HTTP-only Cookies
- **External APIs**: NewsAPI, Spotify API

### Frontend
- **Framework**: React 18
- **Builder**: Vite
- **State Management**: Context API
- **HTTP Client**: Axios
- **Styling**: CSS3 with gradients and animations

## Prerequisites

- Python 3.9+
- Node.js 16+ and npm
- AWS Account with:
  - Bedrock access (Llama 2 model)
  - Polly enabled
- Spotify Developer Account
- NewsAPI key

## Setup & Installation

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env with your credentials
# - AWS_ACCESS_KEY_ID
# - AWS_SECRET_ACCESS_KEY
# - NEWSAPI_KEY
# - SPOTIFY_CLIENT_ID
# - SPOTIFY_CLIENT_SECRET
# - JWT_SECRET (generate a random secret)
```

### 2. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create .env file (optional for frontend)
# Frontend reads API_BASE from vite.config.js proxy
```

### 3. Get Required Credentials

#### AWS Bedrock & Polly
1. Go to [AWS Console](https://console.aws.amazon.com/)
2. Create IAM user with Bedrock and Polly permissions
3. Generate access keys and add to `.env`
4. Request access to Bedrock models (if first time)

#### Spotify API
1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Create a new application
3. Copy Client ID and Secret to `.env`
4. Add redirect URI: `http://localhost:8000/api/auth/spotify/callback`

#### NewsAPI
1. Go to [NewsAPI.org](https://newsapi.org/)
2. Sign up and copy your API key to `.env`

## Running the Application

### Start Backend (Terminal 1)
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python main.py
```

The backend will start on `http://localhost:8000`
- API docs available at `http://localhost:8000/docs`

### Start Frontend (Terminal 2)
```bash
cd frontend
npm run dev
```

The frontend will start on `http://localhost:5173`

## Usage

1. **Open the app**: Navigate to `http://localhost:5173`
2. **Authenticate**: Click "Connect Spotify" button
3. **Authorize**: Log in with your Spotify account and authorize the app
4. **Play**: The app will fetch your top 50 Spotify tracks
5. **Listen**: Click the play button to start the radio
   - Newscast + announcements play automatically
   - News appears every 3 songs
   - Click next/skip to advance tracks

## API Endpoints

### Authentication
- `GET /api/auth/spotify/login` - Get Spotify authorization URL
- `GET /api/auth/spotify/callback` - Spotify OAuth callback (handles redirect)
- `GET /api/auth/spotify/check` - Check authentication status

### Radio
- `GET /api/radio/stream` - Get audio stream (30-60 seconds)
- `POST /api/radio/play` - Start playback
- `POST /api/radio/pause` - Pause playback
- `POST /api/radio/next` - Skip to next track
- `GET /api/radio/status` - Get current radio status

### Utilities
- `GET /health` - Health check
- `GET /api/config` - Get app configuration

## Project Structure

```
unofastfm/
├── backend/
│   ├── main.py                 # FastAPI entry point
│   ├── requirements.txt         # Python dependencies
│   ├── .env.example            # Environment variables template
│   └── app/
│       ├── config.py           # Configuration loader
│       ├── models/
│       │   └── radio.py        # Data models
│       ├── services/
│       │   ├── llm.py         # Bedrock LLM integration
│       │   ├── tts.py         # Polly TTS integration
│       │   ├── news.py        # NewsAPI integration
│       │   ├── spotify_auth.py # Spotify OAuth
│       │   ├── spotify_api.py  # Spotify API calls
│       │   ├── audio_pipeline.py # Audio generation
│       │   └── radio_state.py  # Radio state management
│       └── utils/
│           ├── error_handlers.py
│           └── logger.py
├── frontend/
│   ├── package.json            # Node dependencies
│   ├── vite.config.js          # Vite configuration
│   ├── index.html              # HTML entry point
│   └── src/
│       ├── main.jsx            # React entry point
│       ├── App.jsx             # Main app component
│       ├── context/
│       │   └── AuthContext.jsx # Authentication state
│       ├── pages/
│       │   └── Home.jsx        # Home page
│       ├── components/
│       │   ├── Header.jsx      # Header with auth
│       │   └── RadioPlayer.jsx # Radio player UI
│       ├── services/
│       │   └── api.js          # API client
│       └── styles/
│           ├── index.css       # Global styles
│           ├── Header.css      # Header styles
│           ├── Home.css        # Home page styles
│           └── RadioPlayer.css # Player styles
└── README.md                    # This file
```

## Configuration

### Radio Schedule
Edit `backend/app/config.py`:
```python
NEWS_INTERVAL_SONGS = 3        # Play news every N songs
NEWS_DURATION_SECONDS = 60     # Target newscast length
SONG_PREVIEW_DURATION_SECONDS = 30
```

### Polly Voice
```python
POLLY_VOICE_ID = "Joanna"      # Voice ID (Joanna is cheapest)
POLLY_ENGINE = "standard"      # "standard" or "neural"
```

### Bedrock Model
```python
BEDROCK_MODEL_ID = "meta.llama2-13b-chat-v1"  # Can be changed to other available models
```

## Testing

### Backend Tests
```bash
cd backend
pytest tests/
```

### Frontend Tests
```bash
cd frontend
npm run test
```

## Troubleshooting

### "Bedrock model not available" error
- Ensure Bedrock models are enabled in your AWS region
- Check IAM permissions include Bedrock invoke model

### "Spotify authentication failed"
- Verify Client ID and Secret are correct
- Ensure redirect URI matches in Spotify Dashboard
- Check that FRONTEND_URL environment variable is set correctly

### "No audio output"
- Check AWS Polly has permission to synthesize speech
- Verify browser allows audio autoplay
- Check browser console for CORS errors

### CORS errors
- Ensure FRONTEND_URL in `.env` matches your frontend URL
- Verify backend CORS configuration includes frontend origin

## Performance Notes

- **First load**: First Bedrock/Polly request may take 5-10 seconds
- **Audio generation**: Each newscast/announcement takes 2-5 seconds
- **Spotify API**: User's top tracks fetched once on login
- **Cost**: Monitor AWS CloudWatch for Bedrock/Polly usage (charges per request)

## Future Enhancements

- [ ] Database integration (PostgreSQL) for user preferences, history
- [ ] Caching layer (Redis) for news and audio segments
- [ ] Advanced audio mixing (crossfade, EQ)
- [ ] Custom news categories (user can select news topics)
- [ ] Playlist generation recommendations
- [ ] Mobile app (React Native)
- [ ] Production deployment (Docker, Kubernetes)
- [ ] Advanced LLM prompts for multi-segment newscasts
- [ ] Real-time Spotify playback integration (requires premium)
- [ ] User preferences/settings UI

## License

MIT License - Feel free to use for personal/commercial projects

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review AWS CloudWatch logs
3. Check browser console for frontend errors
4. Enable DEBUG mode in `.env` for verbose logging

---

**Built with ❤️ using FastAPI, React, and AWS services**
