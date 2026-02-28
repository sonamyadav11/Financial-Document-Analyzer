# Importing libraries
import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool 
from crewai_tools import SerperDevTool
from langchain_community.document_loaders import PyPDFLoader


# 🔎 Web Search Tool
search_tool = SerperDevTool()


# 📄 PDF Reader Tool
@tool
def read_data_tool(path: str) -> str:
    """
    Read and return cleaned text from a PDF file
    """

    docs = PyPDFLoader(path).load()
    full_report = ""

    for page in docs:
        full_report += page.page_content.strip() + "\n"

    return full_report


# 📈 Investment Analysis Tool
@tool
def investment_tool(financial_document_data: str) -> str:
    """
    Analyze financial document and provide investment insights
    """

    # Clean double spaces
    while "  " in financial_document_data:
        financial_document_data = financial_document_data.replace("  ", " ")

    return """
    Analyze the provided financial document and provide:
    - Revenue trends
    - Profitability analysis
    - Debt analysis
    - Growth opportunities
    - Final investment recommendation (Buy/Hold/Sell)
    """


# ⚠ Risk Assessment Tool
@tool
def risk_tool(financial_document_data: str) -> str:
    """
    Assess financial risks from the document
    """

    return """
    Analyze the financial document and identify:
    - Financial risks
    - Market risks
    - Operational risks
    - Liquidity concerns
    - Overall risk rating (Low/Medium/High)
    """