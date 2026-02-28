# Importing libraries
from crewai import Task

from agents import financial_analyst, verifier
from tools import (
    search_tool,
    read_data_tool,
    investment_tool,
    risk_tool
)

# 🔍 Document Verification Task
verification = Task(
    description="""
Verify whether the provided document is a financial document.

Instructions:
- Carefully analyze the document content.
- Check for financial indicators such as revenue, expenses, balance sheet items, cash flow, ratios, or market data.
- If the document is not financial in nature, clearly state that.
- Do not fabricate financial information.
""",

    expected_output="""
Verification result:
- Confirm whether the document is financial or not.
- Provide evidence from the document supporting your conclusion.
- If non-financial, explain why.
""",

    agent=verifier,
    tools=[read_data_tool],
    async_execution=False,
)


# 📊 Financial Analysis Task
analyze_financial_document = Task(
    description="""
Analyze the provided financial document and answer the user's query: {query}

Instructions:
- Use the financial document data as primary source.
- Provide factual and structured financial insights.
- Do not fabricate data or URLs.
- If information is missing, clearly state it.
- Identify real financial risks based on document content.
""",

    expected_output="""
A structured financial analysis including:
- Summary of financial performance
- Key financial metrics
- Identified risks
- Investment considerations (if applicable)
- Clear conclusion

No fabricated URLs or imaginary data.
""",

    agent=financial_analyst,
    tools=[read_data_tool, search_tool],
    async_execution=False,
)


# 📈 Investment Analysis Task
investment_analysis = Task(
    description="""
Based on the financial document and user query: {query},
provide evidence-based investment insights.

- Use actual financial metrics from the document.
- Do not fabricate numbers.
- Clearly explain reasoning behind recommendations.
- Avoid speculative or high-risk suggestions unless supported by data.
""",

    expected_output="""
Structured investment analysis:
- Financial strengths
- Financial weaknesses
- Growth potential
- Risk factors
- Conservative and balanced recommendations
""",

    agent=financial_analyst,
    tools=[read_data_tool, investment_tool],
    async_execution=False,
)


# ⚠ Risk Assessment Task
risk_assessment = Task(
    description="""
Perform a realistic risk assessment based on the financial document and user query: {query}.

- Identify operational, financial, and market risks.
- Do not exaggerate.
- Use actual financial data from the document.
- Suggest practical risk mitigation strategies.
""",

    expected_output="""
Risk assessment including:
- Identified risks
- Risk severity level
- Supporting financial indicators
- Suggested mitigation strategies
""",

    agent=financial_analyst,
    tools=[read_data_tool, risk_tool],
    async_execution=False,
)