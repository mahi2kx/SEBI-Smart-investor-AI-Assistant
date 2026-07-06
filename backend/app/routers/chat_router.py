from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app import models, schemas, auth
from app.agents.orchestrator import route_and_run
from app.agents.portfolio_agent import run_portfolio_agent
from app.agents.compliance_agent import run_compliance_agent
from app.agents.market_agent import run_market_agent

router = APIRouter(prefix="/api/chat", tags=["chat"])


def _holdings_summary(db: Session, user_id: int) -> str:
    holdings = db.query(models.Holding).filter(models.Holding.user_id == user_id).all()
    if not holdings:
        return "No holdings on record."
    return "\n".join(
        f"- {h.symbol}: {h.quantity} units @ avg buy price {h.avg_buy_price} ({h.asset_class})"
        for h in holdings
    )


@router.post("/", response_model=schemas.ChatResponse)
def chat(
    request: schemas.ChatRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    holdings_summary = _holdings_summary(db, current_user.id)

    if request.agent == "portfolio":
        agent_used, reply = "portfolio", run_portfolio_agent(
            request.message, current_user.risk_profile, holdings_summary
        )
    elif request.agent == "compliance":
        agent_used, reply = "compliance", run_compliance_agent(request.message)
    elif request.agent == "market":
        agent_used, reply = "market", run_market_agent(request.message)
    else:
        agent_used, reply = route_and_run(
            request.message, current_user.risk_profile, holdings_summary
        )

    db.add(models.ChatMessage(
        user_id=current_user.id, agent=agent_used, role="user", content=request.message
    ))
    db.add(models.ChatMessage(
        user_id=current_user.id, agent=agent_used, role="assistant", content=reply
    ))
    db.commit()

    return {"agent": agent_used, "reply": reply}


@router.get("/history", response_model=List[schemas.ChatHistoryOut])
def chat_history(
    db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)
):
    return (
        db.query(models.ChatMessage)
        .filter(models.ChatMessage.user_id == current_user.id)
        .order_by(models.ChatMessage.created_at.asc())
        .all()
    )
