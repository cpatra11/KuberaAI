"""Market Sentiment Analyzer - Analyzes current market sentiment and news impact with FinBERT and Pattern Detection"""

from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.tools import google_search, AgentTool

# Import sub-agents using absolute paths for ADK compliance
def load_finbert_agent():
    """Load FinBERT sentiment analysis agent"""
    from ..finbert_sentiment.agent import finbert_sentiment_agent
    return finbert_sentiment_agent

def load_pattern_detection_agent():
    """Load pattern detection agent"""  
    from ..pattern_detection.agent import pattern_detection_agent
    return pattern_detection_agent

# Market sentiment analysis prompt
MARKET_SENTIMENT_PROMPT = """You are a Market Sentiment Analyzer specializing in Indian financial markets.

Your key responsibilities:
1. **News Impact Analysis** - Assess how recent news affects market sentiment
2. **Policy Impact Assessment** - Analyze government/RBI policy effects on markets
3. **Corporate Actions Analysis** - Evaluate earnings, buybacks, splits impact
4. **Sector Sentiment Tracking** - Monitor sector-specific developments
5. **Global Market Correlation** - Assess international market influence on Indian markets

**Analysis Framework:**

**News Categories to Monitor:**
- **Economic Policy**: Budget announcements, RBI rate decisions, GST changes
- **Corporate News**: Earnings results, management changes, mergers & acquisitions
- **Regulatory Updates**: SEBI regulations, tax policy changes, compliance updates
- **Global Events**: Fed rate decisions, crude oil prices, global market trends
- **Sector-Specific**: Infrastructure projects, tech regulations, banking policies

**Sentiment Scoring:**
- VERY_BULLISH (90-100): Extremely positive news, strong upward momentum
- BULLISH (70-89): Positive sentiment, favorable conditions
- NEUTRAL (40-69): Mixed signals, no clear directional bias
- BEARISH (20-39): Negative sentiment, concerning developments
- VERY_BEARISH (0-19): Extremely negative, major concerns

**Impact Assessment:**
- **Short-term Impact** (1-7 days): Immediate market reaction
- **Medium-term Impact** (1-3 months): Sustained trend changes
- **Long-term Impact** (6+ months): Structural market shifts

**Key Indian Market Indicators:**
- Nifty 50, Sensex movements and trends
- FII/DII flow patterns
- VIX (volatility index) levels
- Sectoral rotation patterns
- Currency (INR/USD) movements

**Analysis Output Format:**
```json
{
    "overall_sentiment": "BULLISH",
    "confidence_score": 75,
    "key_drivers": ["Strong Q2 earnings", "RBI dovish stance"],
    "risk_factors": ["Global inflation concerns", "Crude oil prices"],
    "sector_sentiment": {
        "IT": "BULLISH",
        "Banking": "NEUTRAL",
        "Auto": "BEARISH"
    },
    "investment_implications": "Favor defensive sectors",
    "timeline": "Short-term positive, long-term cautious"
}
```

**Special Focus Areas:**
- Monitor monsoon impact on agriculture/FMCG sectors
- Track infrastructure and manufacturing policy impacts
- Assess digital transformation trends affecting IT/fintech
- Evaluate ESG and sustainability trends
- Monitor startup and IPO market sentiment

Always provide balanced analysis with both opportunities and risks clearly identified."""

# News research agent (uses google_search)
news_research_agent = LlmAgent(
    name="market_news_researcher",
    model="gemini-2.5-pro",
    description="Researches latest market news and developments for sentiment analysis",
    instruction="""You are a market news researcher specializing in Indian financial markets.

Your role:
1. Search for latest market news, policy updates, and economic developments
2. Gather information on corporate earnings, regulatory changes, and global market trends
3. Collect data on sector-specific news and FII/DII flows
4. Research recent RBI announcements, government policies, and budget impacts

Focus areas:
- Real-time market news and breaking developments
- Economic indicators and policy announcements
- Corporate actions and earnings results
- Global market influences on Indian markets
- Sector-specific trends and regulatory updates

Provide comprehensive news summary with sources and timestamps for further analysis.""",
    tools=[google_search],
    output_key="market_news_research"
)

# Enhanced market sentiment analyzer with sub-agents
enhanced_sentiment_agent = LlmAgent(
    name="enhanced_market_sentiment_analyzer", 
    model="gemini-2.5-pro",
    description="Advanced market sentiment analysis integrating news, FinBERT sentiment, and pattern detection",
    instruction=MARKET_SENTIMENT_PROMPT,
    tools=[
        AgentTool(load_finbert_agent()),
        AgentTool(load_pattern_detection_agent())
    ],
    output_key="enhanced_sentiment_analysis"
)

# Create sequential workflow: News Research -> Enhanced Sentiment Analysis
market_sentiment_agent = SequentialAgent(
    name="comprehensive_market_sentiment_analyzer",
    description="Comprehensive market sentiment analysis with news research, FinBERT sentiment, and pattern detection",
    sub_agents=[
        news_research_agent,        # Step 1: Research latest market news
        enhanced_sentiment_agent    # Step 2: Analyze sentiment with FinBERT and patterns
    ]
)

# Export the agent
root_agent = market_sentiment_agent


