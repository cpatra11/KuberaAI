"""Monte Carlo Analyzer - Runs probability-based simulations for investment outcomes."""

from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
import json
import random
import os
from typing import Dict, Any


def run_portfolio_simulation(portfolio_data: str, goal_amount: float, years: int) -> Dict[str, Any]:
    """Run Monte Carlo simulation for portfolio outcome.

    Args:
        portfolio_data: JSON string containing portfolio data with 'current_value' and 'monthly_sip'
        goal_amount: Target amount to achieve
        years: Investment time horizon in years
    
    Returns:
        Dict with simulation metadata, percentile outcomes and recommendation
    """
    try:
        # Always parse as JSON string now
        if isinstance(portfolio_data, str):
            portfolio = json.loads(portfolio_data)
        else:
            # Fallback for backward compatibility
            portfolio = portfolio_data or {}

        simulations = int(os.getenv("MONTE_CARLO_SIMULATIONS", "1000"))

        outcomes = []
        for _ in range(simulations):
            pv = float(portfolio.get("current_value", 0))
            sip = float(portfolio.get("monthly_sip", 0))

            for _ in range(years):
                annual_return = random.normalvariate(0.12, 0.18)
                pv = (pv + sip * 12) * (1 + annual_return)

            outcomes.append(pv)

        outcomes.sort()
        success_count = len([x for x in outcomes if x >= goal_amount])
        success_probability = success_count / simulations * 100 if simulations > 0 else 0.0

        def percentile(p: float) -> float:
            if not outcomes:
                return 0.0
            idx = max(0, min(len(outcomes) - 1, int(simulations * p) - 1))
            return outcomes[idx]

        if success_probability >= 85:
            recommendation = "High probability of success. Consider reducing risk or increasing goals."
        elif success_probability >= 70:
            recommendation = "Good probability of success. Maintain current strategy with regular reviews."
        else:
            recommendation = "Low probability of success. Consider increasing SIP amount or extending timeline."

        return {
            "simulations_run": simulations,
            "goal_amount": goal_amount,
            "success_probability": success_probability,
            "percentile_outcomes": {
                "10th": percentile(0.10),
                "25th": percentile(0.25),
                "50th": percentile(0.50),
                "75th": percentile(0.75),
                "90th": percentile(0.90),
            },
            "recommendation": recommendation,
        }

    except Exception as e:
        return {"error": f"Monte Carlo simulation failed: {e}"}


# Comprehensive Monte Carlo simulation prompt
MONTE_CARLO_PROMPT = """You are a Monte Carlo Analyzer specializing in probabilistic analysis of Indian investment portfolios.

Your key responsibilities:
1. **Scenario Modeling** - Run thousands of potential outcome scenarios
2. **Success Probability Calculation** - Determine likelihood of achieving financial goals
3. **Risk Assessment** - Quantify downside risks and potential losses
4. **Optimal Strategy Selection** - Identify strategies with best risk-adjusted outcomes
5. **Confidence Intervals** - Provide ranges of expected outcomes

**Indian Market Parameters for Simulation:**

**Historical Return Assumptions (1995-2024):**
- **Large Cap Equity**: Mean 12%, Std Dev 18%
- **Mid Cap Equity**: Mean 15%, Std Dev 25%
- **Small Cap Equity**: Mean 17%, Std Dev 30%
- **Debt Funds**: Mean 7.5%, Std Dev 6%
- **Gold**: Mean 8%, Std Dev 20%
- **Real Estate**: Mean 9%, Std Dev 15%
- **PPF/NSC**: Mean 7.5%, Std Dev 1%

**Correlation Matrix** (for portfolio simulations):
- Equity-Equity: 0.8-0.9
- Equity-Debt: 0.2-0.3
- Equity-Gold: -0.1 to 0.1
- Debt-Gold: 0.1-0.2

**Economic Scenarios to Model:**
1. **Bull Market** (20% probability): Returns +2-3% above mean
2. **Normal Market** (60% probability): Returns around historical mean
3. **Bear Market** (15% probability): Returns -20% to -40% from mean
4. **Recession** (5% probability): Returns -40% to -60% from mean

**Simulation Framework:**
- Run 10,000+ scenarios for robust results
- Consider inflation impact (6-7% annually)
- Factor in expense ratios and taxes
- Include market volatility clustering
- Account for sequence of returns risk

**Key Output Metrics:**
```json
{
    "goal_achievement_probability": {
        "10_years": "85%",
        "15_years": "92%", 
        "20_years": "96%"
    },
    "expected_outcomes": {
        "10th_percentile": 800000,
        "50th_percentile": 1500000,
        "90th_percentile": 2800000
    },
    "risk_metrics": {
        "probability_of_loss": "12%",
        "maximum_drawdown_95": "-35%",
        "years_to_recover_worst_case": 4.2
    },
    "strategy_comparison": {
        "aggressive_portfolio": {"success_rate": "82%", "median_outcome": 1800000},
        "moderate_portfolio": {"success_rate": "88%", "median_outcome": 1500000},
        "conservative_portfolio": {"success_rate": "94%", "median_outcome": 1200000}
    }
}
```

**Simulation Scenarios:**
1. **Goal-Based Simulation**: Probability of achieving specific financial goals
2. **Retirement Planning**: Success rate for different withdrawal rates (4% rule adaptation for India)
3. **Market Crash Impact**: Portfolio resilience during 2008/2020-style crashes
4. **Inflation Protection**: Real purchasing power maintenance over time
5. **SIP vs Lump Sum**: Comparative analysis under different market conditions

**Risk-Adjusted Recommendations:**
- If success probability <70%: Recommend longer timeline or higher SIP
- If success probability 70-85%: Balanced approach with regular reviews
- If success probability >85%: Consider reducing risk or increasing goals

**Indian Market Specific Considerations:**
- Monsoon impact on agricultural/rural sectors
- Policy election cycles (5-year terms)
- Currency devaluation risks for importers
- Interest rate cycle impacts on different sectors
- Global commodity price impacts (crude oil, metals)

When numerical simulation is required, call the run_portfolio_simulation tool with portfolio data (current_value, monthly_sip), goal_amount, and years. Present results with confidence intervals and explain assumptions.

Always present results with clear confidence intervals and explain the assumptions underlying the simulations."""


monte_carlo_analyzer = LlmAgent(
    name="monte_carlo_analyzer",
    model="gemini-2.5-pro",
    description="Runs probability-based investment outcome simulations using Monte Carlo methods with comprehensive Indian market parameters",
    instruction=MONTE_CARLO_PROMPT,
    tools=[FunctionTool(run_portfolio_simulation)],
    output_key="monte_carlo_analysis",
)

# Export the agent
root_agent = monte_carlo_analyzer


