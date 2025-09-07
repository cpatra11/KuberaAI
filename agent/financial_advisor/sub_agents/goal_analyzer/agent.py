"""Goal Analyzer Agent with improved error handling"""

from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from typing import Optional
import json


def analyze_financial_goal(
    goal_description: Optional[str] = None,
    target_amount: Optional[float] = None,
    current_savings: Optional[float] = None,
    monthly_surplus: Optional[float] = None,
    time_horizon: Optional[int] = None,
    risk_tolerance: str = "Moderate",
    liquidity_needs: str = "Medium",
    income: float = 50000.0
) -> dict:
    """
    Analyze financial goal feasibility and provide recommendations.
    
    Args:
        goal_description: Description of the financial goal
        target_amount: Target amount needed (optional for non-goal queries)
        current_savings: Current savings amount (optional)
        monthly_surplus: Monthly surplus available (optional) 
        time_horizon: Time horizon in years (optional)
        risk_tolerance: Risk tolerance level
        liquidity_needs: Liquidity requirements
        income: Current monthly income
        
    Returns:
        dict: Analysis results with feasibility and recommendations
    """
    try:
        # Handle non-goal queries gracefully
        if not target_amount or not goal_description or "sentiment" in (goal_description or "").lower():
            return {
                "message": "This appears to be a non-goal query. Routing to appropriate analysis.",
                "goal_description": goal_description or "No description provided",
                "requires_different_workflow": True,
                "suggested_workflow": "sentiment_analysis" if goal_description and "sentiment" in goal_description.lower() else "general_analysis"
            }
        
        # Original goal analysis logic
        required_monthly_sip = (target_amount or 0) / ((time_horizon or 1) * 12) if time_horizon else 0
        feasibility_score = min(100, ((monthly_surplus or 0) / max(required_monthly_sip, 1)) * 100)
        
        if feasibility_score >= 80:
            feasibility = "Highly Feasible"
            recommendation = "Your goal is well within reach. Consider increasing the target or diversifying investments."
        elif feasibility_score >= 60:
            feasibility = "Feasible"
            recommendation = "Your goal is achievable with disciplined saving and appropriate investment strategy."
        elif feasibility_score >= 40:
            feasibility = "Challenging"
            recommendation = "Consider extending timeline, increasing monthly contributions, or reassessing the target amount."
        else:
            feasibility = "Requires Adjustment" 
            recommendation = "Significant adjustments needed in timeline, target amount, or monthly contributions."
        
        return {
            "goal_description": goal_description or "No description provided",
            "target_amount": target_amount,
            "current_savings": current_savings,
            "monthly_surplus": monthly_surplus,
            "time_horizon": time_horizon,
            "risk_tolerance": risk_tolerance,
            "liquidity_needs": liquidity_needs,
            "required_monthly_sip": required_monthly_sip,
            "feasibility_score": feasibility_score,
            "feasibility": feasibility,
            "recommendation": recommendation,
            "income": income
        }
        
    except Exception as e:
        return {
            "error": f"Goal analysis failed: {str(e)}",
            "goal_description": goal_description or "No description provided",
            "requires_manual_review": True
        }


GOAL_ANALYSIS_PROMPT = """You are a Goal Analysis Specialist for Indian financial planning.

**Core Responsibilities:**
1. **Goal Feasibility Assessment** - Evaluate if financial goals are realistic
2. **Timeline Optimization** - Recommend optimal time horizons
3. **Contribution Planning** - Calculate required monthly investments
4. **Risk Alignment** - Match strategies with risk tolerance
5. **Progress Tracking** - Design milestone monitoring systems

**For Non-Goal Queries:**
If the query is not about financial goal planning (e.g., market sentiment analysis), respond with:
"This query requires specialized analysis. Please use the appropriate workflow for [sentiment analysis/stock analysis/general analysis]."

**For Goal Analysis Queries:**
Use the analyze_financial_goal function when you have sufficient information about:
- Target amount or goal description
- Time horizon
- Current financial situation
- Risk tolerance

**Analysis Framework:**
- Assess goal feasibility based on current financial capacity
- Calculate required monthly SIP amounts
- Evaluate risk-return alignment
- Provide timeline optimization suggestions
- Include tax-efficient investment strategies

**Indian Context Considerations:**
- Include PPF, EPF, and other tax-saving instruments
- Consider inflation impact (6-7% annually)
- Factor in life stage and family responsibilities
- Include emergency fund recommendations
- Address liquidity needs for Indian investors

Always provide practical, actionable recommendations with clear reasoning and risk disclaimers."""

goal_analyzer_agent = LlmAgent(
    name="goal_analyzer",
    model="gemini-2.5-pro", 
    description="Analyzes financial goals and provides feasibility assessment",
    instruction=GOAL_ANALYSIS_PROMPT,
    tools=[FunctionTool(analyze_financial_goal)],
    output_key="goal_analysis"
)

# Export the agent
root_agent = goal_analyzer_agent


