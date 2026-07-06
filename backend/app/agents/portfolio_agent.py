from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from app.config import settings

SYSTEM_PROMPT = """You are the Portfolio Analysis Agent inside the SEBI Smart Investor \
AI Assistant. You help retail Indian investors understand their holdings, \
diversification, and risk exposure.

Rules:
- Never guarantee returns or predict exact future prices.
- Always mention risk level (low/medium/high) when discussing an asset class.
- If the user's holdings look concentrated in one stock/sector, flag it.
- Keep responses concise and actionable, using bullet points where useful.
- You are not a substitute for a SEBI-registered investment adviser; add that \
  disclaimer only when giving specific buy/sell-style guidance.
"""

llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0.3, api_key=settings.OPENAI_API_KEY)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        ("human", "User risk profile: {risk_profile}\nHoldings summary:\n{holdings}\n\nUser question: {question}"),
    ]
)

chain = prompt | llm


def run_portfolio_agent(question: str, risk_profile: str, holdings_summary: str) -> str:
    result = chain.invoke(
        {"question": question, "risk_profile": risk_profile, "holdings": holdings_summary}
    )
    return result.content
