# Test Configuration - Minimal agent to isolate the tool issue

from google.adk.agents import LlmAgent, SequentialAgent, ParallelAgent
from google.adk.tools import AgentTool

from . import prompt
from .sub_agents.stock_analyzer import stock_analyzer_agent
from .sub_agents.mutual_fund_analyzer import mutual_fund_analyzer_agent

MODEL = "gemini-2.5-pro"

# Test with only two search-tool agents in parallel
test_parallel = ParallelAgent(
    name="test_parallel",
    sub_agents=[
        stock_analyzer_agent,
        mutual_fund_analyzer_agent
    ],
    description="Test parallel agent with only search tools"
)

# Minimal test coordinator
test_coordinator = LlmAgent(
    name="test_coordinator",
    model=MODEL,
    description="Minimal test coordinator to isolate tool compatibility issues",
    instruction="You are a test coordinator. Use the provided tools to analyze investment options.",
    output_key="test_output",
    tools=[
        AgentTool(agent=test_parallel),
    ],
)

root_agent = test_coordinator

