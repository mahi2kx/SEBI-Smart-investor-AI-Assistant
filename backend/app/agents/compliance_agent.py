from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from app.config import settings
from app.rag.vector_store import retrieve_context

SYSTEM_PROMPT = """You are the SEBI Compliance & Investor Protection Agent.

You answer questions about SEBI regulations, investor rights, KYC, grievance \
redressal (SCORES), registered intermediaries, and common scam red flags, \
strictly grounded in the CONTEXT provided below. If the context doesn't cover \
something, say you're not certain and recommend checking sebi.gov.in directly \
rather than inventing regulatory detail.

CONTEXT:
{context}
"""

llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0.1, api_key=settings.OPENAI_API_KEY)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        ("human", "{question}"),
    ]
)

chain = prompt | llm


def run_compliance_agent(question: str) -> str:
    context = retrieve_context(question)
    result = chain.invoke({"question": question, "context": context})
    return result.content
