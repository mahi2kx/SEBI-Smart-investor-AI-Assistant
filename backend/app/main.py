from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.config import settings
from app.routers import auth_router, portfolio_router, chat_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SEBI Smart Investor AI Assistant API",
    description="Multi-agent agentic AI platform for retail investors in India.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router.router)
app.include_router(portfolio_router.router)
app.include_router(chat_router.router)


@app.get("/")
def root():
    return {"status": "ok", "service": "sebi-smart-investor-ai-backend"}


@app.get("/health")
def health():
    return {"status": "healthy"}
