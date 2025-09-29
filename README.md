# Blue-Green Pricing Deployment Demo

This project demonstrates **blue-green deployment routing** using FastAPI (backend) and React (frontend).  
It serves different pricing versions (`blue.json` and `green.json`) based on configurable routing rules.

---

## 🚀 Features
- FastAPI backend with modular routing logic
- Routing rules:
  - Percentage-based traffic split
  - Header-based routing (`X-Version`)
  - IP-based routing
  - Cookie-based sticky sessions
- JSON-based pricing plans (no DB required)
- React frontend that fetches `/pricing` and displays pricing dynamically
- Configurable via `config.yaml`

---

## 📂 Project Structure
blue-green-pricing/
├── backend/ # FastAPI app
├── frontend/ # React app
└── README.md




---

## ⚙️ Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # (Windows: venv\Scripts\activate)
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

## ⚙️ Frontend Setup
cd frontend
npm install
npm run dev



#Testing Routes
# Random split (70% blue, 30% green)
curl http://localhost:8000/pricing

# Force green version via header
curl -H "X-Version: green" http://localhost:8000/pricing

