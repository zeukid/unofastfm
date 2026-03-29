# QUICK_REFERENCE.md - Developer Quick Start

## 🚀 30-Second Start

### Terminal 1 - Backend
```bash
cd backend
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python main.py
# Runs on http://localhost:8000
```

### Terminal 2 - Frontend
```bash
cd frontend
npm install
npm run dev
# Runs on http://localhost:5173
```

---

## 🔑 Required Credentials

### Create `.env` file in `backend/`:
```env
AWS_ACCESS_KEY_ID=xxxxx
AWS_SECRET_ACCESS_KEY=xxxxx
NEWSAPI_KEY=xxxxx
SPOTIFY_CLIENT_ID=xxxxx
SPOTIFY_CLIENT_SECRET=xxxxx
JWT_SECRET=generate_random_string_min_32_chars
```

**Don't have these?** → See `SETUP_GUIDE.md`

---

## 📁 Project Structure

```
unofastfm/
├── backend/              # Python FastAPI app
│   ├── main.py          # Entry point
│   ├── app/services/    # Business logic
│   └── tests/           # Unit tests
├── frontend/            # React+Vite app
│   ├── src/components/  # React components
│   └── src/styles/      # CSS styling
└── README.md            # Full docs
```

---

## 🔗 Important URLs

- Frontend: **http://localhost:5173**
- Backend API: **http://localhost:8000**
- API Docs: **http://localhost:8000/docs** (Swagger UI)
- Spotify OAuth: https://accounts.spotify.com/authorize

---

## 📝 Key Files to Know

### Backend
| File | Purpose |
|------|---------|
| `main.py` | FastAPI routes & app setup |
| `config.py` | Environment config |
| `services/llm.py` | Bedrock LLM calls |
| `services/tts.py` | Polly voice synthesis |
| `services/spotify_auth.py` | OAuth flow |
| `services/radio_state.py` | Queue management |

### Frontend
| File | Purpose |
|------|---------|
| `App.jsx` | Main app wrapper |
| `components/RadioPlayer.jsx` | Player UI |
| `context/AuthContext.jsx` | Auth state |
| `services/api.js` | API client |

---

## 🧪 Testing

```bash
# Backend tests
cd backend && pytest tests/

# Frontend tests
cd frontend && npm run test
```

---

## 🐛 Debugging

### See Backend Logs
- Terminal where `python main.py` runs
- Check for errors like "Bedrock not available"

### See Frontend Logs
- Open browser: Press `F12` to open DevTools
- Check Console tab for errors

### Test Endpoints Manually
```bash
# Check health
curl http://localhost:8000/health

# Get API docs
# Visit: http://localhost:8000/docs
```

---

## 🔧 Common Fixes

| Problem | Solution |
|---------|----------|
| Port 8000 in use | Change port in `main.py` line 120 |
| Port 5173 in use | Change port in `vite.config.js` |
| "AWS credentials not found" | Verify .env file exists with correct keys |
| CORS error | Check FRONTEND_URL in .env matches your frontend URL |
| "Can't find venv" | Run `python -m venv venv` in backend folder |

---

## 📊 API Quick Reference

### Get Audio Stream
```bash
curl -H "Cookie: spotify_auth=YOUR_JWT" \
  http://localhost:8000/api/radio/stream \
  --output stream.mp3
```

### Check Auth Status
```bash
curl -H "Cookie: spotify_auth=YOUR_JWT" \
  http://localhost:8000/api/auth/spotify/check
```

### Get Radio Status
```bash
curl -H "Cookie: spotify_auth=YOUR_JWT" \
  http://localhost:8000/api/radio/status
```

---

## 📦 Dependencies at a Glance

### Backend
- **fastapi** - Framework
- **boto3** - AWS SDK
- **pyjwt** - JWT tokens
- **aiohttp** - HTTP client
- **pytest** - Testing

### Frontend
- **react** - UI
- **vite** - Build tool
- **axios** - HTTP client

---

## ⚙️ Configuration Customization

### Change News Frequency
`backend/app/config.py`:
```python
NEWS_INTERVAL_SONGS = 3  # Play news every N songs
```

### Change Polly Voice
`backend/app/config.py`:
```python
POLLY_VOICE_ID = "Matthew"  # Change from "Joanna"
```

### Change Backend Port
`backend/main.py`:
```python
uvicorn.run(app, host="0.0.0.0", port=8001)  # Changed from 8000
```

---

## 🔐 Security Notes

- ✅ JWT tokens expire after 30 days
- ✅ Secrets stored in `.env` (not in code)
- ✅ HTTP-only cookies prevent XSS
- ✅ CORS restricts to frontend origin
- ⚠️ Don't commit `.env` file
- ⚠️ Keep `JWT_SECRET` private

---

## 📚 Full Documentation

- **README.md** - Complete feature documentation
- **SETUP_GUIDE.md** - Step-by-step installation
- **IMPLEMENTATION_SUMMARY.md** - What was built
- **This file** - Quick reference

---

## 💡 Pro Tips

1. **Use Postman/Curl** to test APIs directly
2. **Check logs first** when something breaks
3. **Read error messages carefully** - they're descriptive!
4. **Test one service at a time** during debugging
5. **Keep browser DevTools open** while developing frontend
6. **Monitor AWS CloudWatch** to check Bedrock/Polly usage

---

## 🆘 Stuck?

1. Check the **troubleshooting section** in `SETUP_GUIDE.md`
2. Review **error messages** in backend/frontend logs
3. Verify all **credentials are correct** in `.env`
4. Ensure **AWS account is enabled** for Bedrock/Polly
5. Check **Spotify app permissions** in Developer Dashboard

---

## 📞 What to Check When Things Break

- [ ] Is `.env` file in `backend/` folder?
- [ ] Are AWS credentials valid and enabled?
- [ ] Did you log in to Spotify?
- [ ] Are both backend and frontend running?
- [ ] Check browser console for errors (F12)
- [ ] Check backend terminal for errors
- [ ] Is API responding? Visit: `/health`

---

## 🎯 Next After Setup

1. ✅ Backend running? Check `/docs`
2. ✅ Frontend running? See login button?
3. ✅ Can you log in with Spotify?
4. ✅ Does player load? Try clicking Play
5. ✅ Do you hear audio? Congratulations! 🎉

---

**For detailed setup: See `SETUP_GUIDE.md`**
**For full docs: See `README.md`**
