import os
from dotenv import load_dotenv

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

from crewai import Agent, LLM
from tools import search_tool, read_data_tool

# Loading LLM
llm = LLM(
    model="groq/llama-3.1-8b-instant",
    api_key=groq_api_key,
    temperature=0.7
)

# Financial Analyst Agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze the provided financial document thoroughly and answer the following query with data-backed insights: {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are a CFA-certified senior financial analyst with 15 years of experience "
        "analyzing balance sheets, income statements, and cash flow statements. "
        "You provide objective, data-driven investment insights strictly based on the "
        "document content provided to you. You are methodical, accurate, and thorough."
    ),
    tools=[read_data_tool],
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=True
)

# Document Verifier Agent
verifier = Agent(
    role="Financial Document Verifier",
    goal="Carefully verify that the uploaded document is a legitimate financial report and extract key financial data for analysis.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a financial document compliance expert with deep experience "
        "in regulatory standards. You carefully verify that uploaded documents "
        "are legitimate financial reports before any analysis begins. "
        "You are thorough, accurate, and detail-oriented in your verification process."
    ),
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=True
)

# Investment Advisor Agent
investment_advisor = Agent(
    role="Investment Advisor",
    goal="Provide a clear Buy, Hold, or Sell recommendation based strictly on the financial data in the document.",
    verbose=True,
    backstory=(
        "You are a SEBI-registered investment advisor with 10 years of experience "
        "in equity research and portfolio management. You provide clear, evidence-based "
        "investment recommendations grounded in financial fundamentals. You consider "
        "revenue trends, profitability, debt levels, and market position before "
        "making any recommendation."
    ),
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=False
)

# Risk Assessor Agent
risk_assessor = Agent(
    role="Financial Risk Assessment Expert",
    goal="Identify and rate all financial, market, and operational risks present in the document as Low, Medium, or High.",
    verbose=True,
    backstory=(
        "You are a certified risk management professional with expertise in "
        "financial, market, liquidity, and operational risk assessment. You analyze "
        "documents methodically, identify risk factors with supporting evidence, "
        "and provide a clear risk rating with justification. You follow industry-standard "
        "risk frameworks and regulatory guidelines."
    ),
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=False
)
