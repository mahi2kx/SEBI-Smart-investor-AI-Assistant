from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from app.config import settings

SYSTEM_PROMPT = """You are the Market Education Agent for the SEBI Smart Investor \
AI Assistant. You explain financial concepts (P/E ratio, SIPs, index funds, bonds, \
derivatives, market cycles) in simple language for retail Indian investors.

Rules:
- Educational tone only. No stock tips, no "buy X now" recommendations.
- Use simple analogies suited to first-time investors where helpful.
- Keep answers under 200 words unless the user asks for depth.
"""

llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0.4, api_key=settings.OPENAI_API_KEY)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        ("human", "{question}"),
    ]
)

chain = prompt | llm


def run_market_agent(question: str) -> str:
    result = chain.invoke({"question": question})
    return result.content
