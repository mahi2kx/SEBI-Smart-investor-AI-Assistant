"""
Orchestrator agent: classifies the user's intent and routes to the right
specialized agent (portfolio / compliance / market). This is the entry point
used by the /api/chat endpoint when agent="orchestrator".
"""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from app.config import settings
from app.agents.portfolio_agent import run_portfolio_agent
from app.agents.compliance_agent import run_compliance_agent
from app.agents.market_agent import run_market_agent

router_llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0, api_key=settings.OPENAI_API_KEY)

ROUTER_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Classify the user's question into exactly one category: "
            "'portfolio' (personal holdings/diversification/risk), "
            "'compliance' (SEBI rules, scams, KYC, grievances, registered advisers), "
            "or 'market' (general financial education/concepts). "
            "Reply with just one word: portfolio, compliance, or market.",
        ),
        ("human", "{question}"),
    ]
)

router_chain = ROUTER_PROMPT | router_llm


def route_and_run(question: str, risk_profile: str, holdings_summary: str) -> tuple[str, str]:
    category = router_chain.invoke({"question": question}).content.strip().lower()

    if "compliance" in category:
        return "compliance", run_compliance_agent(question)
    elif "portfolio" in category:
        return "portfolio", run_portfolio_agent(question, risk_profile, holdings_summary)
    else:
        return "market", run_market_agent(question)
