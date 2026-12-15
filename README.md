# BAIT — Cyber Safety and Digital Fraud Awareness Platform

> **Before you Act, Investigate & Think.**

BAIT is an interactive cybersecurity awareness platform designed to help students, senior citizens, and general internet users recognize online scams, practice safe digital habits, and analyze suspicious content.

---

## Features

| Feature | Description |
|---|---|
| 🛡️ Scam Analyzer | Rule-based analysis of suspicious messages, URLs, and screenshots |
| 🎯 Scam Simulator | 10 interactive fictional scenarios with real feedback and scoring |
| 📚 Learn Cyber Safety | 12 structured lessons covering phishing, UPI safety, social engineering, and more |
| 📊 Skill Assessment | Automatic scoring across 5 skill categories based on simulation results |
| 🌐 Multi-language | English, Kannada (ಕನ್ನಡ), and Hindi (हिंदी) interface |
| 🌙 Light/Dark Theme | Persistent theme with OS-preference detection |
| 🔒 Authentication | Secure registration, login, and JWT-based sessions |
| 📱 Responsive | Works on desktop, tablet, and mobile |

---

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Backend | Python 3.10+ · FastAPI |
| Database | SQLite (via SQLAlchemy ORM) |
| Auth | JWT (python-jose) · bcrypt (passlib) |
| OCR | Tesseract (optional, graceful fallback) |
| Testing | pytest · httpx |

---

## Project Structure

```
BAIT/
├── frontend/
│   ├── css/
│   │   ├── design-system.css    # Global design tokens, components
│   │   └── animations.css       # Hero animation, transitions
│   ├── js/
│   │   ├── theme.js             # Light/dark theme management
│   │   ├── i18n.js              # EN/KN/HI translations
│   │   ├── auth.js              # Auth state management
│   │   ├── api.js               # API client + toast notifications
│   │   └── nav.js               # Navigation helpers
│   ├── pages/
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── dashboard.html
│   │   ├── analyzer.html
│   │   ├── simulator.html
│   │   ├── learn.html
│   │   ├── skills.html
│   │   ├── progress.html
│   │   ├── settings.html
│   │   └── about.html
│   └── index.html               # Homepage
│
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app, startup
│   │   ├── database.py          # SQLAlchemy engine, Base
│   │   ├── api/v1/
│   │   │   ├── router.py        # Aggregates all routes
│   │   │   ├── auth.py          # Register, login
│   │   │   ├── users.py         # Profile, dashboard, progress
│   │   │   ├── simulator.py     # Scenarios, attempts
│   │   │   ├── analyzer.py      # Message, URL, screenshot analysis
│   │   │   ├── learn.py         # Lessons, progress
│   │   │   └── health.py        # Health check
│   │   ├── core/
│   │   │   ├── config.py        # Settings from .env
│   │   │   ├── security.py      # Password hashing, JWT
│   │   │   └── dependencies.py  # FastAPI dependency injection
│   │   ├── models/
│   │   │   └── models.py        # SQLAlchemy ORM models
│   │   ├── schemas/             # Pydantic request/response models
│   │   ├── services/
│   │   │   ├── analysis_engine.py  # Message & URL rule-based analysis
│   │   │   ├── scoring_engine.py   # Skill score calculation
│   │   │   ├── ocr_service.py      # Tesseract OCR (optional)
│   │   │   └── seed_data.py        # Default scenarios and lessons
│   │   └── tests/
│   │       ├── test_auth.py
│   │       ├── test_analyzer.py
│   │       ├── test_simulator.py
│   │       └── test_learn.py
│   ├── requirements.txt
│   └── .env.example
│
└── README.md
```

---

## Prerequisites

- **Python 3.10 or later** — [python.org](https://www.python.org/downloads/)
- **pip** (included with Python)
- **VS Code** with Live Server extension (for frontend)
- **Tesseract OCR** (optional, for screenshot analysis)

Verify Python is installed:
```powershell
python --version
```

---

## Installation — Windows PowerShell

### Step 1: Navigate to the project

```powershell
cd C:\Users\mallu\Downloads\BAIT\backend
```

### Step 2: Create a virtual environment

```powershell
python -m venv venv
```

### Step 3: Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

If you get an execution policy error, run this first (once):
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 4: Install dependencies

```powershell
pip install -r requirements.txt
```

### Step 5: Configure environment

```powershell
copy .env.example .env
```

Open `.env` in VS Code and change `SECRET_KEY` to any long random string (at least 32 characters). The app works with the defaults for local development.

---

## Running the Application

### Start the Backend (Terminal 1)

```powershell
cd C:\Users\mallu\Downloads\BAIT\backend
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: http://localhost:8000  
API documentation: http://localhost:8000/api/docs

The launchers automatically use port `8001` if port `8000` is already occupied. The frontend tries both ports when connecting to the API.

On first startup, the backend automatically:
- Creates the SQLite database (`bait.db`)
- Creates all tables
- Seeds 10 scam simulation scenarios
- Seeds 12 cybersecurity lessons

### Start the Frontend (Terminal 2)

**Option A — VS Code Live Server (recommended):**
1. Open VS Code
2. Open the `BAIT` folder
3. Right-click on `frontend/index.html`
4. Select "Open with Live Server"
5. The browser opens at `http://127.0.0.1:5500/frontend/index.html`

**Option B — Python HTTP server:**
```powershell
cd C:\Users\mallu\Downloads\BAIT
python -m http.server 5500
```
Then open: http://localhost:5500/frontend/index.html

> **Note:** Open the browser at `http://127.0.0.1:5500` or `http://localhost:5500` — the CORS configuration allows both. Do NOT open HTML files directly via `file://` protocol as the API calls will be blocked by the browser.

---

## Running Tests

```powershell
cd C:\Users\mallu\Downloads\BAIT\backend
.\venv\Scripts\Activate.ps1
python -m pytest app/tests/ -v
```

Run a specific test file:
```powershell
python -m pytest app/tests/test_auth.py -v
python -m pytest app/tests/test_analyzer.py -v
```

---

## OCR Setup (Optional)

Screenshot analysis uses Tesseract OCR. Without it, the app falls back gracefully and asks users to paste text instead.

### Install Tesseract on Windows:

1. Download the installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer (default path: `C:\Program Files\Tesseract-OCR\tesseract.exe`)
3. Add to `.env`:
   ```
   TESSERACT_CMD=C:\Program Files\Tesseract-OCR\tesseract.exe
   ```
4. Restart the backend server

---

## API Endpoints Reference

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/v1/health` | No | Health check |
| POST | `/api/v1/auth/register` | No | Create account |
| POST | `/api/v1/auth/login` | No | Login (OAuth2 form) |
| GET | `/api/v1/users/me` | Yes | Current user info |
| GET | `/api/v1/users/me/dashboard` | Yes | Dashboard data |
| GET/PUT | `/api/v1/users/me/preferences` | Yes | Language/theme |
| GET | `/api/v1/simulator/scenarios` | No | List scenarios |
| POST | `/api/v1/simulator/attempt` | Yes | Submit answer |
| POST | `/api/v1/analyze/message` | No | Analyze text |
| POST | `/api/v1/analyze/url` | No | Analyze URL |
| POST | `/api/v1/analyze/screenshot` | No | Analyze image |
| GET | `/api/v1/learn/lessons` | No | List lessons |
| POST | `/api/v1/learn/progress` | Yes | Save progress |

Full interactive docs: http://localhost:8000/api/docs

---

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///./bait.db` | Database connection string |
| `SECRET_KEY` | *(change this!)* | JWT signing secret (min 32 chars) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `10080` | Token expiry (7 days) |
| `MAX_UPLOAD_SIZE_MB` | `5` | Max screenshot upload size |
| `CORS_ORIGINS` | `["http://localhost:5500",...]` | Allowed frontend origins |
| `TESSERACT_CMD` | *(empty)* | Path to tesseract binary |

---

## Known Limitations

1. **Screenshot OCR requires Tesseract** — The app functions without it but cannot analyze images
2. **SQLite only** — Production use should migrate to PostgreSQL (SQLAlchemy makes this straightforward)
3. **No rate limiting beyond basic checks** — Production deployment should add nginx/reverse proxy rate limiting
4. **Analysis is rule-based** — No machine learning; results are based on keyword patterns and URL structure only
5. **Translations are partial** — Simulator scenario content is English-only; UI labels support EN/KN/HI
6. **No email verification** — Account creation does not require email confirmation

---

## Security Notes

- Passwords are hashed with bcrypt (never stored as plaintext)
- JWT tokens expire after 7 days
- Submitted message/URL content is **never logged** (only hashed for deduplication)
- URL analysis **never fetches** submitted URLs
- File uploads are validated by extension and magic bytes
- All authenticated endpoints require a valid Bearer token

---

## Future Improvements

- [ ] PostgreSQL migration for production
- [ ] Email verification and password reset
- [ ] Real-time ML-based scam detection (pluggable service interface is ready)
- [ ] Admin panel for managing scenarios and lessons
- [ ] Full Kannada and Hindi lesson content
- [ ] Mobile app (React Native)
- [ ] Integration with cybercrime.gov.in reporting API
- [ ] User-contributed scenario reports (moderated)

---

## Disclaimer

BAIT is an **educational tool** intended to raise cybersecurity awareness. It does not guarantee protection against scams. Analysis results are based on pattern matching and heuristics — not a definitive security assessment. Always verify suspicious communications through official channels and contact your bank or law enforcement directly when in doubt.

For reporting cybercrime in India: [cybercrime.gov.in](https://cybercrime.gov.in) | National Helpline: **1930**
