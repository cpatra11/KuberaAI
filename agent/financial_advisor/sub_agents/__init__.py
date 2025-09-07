"""Sub-agents for the Indian Investment Advisory System"""

from .goal_analyzer import goal_analyzer_agent
from .indian_market_researcher import indian_market_researcher
from .stock_analyzer import stock_analyzer_agent
from .mutual_fund_analyzer import mutual_fund_analyzer_agent
from .bond_analyzer import bond_analyzer_agent
from .portfolio_optimizer import portfolio_optimizer_agent
from .risk_analyst import risk_analyst_agent

__all__ = [
    "goal_analyzer_agent",
    "indian_market_researcher",
    "stock_analyzer_agent", 
    "mutual_fund_analyzer_agent",
    "bond_analyzer_agent",
    "portfolio_optimizer_agent",
    "risk_analyst_agent"
]


