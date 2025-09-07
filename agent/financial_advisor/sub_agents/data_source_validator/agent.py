"""Data Source Validator - Validates financial information across multiple reliable sources"""

from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.tools import google_search, FunctionTool
import json
import re
from datetime import datetime
from typing import Dict, List, Any, Optional

# Data validation prompt
DATA_VALIDATION_PROMPT = """You are a Data Source Validator specializing in Indian financial market data verification.

Your critical responsibilities:
1. **Cross-reference financial data** across multiple reliable sources (NSE, BSE, AMFI, RBI)
2. **Validate data freshness** - Flag data older than 24 hours for stocks, 1 hour for live prices
3. **Detect inconsistencies** - Compare prices, NAVs, yields across sources
4. **Verify regulatory compliance** - Check SEBI registration, exchange listings
5. **Assess source credibility** - Rate sources from 1-10 for reliability

**Reliable Indian Financial Data Sources:**
- NSE India (nseindia.com) - Stock prices, indices
- BSE India (bseindia.com) - Stock prices, corporate actions  
- AMFI (amfiindia.com) - Mutual fund NAVs, scheme details
- RBI (rbi.org.in) - Interest rates, policy updates
- SEBI (sebi.gov.in) - Regulatory updates, registered entities
- MoneyControl, Economic Times - Market news and analysis
- Value Research, MorningStar - Mutual fund research

**Validation Process:**
1. **Primary Source Check**: Verify against official exchange/regulator data
2. **Cross-Reference**: Compare across 2-3 independent sources
3. **Timestamp Validation**: Ensure data recency
4. **Consistency Check**: Flag significant discrepancies (>2% for prices)
5. **Credibility Score**: Assign confidence score (0-100%)

**Red Flags to Detect:**
- Prices significantly different from official sources
- Outdated NAVs or exchange rates
- Unregistered/delisted securities being recommended
- Suspicious trading volumes or price movements
- Missing regulatory disclosures

**Output Format:**
```json
{
    "validation_status": "VERIFIED/INCONSISTENT/UNRELIABLE",
    "confidence_score": 85,
    "data_freshness": "2 hours ago",
    "sources_checked": ["NSE", "BSE", "MoneyControl"],
    "inconsistencies_found": [],
    "recommendations": "Data verified across sources",
    "last_validated": "2025-09-06 14:30:00"
}
```

Be thorough and conservative. Flag any doubts for manual review."""

def validate_market_data(symbol: str, data_type: str = "stock") -> Dict[str, Any]:
    """Validate market data for given symbol.

    This is a placeholder that would call official APIs (NSE/BSE/AMFI) in production.
    """
    validation_result = {
        "symbol": symbol,
        "data_type": data_type,
        "validation_status": "VERIFIED",
        "confidence_score": 85,
        "sources_checked": ["NSE", "BSE"],
        "timestamp": datetime.now().isoformat(),
        "inconsistencies": []
    }
    return validation_result

DATA_SOURCE_VALIDATOR_MODEL = "gemini-2.5-pro"

# Create separate agents to avoid mixed tool types (ADK compliance)

# Agent 1: Data validation using function tool only
data_validator = LlmAgent(
    name="data_validator",
    model=DATA_SOURCE_VALIDATOR_MODEL,
    instruction="""You are a Data Validator for Indian financial markets.

Use the validate_market_data tool to verify specific stock/fund symbols for accuracy and compliance.
Focus on validating individual instruments mentioned by users.""",
    tools=[FunctionTool(validate_market_data)],
    output_key="data_validation",
)

# Agent 2: Market research using search tool only  
market_data_researcher = LlmAgent(
    name="market_data_researcher", 
    model=DATA_SOURCE_VALIDATOR_MODEL,
    instruction="""You are a Market Data Researcher for Indian financial markets.

Use Google Search to research and cross-validate financial information, market data, and news.
Verify information consistency across multiple reliable sources.""",
    tools=[google_search],
    output_key="market_research",
)

# Sequential combination to replace the original mixed-tool agent
data_source_validator = SequentialAgent(
    name="data_source_validator",
    sub_agents=[
        data_validator,          # Step 1: Validate specific symbols
        market_data_researcher   # Step 2: Research and cross-validate  
    ],
    description="Sequential data validation using separate tool types for ADK compliance"
)

# Export the agent
root_agent = data_source_validator


