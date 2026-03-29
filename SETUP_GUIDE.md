# SETUP_GUIDE.md - Step-by-Step Setup Instructions

## Prerequisites Checklist

- [ ] Python 3.9 or higher installed
- [ ] Node.js 16+ and npm installed
- [ ] AWS Account with billing enabled
- [ ] Spotify Developer Account
- [ ] NewsAPI account

## Step 1: Clone or Navigate to Project

```bash
cd c:\Users\user\Downloads\unofastfm
```

## Step 2: AWS Setup

### 2.1 Create IAM User for Development

1. Go to [AWS IAM Console](https://console.aws.amazon.com/iam/home)
2. Create a new user named `unofastfm-dev`
3. Attach policies:
   - `AmazonBedrockFullAccess`
   - `AmazonPollyFullAccess`
4. Generate Access Keys (copy Key ID and Secret)

### 2.2 Request Bedrock Model Access

1. Go to [Bedrock Console](https://console.aws.amazon.com/bedrock/home)
2. Click "Model Access"
3. Request access to `Meta Llama 2 Chat 13B`
4. Wait for approval (usually instant)

## Step 3: Spotify Setup

### 3.1 Create Spotify Application

1. Visit [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Log in or create account
3. Accept terms and create an app
4. Name: "UnoFastFM Dev"
5. Accept terms and create app
6. You'll see:
   - **Client ID**
   - **Client Secret** (keep secret!)

### 3.2 Configure Redirect URI

1. In your app settings on Spotify Dashboard
2. Add Redirect URI: `http://localhost:8000/api/auth/spotify/callback`
3. Save

## Step 4: Get NewsAPI Key

1. Visit [NewsAPI.org](https://newsapi.org/)
2. Sign up for free
3. Copy your API key

## Step 5: Backend Setup

### 5.1 Navigate to Backend
```bash
cd backend
```

### 5.2 Create Virtual Environment
```powershell
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 5.3 Install Dependencies
```bash
pip install -r requirements.txt
```

### 5.4 Create .env File
```bash
cp .env.example .env
```

### 5.5 Fill in .env File

Open `backend/.env` and fill in your credentials:

```env
# From AWS IAM
AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE
AWS_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
AWS_REGION=us-east-1

# Bedrock Model (should match what you requested)
BEDROCK_MODEL_ID=meta.llama2-13b-chat-v1

# From NewsAPI
NEWSAPI_KEY=your_newsapi_key_here

# From Spotify Dashboard
SPOTIFY_CLIENT_ID=your_spotify_client_id
SPOTIFY_CLIENT_SECRET=your_spotify_secret
SPOTIFY_REDIRECT_URI=http://localhost:8000/api/auth/spotify/callback

# Create a random secret (generate with: python -c "import secrets; print(secrets.token_urlsafe(32))")
JWT_SECRET=your_random_jwt_secret_here_minimum_32_chars

# App Settings
FRONTEND_URL=http://localhost:5173
DEBUG=True
```

### 5.6 Test Backend Startup
```bash
python main.py
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

Visit http://localhost:8000/docs to verify API docs load ✅

Press CTRL+C to stop

## Step 6: Frontend Setup

### 6.1 Open New Terminal, Navigate to Frontend
```bash
cd frontend
```

### 6.2 Install Dependencies
```bash
npm install
```

This will download and install all React/Vite dependencies (~500MB)

### 6.3 Start Development Server
```bash
npm run dev
```

Expected output:
```
  VITE v5.0.0  ready in 123 ms

  ➜  Local:   http://localhost:5173/
  ➜  press h to show help
```

## Step 7: Test the Application

### 7.1 Open in Browser
- Go to http://localhost:5173

### 7.2 You Should See
- Purple gradient background
- "Welcome to UnoFastFM" heading
- "Connect Spotify" button
- Feature icons

### 7.3 Test Authentication
1. Click "Connect Spotify" button
2. You'll be redirected to Spotify login
3. Log in with your Spotify account
4. Authorize the app
5. Should redirect back to localhost:5173
6. Should see "Now Playing" section with radio player

### 7.4 Test Radio Playback
1. Click the ▶️ play button
2. Should see "Loading..." briefly
3. Audio should start playing (30-60 seconds of audio)
4. Audio includes:
   - Announcement/newscast if it's time
   - DJ-style intro for next song
5. When audio ends, next segment should auto-load

## Troubleshooting Initial Setup

### Python Install Issue
```bash
# Check Python version
python --version

# If not found, ensure Python is added to PATH
# Or use full path: C:\Program Files\Python311\python.exe
```

### Virtual Environment Not Activating
```bash
# If scripts don't run, try:
python -m venv venv  # Create fresh
pip install --upgrade pip
```

### npm Dependencies Won't Install
```bash
# Clear npm cache
npm cache clean --force
npm install

# If still issues, try yarn
npm install -g yarn
yarn install
```

### Backend Won't Start
```bash
# Check if port 8000 is in use
# Windows:
netstat -ano | findstr :8000

# If in use, change port in main.py:
# uvicorn.run(app, host="0.0.0.0", port=8001)
```

### Frontend Won't Start
```bash
# Port 5173 might be in use
# Change in vite.config.js:
# server: { port: 5174 }

# Then update FRONTEND_URL in backend .env:
# FRONTEND_URL=http://localhost:5174
```

### AWS Credentials Error
```
botocore.exceptions.NoCredentialsFound: Unable to locate credentials
```

Solutions:
1. Verify .env file has correct keys
2. Check keys are valid (not typo'd)
3. Verify user has Bedrock/Polly permissions
4. If using AWS CLI, ensure configured: `aws configure`

### Spotify Auth Fails
**Error**: "Invalid state token"
- Ensure SPOTIFY_REDIRECT_URI matches Spotify Dashboard
- Check FRONTEND_URL is correct

**Error**: "Failed to exchange code"
- Verify SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET
- Ensure they're from the correct Spotify app

### No Audio Output
1. Check browser console (F12) for errors
2. Check backend logs for errors
3. Ensure AWS credentials are valid
4. Verify Bedrock models are enabled in AWS console

## Verification Checklist

After setup, verify each component:

- [ ] `python main.py` runs without errors
- [ ] http://localhost:8000/docs loads FastAPI Swagger UI
- [ ] `npm run dev` starts frontend without errors
- [ ] http://localhost:5173 loads with purple background
- [ ] "Connect Spotify" button is clickable
- [ ] Clicking login redirects to Spotify
- [ ] After auth, redirects back to app
- [ ] "Now Playing" section appears
- [ ] Play button triggers Polly/Bedrock audio generation
- [ ] Audio plays from browser speakers
- [ ] No errors in browser console (F12)
- [ ] No errors in backend terminal

## Next Steps

Once verified:
1. Review `README.md` for API documentation
2. Check [configuration section](./README.md#configuration) for customization
3. Start exploring the codebase
4. Build features on top

---

**Stuck?** Check the troubleshooting section above or review error messages carefully - they usually point to the issue!
