# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Indian Investment Advisory System: Comprehensive financial planning for Indian investors"""

from google.adk.agents import LlmAgent, SequentialAgent, ParallelAgent
from google.adk.tools import AgentTool

from . import prompt
from .sub_agents.goal_analyzer import goal_analyzer_agent
from .sub_agents.indian_market_researcher import indian_market_researcher
from .sub_agents.stock_analyzer import stock_analyzer_agent
from .sub_agents.mutual_fund_analyzer import mutual_fund_analyzer_agent
from .sub_agents.bond_analyzer import bond_analyzer_agent
from .sub_agents.portfolio_optimizer import portfolio_optimizer_agent
from .sub_agents.risk_analyst import risk_analyst_agent
from .sub_agents.goal_feasibility_analyzer import root_agent as goal_feasibility_agent
from .sub_agents.alternative_goal_suggester import root_agent as alternative_goal_agent
from .sub_agents.timeline_calculator import root_agent as timeline_calculator_agent

# Enhanced agents
from .sub_agents.data_source_validator import root_agent as data_source_validator
from .sub_agents.regulatory_compliance_checker import root_agent as regulatory_compliance_agent
from .sub_agents.market_sentiment_analyzer import root_agent as market_sentiment_agent
from .sub_agents.tax_optimization_agent import root_agent as tax_optimization_agent
from .sub_agents.portfolio_performance_tracker import root_agent as performance_tracker_agent
from .sub_agents.monte_carlo_analyzer import root_agent as monte_carlo_agent
from .sub_agents.cost_tax_analysis import root_agent as cost_tax_gst_analyzer

MODEL = "gemini-2.5-pro"

# Create search-based validation layer for compliance and sentiment
search_validation_parallel = ParallelAgent(
    name="search_validation_parallel",
    sub_agents=[
        regulatory_compliance_agent,
        market_sentiment_agent
    ],
    description="Parallel validation using search tools for regulatory compliance and market sentiment"
)

# Data source validator runs separately as it has mixed tools
# data_source_validator will run in sequence

# Create goal analysis layer - checks feasibility and suggests alternatives
goal_analysis_parallel = ParallelAgent(
    name="goal_analysis_parallel",
    sub_agents=[
        goal_feasibility_agent,
        timeline_calculator_agent,
        alternative_goal_agent
    ],
    description="Parallel analysis of goal feasibility, timeline calculation, and alternative suggestions"
)

# Create enhanced market analysis layer - only search tools in parallel
enhanced_market_analysis = ParallelAgent(
    name="enhanced_market_analysis",
    sub_agents=[
        stock_analyzer_agent,
        mutual_fund_analyzer_agent,
        bond_analyzer_agent
    ],
    description="Parallel analysis of investment options using search tools only"
)

# Tax optimization runs separately to ensure compatibility
tax_analysis_sequence = SequentialAgent(
    name="tax_analysis_sequence", 
    sub_agents=[
        enhanced_market_analysis,    # Parallel search-only analysis
        tax_optimization_agent       # No-tools agent runs separately
    ],
    description="Market analysis followed by tax optimization"
)

# Advanced analysis agents run separately due to mixed tool types
# monte_carlo_agent (has FunctionTool) and performance_tracker_agent (no tools) run in sequence

# Create comprehensive investment advisory pipeline
enhanced_investment_pipeline = SequentialAgent(
    name="enhanced_investment_pipeline",
    sub_agents=[
        goal_analyzer_agent,                # Step 1: Analyze user goals and financial situation
        data_source_validator,              # Step 2: Validate data sources (mixed tools, runs alone)
        cost_tax_gst_analyzer,              # Step 3: Comprehensive cost, tax & GST analysis (parallel)
        search_validation_parallel,         # Step 4: Parallel compliance and sentiment validation
        goal_analysis_parallel,             # Step 5: Check feasibility and suggest alternatives if needed
        indian_market_researcher,           # Step 6: Research current market conditions
        tax_analysis_sequence,              # Step 7: Market analysis + tax optimization (sequential)
        monte_carlo_agent,                  # Step 8: Monte Carlo simulations (FunctionTool)
        performance_tracker_agent,          # Step 9: Performance analysis (no tools)
        portfolio_optimizer_agent,          # Step 10: Create optimized portfolio
        risk_analyst_agent                  # Step 11: Final risk assessment and validation
    ],
    description="Complete enhanced investment advisory pipeline with comprehensive cost, tax and GST analysis"
)

# Main coordinator agent
financial_coordinator = LlmAgent(
    name="financial_coordinator",
    model=MODEL,
    description=(
        "Enhanced Indian Investment Advisory System that provides comprehensive financial planning "
        "with advanced data validation, regulatory compliance, cost of living analysis, tax optimization, "
        "GST compliance guidance, and probabilistic analysis for Indian investors. Uses cloud storage "
        "for session management and performance tracking."
    ),
    instruction=prompt.ENHANCED_INDIAN_INVESTMENT_COORDINATOR_PROMPT,
    output_key="financial_coordinator_output",
    tools=[
        AgentTool(agent=enhanced_investment_pipeline),
    ],
)

root_agent = financial_coordinator

