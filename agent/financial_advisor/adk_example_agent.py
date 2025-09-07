"""
Example ADK agent implementation following best practices from ADK_COMPLETE_GUIDE.md
This shows how to properly structure agents with function tools instead of class-based approaches
"""

from google.adk.agents import LlmAgent, SequentialAgent, ParallelAgent
from google.adk.tools import google_search, FunctionTool
from google.adk.tools.agent_tool import AgentTool

# Import our ADK-compliant function tools
from .adk_function_tools import (
    get_current_market_status,
    calculate_sip_returns,
    get_tax_saving_options,
    assess_risk_profile,
    get_mutual_fund_recommendations,
    calculate_goal_based_investment
)

# Example 1: Simple agent with single function tool (ADK compliant)
market_data_agent = LlmAgent(
    name="market_data_agent",
    model="gemini-2.5-pro",
    description="Provides current Indian market status and trading information",
    instruction="""You are a Market Data Agent for Indian financial markets.

Use the get_current_market_status tool to fetch real-time market data including:
- Nifty 50 and Sensex levels
- Market hours and trading status
- Current time and trading day information

Always provide current, accurate market information to help investors make informed decisions.""",
    tools=[FunctionTool(get_current_market_status)],  # Single function tool - ADK compliant
    output_key="market_data"
)

# Example 2: Agent with only search tool (ADK compliant)
news_research_agent = LlmAgent(
    name="news_research_agent", 
    model="gemini-2.5-pro",
    description="Researches latest financial news and market developments",
    instruction="""You are a Financial News Research Agent for Indian markets.

Use Google Search to find and analyze:
- Latest market news and developments
- Corporate earnings and announcements  
- Government policy impacts on markets
- RBI monetary policy updates
- Global events affecting Indian markets

Provide balanced, factual analysis of news impact on investment decisions.""",
    tools=[google_search],  # Single search tool - ADK compliant
    output_key="news_analysis"
)

# Example 3: Agent with SIP calculation tool (ADK compliant)
sip_calculator_agent = LlmAgent(
    name="sip_calculator_agent",
    model="gemini-2.5-pro", 
    description="Calculates SIP returns and investment projections",
    instruction="""You are a SIP Calculator Agent specializing in Indian mutual fund investments.

Use the calculate_sip_returns tool to help investors:
- Calculate future value of SIP investments
- Project returns over different time horizons
- Compare investment scenarios
- Plan monthly investment amounts

Always explain the calculations and assumptions clearly. Emphasize the power of compounding and long-term investing.""",
    tools=[FunctionTool(calculate_sip_returns)],  # Single function tool - ADK compliant
    output_key="sip_calculations"
)

# Example 4: Risk assessment agent (ADK compliant)
risk_assessment_agent = LlmAgent(
    name="risk_assessment_agent",
    model="gemini-2.5-pro",
    description="Assesses investor risk profile and provides suitable investment allocation",
    instruction="""You are a Risk Assessment Agent for Indian investors.

Use the assess_risk_profile tool to evaluate:
- Age and income factors
- Number of dependents
- Investment experience level
- Risk tolerance and capacity

Provide personalized risk categories and suitable asset allocation recommendations. Always emphasize the importance of matching investments to risk profile.""",
    tools=[FunctionTool(assess_risk_profile)],  # Single function tool - ADK compliant
    output_key="risk_profile"
)

# Example 5: Search-only parallel group (ADK compliant)
# All agents use only search tools - this is allowed by Gemini API
search_research_parallel = ParallelAgent(
    name="search_research_parallel",
    sub_agents=[
        LlmAgent(
            name="policy_researcher",
            model="gemini-2.5-pro", 
            instruction="Research government and RBI policy impacts on markets using Google Search",
            tools=[google_search],
            output_key="policy_research"
        ),
        LlmAgent(
            name="sector_researcher", 
            model="gemini-2.5-pro",
            instruction="Research sector-specific news and developments using Google Search",
            tools=[google_search], 
            output_key="sector_research"
        ),
        LlmAgent(
            name="global_researcher",
            model="gemini-2.5-pro",
            instruction="Research global market impacts on Indian markets using Google Search", 
            tools=[google_search],
            output_key="global_research"
        )
    ],
    description="Parallel research across policy, sector, and global factors"
)

# Example 6: Function-tool-only agents in sequence (ADK compliant)
# Each agent has only one function tool - this avoids conflicts
calculation_pipeline = SequentialAgent(
    name="calculation_pipeline",
    sub_agents=[
        risk_assessment_agent,       # Step 1: Assess risk profile
        sip_calculator_agent,        # Step 2: Calculate SIP requirements  
        LlmAgent(
            name="fund_recommender",
            model="gemini-2.5-pro",
            instruction="Recommend mutual funds based on risk profile and timeline using the recommendation tool",
            tools=[FunctionTool(get_mutual_fund_recommendations)],
            output_key="fund_recommendations"
        ),
        LlmAgent(
            name="goal_planner",
            model="gemini-2.5-pro", 
            instruction="Calculate goal-based investment requirements using the planning tool",
            tools=[FunctionTool(calculate_goal_based_investment)],
            output_key="goal_plan"
        )
    ],
    description="Sequential calculation and planning pipeline"
)

# Example 7: Main coordinator agent (ADK compliant)
enhanced_financial_advisor = LlmAgent(
    name="enhanced_financial_advisor",
    model="gemini-2.5-pro",
    description="Enhanced Indian Investment Advisory System with proper ADK structure",
    instruction="""You are an Enhanced Financial Advisor for Indian investors.

You coordinate specialized agents to provide comprehensive financial advice:

1. Use search research agents for market and news analysis
2. Use calculation agents for SIP and goal planning
3. Use assessment agents for risk profiling
4. Synthesize all inputs into actionable investment recommendations

Always provide:
- Risk-appropriate recommendations
- Proper disclaimers about investment risks
- Educational content about financial concepts
- India-specific tax and regulatory considerations

Remember: This is for educational purposes only. Always recommend consulting with qualified financial advisors for personalized advice.""",
    tools=[
        AgentTool(agent=search_research_parallel),  # Search-based research
        AgentTool(agent=calculation_pipeline),      # Calculation pipeline
        FunctionTool(get_tax_saving_options)        # Tax planning tool
    ],
    output_key="financial_advice"
)

# Export the main agent following ADK convention
root_agent = enhanced_financial_advisor

