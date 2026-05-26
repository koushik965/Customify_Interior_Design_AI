# 🏠 Customify — AI Interior Designer
> Upload a room photo → AI Redesign + Cost Estimate + Product Links + 2D Blueprint PDF

**B.Tech Final Year Project · Parul University · CSE · 2026**
**Team:** Ch Koushik (2303031460028) · K Surya Pavan (2303031460082) · N Sai Ganesh (2303031460250) · B Yuvaraj (2303031460221)

---

## 📁 Project Structure

```
customify/
├── backend/                        ← FastAPI Python Backend
│   ├── main.py                     ← App entry point
│   ├── requirements.txt            ← All Python dependencies
│   ├── .env                        ← Environment config (edit this!)
│   ├── Dockerfile
│   ├── models/
│   │   └── database.py             ← SQLAlchemy ORM (User, Design, Product)
│   ├── routers/
│   │   ├── auth.py                 ← Register / Login / JWT
│   │   ├── design.py               ← Upload + AI generation endpoint
│   │   ├── blueprint.py            ← 2D floor plan PDF download
│   │   └── products.py             ← Product recommendations
│   └── services/
│       ├── ai_service.py           ← Stable Diffusion + smart mock
│       ├── cost_service.py         ← INR price estimation engine
│       ├── blueprint_service.py    ← ReportLab PDF floor plan generator
│       └── product_service.py      ← Amazon/Flipkart product catalogue
│
└── frontend/                       ← React.js Frontend
    ├── package.json
    ├── public/index.html
    └── src/
        ├── App.js                  ← Routes & layout
        ├── index.css               ← Global dark theme styles
        ├── components/
        │   ├── AuthContext.js      ← JWT auth state management
        │   └── Navbar.js           ← Navigation bar
        └── pages/
            ├── Landing.js          ← Home / marketing page
            ├── Login.js            ← Sign in
            ├── Register.js         ← Sign up
            ├── Dashboard.js        ← User home with stats
            ├── DesignStudio.js     ← Main AI design page ⭐
            └── History.js          ← Past designs + blueprint download
```

---

## ✅ Prerequisites

Make sure these are installed on your computer:

| Tool | Minimum Version | Download |
|------|----------------|----------|
| **Python** | 3.10+ | https://python.org/downloads |
| **Node.js** | 18+ | https://nodejs.org |
| **VS Code** | Latest | https://code.visualstudio.com |
| **Git** (optional) | Any | https://git-scm.com |

---

## 🚀 Step-by-Step: Run in VS Code

### STEP 1 — Open the Project

1. Open **VS Code**
2. Click **File → Open Folder**
3. Select the `customify` folder
4. VS Code opens the project

---

### STEP 2 — Set Up the Backend

Open a **New Terminal** in VS Code:
- Press `` Ctrl + ` `` (backtick) OR go to **Terminal → New Terminal**

```bash
# 1. Go to backend folder
cd backend

# 2. Create a Python virtual environment
python -m venv venv

# 3. Activate the virtual environment
# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate

# 4. Install all dependencies (takes 1-2 minutes)
pip install -r requirements.txt

# 5. Start the backend server
python main.py
```

✅ You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

✅ Open http://localhost:8000/docs to see the API documentation

---

### STEP 3 — Set Up the Frontend

Open a **second terminal** in VS Code:
- Press `` Ctrl + Shift + ` `` OR click the **+** button in the terminal panel

```bash
# 1. Go to frontend folder
cd frontend

# 2. Install Node.js dependencies (takes 2-3 minutes)
npm install

# 3. Start the React development server
npm start
```

✅ The browser automatically opens at **http://localhost:3000**

---

### STEP 4 — Use the App

1. Go to **http://localhost:3000**
2. Click **"Get Started Free"**
3. Register a new account
4. Go to **"Design Studio"**
5. **Upload a room photo** (JPEG/PNG/WebP)
6. **Select a design style** (Modern, Luxury, Bohemian etc.)
7. Optionally select the room type
8. Click **"✨ Generate AI Design"**
9. View results:
   - 🎨 **Design Tab** — Before/After comparison + room analysis
   - 💰 **Cost Tab** — Itemised INR breakdown (Budget/Mid/Premium)
   - 🛒 **Products Tab** — Amazon/Flipkart links for all items
10. Click **"📐 Download 2D Blueprint PDF"** to get the floor plan

---

## 🔑 Enable Real AI Generation (Optional)

By default the app runs in **smart mock mode** — it applies professional colour grading to simulate a redesign. This works perfectly for demos and presentations.

To enable **real Stable Diffusion AI generation**:

1. Create a free account at **https://replicate.com**
2. Go to **https://replicate.com/account/api-tokens**
3. Click "Create token" and copy it
4. Open `backend/.env` in VS Code
5. Replace the empty value:
   ```
   REPLICATE_API_TOKEN=r8_your_token_here
   ```
6. Save the file
7. Restart the backend (`Ctrl+C` then `python main.py` again)

> 💡 Replicate gives you free credits — enough for many test generations

---

## 🛠️ VS Code Recommended Extensions

Install these for the best development experience:

| Extension | Purpose |
|-----------|---------|
| **Python** (Microsoft) | Python syntax, debugging |
| **Pylance** | Python intellisense |
| **ES7+ React/Redux** | React snippets |
| **Prettier** | Code formatting |
| **Thunder Client** | Test API endpoints |

Install via: `Ctrl+Shift+X` → search extension name → Install

---

## 🐛 Troubleshooting

### ❌ "python not found" or "python3 not found"
- Make sure Python is installed: https://python.org/downloads
- During installation, check **"Add Python to PATH"**
- Restart VS Code after installing

### ❌ "npm not found"
- Install Node.js from https://nodejs.org (choose LTS version)
- Restart VS Code after installing

### ❌ "Port 8000 already in use"
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F

# Mac/Linux
lsof -ti:8000 | xargs kill -9
```

### ❌ "Module not found" errors in backend
```bash
cd backend
venv\Scripts\activate     # Windows
source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
```

### ❌ CORS error in browser
- Make sure the backend is running on port **8000**
- Make sure the frontend is running on port **3000**
- Check that both terminals are active

### ❌ Image upload fails
- Check that the `uploads/` and `outputs/` folders exist inside `backend/`
- They are created automatically when the backend starts

### ❌ Blueprint download fails
- Make sure `reportlab` is installed: `pip install reportlab`
- The design must have `status: completed`

---

## 🌐 API Endpoints Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Create new account |
| POST | `/api/auth/login` | Login, get JWT token |
| GET  | `/api/auth/me` | Get current user |
| POST | `/api/design/generate` | Upload photo + generate AI design |
| GET  | `/api/design/history` | Get all user designs |
| GET  | `/api/design/{id}` | Get single design |
| DELETE | `/api/design/{id}` | Delete a design |
| GET  | `/api/blueprint/generate/{id}` | Download 2D blueprint PDF |
| GET  | `/api/products/recommendations` | Get product recommendations |
| GET  | `/api/products/styles` | List available design styles |

Full interactive docs: **http://localhost:8000/docs**

---

## 🧱 Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React.js 18, React Router, Axios, React Dropzone |
| Backend | Python, FastAPI, Uvicorn, SQLAlchemy |
| Database | SQLite (dev) / PostgreSQL (production) |
| Auth | JWT tokens, bcrypt password hashing |
| AI Generation | Stable Diffusion img2img (Replicate API) + smart mock |
| Room Analysis | Pillow + heuristic analysis |
| Cost Engine | Custom INR price database |
| Blueprint | ReportLab PDF generation |
| Products | Amazon PA / Flipkart Affiliate (curated catalogue) |
| DevOps | Docker, Docker Compose |

---

## 📄 License
MIT — Free for educational use · Parul University Final Year Project 2026
