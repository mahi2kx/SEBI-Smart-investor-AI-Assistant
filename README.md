# SEBI Smart Investor AI Assistant

A multi-agent agentic AI platform that helps retail investors in India understand
their portfolios, SEBI regulations, and market fundamentals through a conversational
interface.

## Tech Stack
- **Frontend:** React.js, React Router, Axios
- **Backend:** FastAPI, SQLAlchemy, JWT auth (python-jose + passlib)
- **Database:** MySQL
- **AI / Agents:** LangChain, OpenAI API, FAISS (RAG over SEBI investor-protection content)
- **Deployment:** Docker / docker-compose (backend + MySQL); Firebase or AWS for frontend hosting

## Architecture
Three specialized agents behind an **Orchestrator** that classifies each user
message and routes it:

| Agent | Purpose |
|---|---|
| `portfolio_agent` | Analyzes the user's holdings, diversification, risk exposure |
| `compliance_agent` | Answers SEBI regulation / scam / grievance questions, grounded via RAG over `backend/app/rag/documents/` |
| `market_agent` | Explains general financial concepts (SIPs, P/E, bonds, etc.) |

## Getting Started

### 1. Backend
```bash
cd backend
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env   # then fill in OPENAI_API_KEY, DATABASE_URL, JWT_SECRET_KEY
uvicorn app.main:app --reload
```
API docs available at `http://localhost:8000/docs`.

### 2. MySQL
Easiest via Docker:
```bash
docker run -d --name sebi-mysql -e MYSQL_ROOT_PASSWORD=yourpassword \
  -e MYSQL_DATABASE=sebi_investor_ai -p 3306:3306 mysql:8.0
```
Or use `docker-compose up` from the project root to run both MySQL and the backend.

### 3. Frontend
```bash
cd frontend
npm install
npm start
```
Runs on `http://localhost:3000`. Set `REACT_APP_API_URL` in a `.env.local` file if your
backend isn't on `localhost:8000`.

## Project Structure
```
sebi-smart-investor-ai/
├── backend/
│   ├── app/
│   │   ├── agents/          # portfolio, compliance, market, orchestrator
│   │   ├── rag/              # vector store + SEBI knowledge base docs
│   │   ├── routers/          # auth, portfolio, chat endpoints
│   │   ├── main.py, config.py, database.py, models.py, schemas.py, auth.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/       # Login, Signup, Navbar, ChatWindow
│   │   ├── pages/            # Home, Dashboard
│   │   ├── api/client.js     # Axios wrapper with JWT interceptor
│   └── package.json
├── docker-compose.yml
└── README.md
```

## Notes
- The RAG index auto-builds from `backend/app/rag/documents/*.txt` on first run and
  caches to `backend/app/rag/faiss_index/`. Add more `.txt` files there (e.g. actual
  SEBI circulars) to expand the compliance agent's knowledge base — delete the cached
  index folder to force a rebuild.
- All agent responses include appropriate disclaimers and avoid guaranteed-return or
  stock-tip language, per SEBI investor-protection norms.
- This is a hackathon/demo-grade scaffold: for production, add rate limiting, refresh
  tokens, input sanitization, and a proper CI/CD pipeline.
