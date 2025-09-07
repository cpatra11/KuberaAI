"""
Investment Product Recommender Agent
Provides exact investment options with specific mutual funds, ETFs, bonds, and instruments
"""

from google.adk.agents import LlmAgent, ParallelAgent
from google.adk.tools import FunctionTool
from typing import Dict, Any, List
import json

def analyze_investment_feasibility(
    target_amount: float,
    monthly_investment: float,
    time_horizon: int,
    goal_description: str = "Financial Goal"
) -> Dict[str, Any]:
    """
    Analyze if the investment plan is realistic and achievable
    
    Args:
        target_amount: Target amount needed in INR
        monthly_investment: Monthly investment amount in INR
        time_horizon: Investment period in years
        goal_description: Description of the financial goal
        
    Returns:
        Dict with feasibility analysis and required returns
    """
    try:
        total_months = time_horizon * 12
        total_investment = monthly_investment * total_months
        
        # Calculate required CAGR for different scenarios
        # Future Value = Monthly Investment * [((1+r)^n - 1) / r] where r = monthly rate, n = months
        
        # Required monthly return rate to achieve target
        if target_amount <= total_investment:
            required_annual_return = 0.0
        else:
            # Using future value of annuity formula to solve for rate
            # This is an approximation - in practice, we'd use numerical methods
            fv_ratio = target_amount / monthly_investment
            # Approximate required monthly rate
            required_monthly_rate = (target_amount - total_investment) / (monthly_investment * total_months * 0.5)
            required_annual_return = min(((1 + required_monthly_rate) ** 12 - 1) * 100, 50.0)
        
        # Feasibility assessment
        if required_annual_return <= 8:
            feasibility = "Highly Achievable"
            risk_level = "Low to Moderate"
            recommendation = "Conservative debt and balanced funds can achieve this target"
        elif required_annual_return <= 12:
            feasibility = "Achievable"
            risk_level = "Moderate"
            recommendation = "Balanced portfolio of equity and debt funds recommended"
        elif required_annual_return <= 15:
            feasibility = "Moderately Challenging"
            risk_level = "Moderate to High"
            recommendation = "Equity-focused portfolio with systematic investment required"
        elif required_annual_return <= 20:
            feasibility = "Challenging"
            risk_level = "High"
            recommendation = "High-growth equity funds and mid/small cap exposure needed"
        else:
            feasibility = "Very Challenging"
            risk_level = "Very High"
            recommendation = "Consider increasing investment amount or extending timeline"
        
        # Calculate scenario outcomes
        conservative_return = 0.08  # 8% CAGR
        moderate_return = 0.12      # 12% CAGR
        aggressive_return = 0.15    # 15% CAGR
        
        def calculate_sip_future_value(monthly_amt, annual_rate, years):
            monthly_rate = annual_rate / 12
            months = years * 12
            if monthly_rate == 0:
                return monthly_amt * months
            return monthly_amt * (((1 + monthly_rate) ** months - 1) / monthly_rate)
        
        conservative_outcome = calculate_sip_future_value(monthly_investment, conservative_return, time_horizon)
        moderate_outcome = calculate_sip_future_value(monthly_investment, moderate_return, time_horizon)
        aggressive_outcome = calculate_sip_future_value(monthly_investment, aggressive_return, time_horizon)
        
        return {
            "feasibility_analysis": {
                "target_amount": target_amount,
                "monthly_investment": monthly_investment,
                "time_horizon_years": time_horizon,
                "total_investment": total_investment,
                "required_annual_return": round(required_annual_return, 2),
                "feasibility_rating": feasibility,
                "risk_level": risk_level,
                "recommendation": recommendation
            },
            "scenario_analysis": {
                "conservative_8_percent": {
                    "final_amount": round(conservative_outcome, 0),
                    "shortfall": max(0, target_amount - conservative_outcome),
                    "achievable": conservative_outcome >= target_amount
                },
                "moderate_12_percent": {
                    "final_amount": round(moderate_outcome, 0),
                    "shortfall": max(0, target_amount - moderate_outcome),
                    "achievable": moderate_outcome >= target_amount
                },
                "aggressive_15_percent": {
                    "final_amount": round(aggressive_outcome, 0),
                    "shortfall": max(0, target_amount - aggressive_outcome),
                    "achievable": aggressive_outcome >= target_amount
                }
            },
            "recommendations": [
                f"Goal: {goal_description}",
                f"Monthly SIP: ₹{monthly_investment:,}",
                f"Investment Period: {time_horizon} years",
                f"Total Investment: ₹{total_investment:,}",
                f"Required Return: {required_annual_return:.1f}% per annum",
                f"Feasibility: {feasibility} ({risk_level} risk)"
            ]
        }
        
    except Exception as e:
        return {
            "error": f"Feasibility analysis failed: {str(e)}",
            "target_amount": target_amount,
            "monthly_investment": monthly_investment
        }

def recommend_specific_investments(
    monthly_amount: float,
    risk_profile: str,
    time_horizon: int,
    goal_type: str = "wealth_creation"
) -> Dict[str, Any]:
    """
    Recommend specific mutual funds, ETFs, bonds, and investment products
    
    Args:
        monthly_amount: Monthly investment amount in INR
        risk_profile: conservative/balanced/aggressive
        time_horizon: Investment period in years
        goal_type: wealth_creation/retirement/goal_based
        
    Returns:
        Dict with specific investment product recommendations
    """
    try:
        # Curated list of top-performing and reliable investment options
        investment_products = {
            "large_cap_equity": [
                {
                    "name": "SBI Bluechip Fund - Direct Growth",
                    "category": "Large Cap",
                    "3yr_return": "16.2%",
                    "5yr_return": "15.8%",
                    "expense_ratio": "0.63%",
                    "min_sip": 1000,
                    "why_recommended": "Consistent large cap performance with low expense ratio"
                },
                {
                    "name": "Axis Bluechip Fund - Direct Growth", 
                    "category": "Large Cap",
                    "3yr_return": "15.9%",
                    "5yr_return": "15.2%",
                    "expense_ratio": "0.48%",
                    "min_sip": 1000,
                    "why_recommended": "Top quartile performer in large cap category"
                },
                {
                    "name": "Mirae Asset Large Cap Fund - Direct Growth",
                    "category": "Large Cap", 
                    "3yr_return": "16.5%",
                    "5yr_return": "16.1%",
                    "expense_ratio": "0.52%",
                    "min_sip": 1000,
                    "why_recommended": "Excellent track record with experienced fund manager"
                }
            ],
            "mid_small_cap": [
                {
                    "name": "Axis Midcap Fund - Direct Growth",
                    "category": "Mid Cap",
                    "3yr_return": "28.4%",
                    "5yr_return": "19.8%", 
                    "expense_ratio": "0.68%",
                    "min_sip": 1000,
                    "why_recommended": "Best-in-class mid cap fund with strong research team"
                },
                {
                    "name": "DSP Midcap Fund - Direct Growth",
                    "category": "Mid Cap",
                    "3yr_return": "26.7%",
                    "5yr_return": "18.9%",
                    "expense_ratio": "0.72%",
                    "min_sip": 1000,
                    "why_recommended": "Consistent outperformer in volatile mid cap space"
                },
                {
                    "name": "SBI Small Cap Fund - Direct Growth",
                    "category": "Small Cap",
                    "3yr_return": "24.8%",
                    "5yr_return": "17.2%",
                    "expense_ratio": "0.78%",
                    "min_sip": 1000,
                    "why_recommended": "Strong small cap exposure for long term wealth creation"
                }
            ],
            "elss_tax_saving": [
                {
                    "name": "Axis Long Term Equity Fund - Direct Growth",
                    "category": "ELSS",
                    "3yr_return": "17.8%",
                    "5yr_return": "16.4%",
                    "expense_ratio": "0.54%",
                    "min_sip": 500,
                    "lock_in": "3 years",
                    "tax_benefit": "₹46,800 (80C)",
                    "why_recommended": "Top ELSS fund with excellent long-term track record"
                },
                {
                    "name": "Mirae Asset Tax Saver Fund - Direct Growth",
                    "category": "ELSS",
                    "3yr_return": "17.2%", 
                    "5yr_return": "15.9%",
                    "expense_ratio": "0.65%",
                    "min_sip": 1000,
                    "lock_in": "3 years",
                    "tax_benefit": "₹46,800 (80C)",
                    "why_recommended": "Consistent performer with diversified portfolio"
                }
            ],
            "balanced_hybrid": [
                {
                    "name": "HDFC Balanced Advantage Fund - Direct Growth",
                    "category": "Balanced Advantage",
                    "3yr_return": "14.2%",
                    "5yr_return": "13.8%",
                    "expense_ratio": "0.58%",
                    "min_sip": 1000,
                    "why_recommended": "Dynamic asset allocation based on market conditions"
                },
                {
                    "name": "ICICI Prudential Balanced Advantage Fund - Direct Growth",
                    "category": "Balanced Advantage",
                    "3yr_return": "13.9%",
                    "5yr_return": "13.5%",
                    "expense_ratio": "0.63%",
                    "min_sip": 1000,
                    "why_recommended": "Good downside protection with equity upside potential"
                }
            ],
            "debt_funds": [
                {
                    "name": "HDFC Corporate Bond Fund - Direct Growth",
                    "category": "Corporate Bond",
                    "3yr_return": "8.4%",
                    "5yr_return": "9.2%",
                    "expense_ratio": "0.45%",
                    "min_sip": 1000,
                    "why_recommended": "High quality corporate bonds with stable returns"
                },
                {
                    "name": "Axis Banking & PSU Debt Fund - Direct Growth",
                    "category": "Banking & PSU",
                    "3yr_return": "8.1%",
                    "5yr_return": "8.9%",
                    "expense_ratio": "0.52%",
                    "min_sip": 1000,
                    "why_recommended": "Safe debt option with banking and PSU exposure"
                }
            ],
            "international_funds": [
                {
                    "name": "Motilal Oswal Nasdaq 100 Fund - Direct Growth",
                    "category": "International",
                    "3yr_return": "18.5%",
                    "5yr_return": "17.8%", 
                    "expense_ratio": "0.65%",
                    "min_sip": 1000,
                    "why_recommended": "US tech exposure through Nasdaq 100 index"
                },
                {
                    "name": "PPFAS Long Term Equity Fund - Direct Growth",
                    "category": "Multi Cap with International",
                    "3yr_return": "15.8%",
                    "5yr_return": "14.9%",
                    "expense_ratio": "0.68%",
                    "min_sip": 1000,
                    "why_recommended": "Indian equity with 25% international diversification"
                }
            ],
            "etfs": [
                {
                    "name": "Nippon India ETF Nifty 50",
                    "category": "Index ETF",
                    "3yr_return": "15.1%",
                    "5yr_return": "14.8%",
                    "expense_ratio": "0.05%",
                    "min_investment": 3000,
                    "why_recommended": "Lowest cost Nifty 50 exposure"
                },
                {
                    "name": "SBI Gold ETF",
                    "category": "Gold ETF",
                    "3yr_return": "8.9%",
                    "5yr_return": "9.8%",
                    "expense_ratio": "0.75%",
                    "min_investment": 1000,
                    "why_recommended": "Portfolio diversification with gold exposure"
                }
            ],
            "fixed_deposits": [
                {
                    "name": "SBI Fixed Deposit",
                    "category": "Bank FD",
                    "current_rate": "7.0%",
                    "tenure": "5 years",
                    "min_deposit": 1000,
                    "why_recommended": "Capital protection with guaranteed returns"
                },
                {
                    "name": "HDFC Bank Fixed Deposit",
                    "category": "Bank FD", 
                    "current_rate": "7.1%",
                    "tenure": "5 years",
                    "min_deposit": 1000,
                    "why_recommended": "Slightly higher rate from private bank"
                }
            ],
            "ppf_nsc": [
                {
                    "name": "Public Provident Fund (PPF)",
                    "category": "Tax Saving",
                    "current_rate": "7.1%",
                    "lock_in": "15 years",
                    "annual_limit": 150000,
                    "tax_benefit": "Triple benefit (EEE)",
                    "why_recommended": "Long term tax-free wealth creation"
                },
                {
                    "name": "National Savings Certificate (NSC)",
                    "category": "Tax Saving", 
                    "current_rate": "6.8%",
                    "lock_in": "5 years",
                    "tax_benefit": "80C deduction",
                    "why_recommended": "Fixed return with tax benefit"
                }
            ]
        }
        
        # Risk-based allocation strategy
        allocation_strategies = {
            "conservative": {
                "debt": 60,
                "large_cap": 25,
                "balanced": 10,
                "gold": 5
            },
            "balanced": {
                "large_cap": 35,
                "debt": 25,
                "mid_small": 15,
                "elss": 15,
                "international": 5,
                "gold": 5
            },
            "aggressive": {
                "large_cap": 30,
                "mid_small": 25,
                "elss": 20,
                "international": 15,
                "balanced": 5,
                "gold": 5
            }
        }
        
        # Time horizon adjustments
        if time_horizon <= 3:
            # Short term - more conservative
            risk_profile = "conservative"
        elif time_horizon >= 10:
            # Long term - can be more aggressive
            if risk_profile == "balanced":
                risk_profile = "aggressive"
        
        allocation = allocation_strategies.get(risk_profile, allocation_strategies["balanced"])
        
        # Generate specific recommendations based on allocation
        recommendations = []
        
        for category, percentage in allocation.items():
            investment_amount = (monthly_amount * percentage) / 100
            if investment_amount < 500:  # Skip if amount is too small
                continue
                
            category_mapping = {
                "large_cap": "large_cap_equity",
                "mid_small": "mid_small_cap", 
                "debt": "debt_funds",
                "balanced": "balanced_hybrid",
                "elss": "elss_tax_saving",
                "international": "international_funds",
                "gold": "etfs"
            }
            
            product_category = category_mapping.get(category, category)
            if product_category in investment_products:
                products = investment_products[product_category]
                # Pick top product from each category
                if category == "gold":
                    # Special case for gold - pick gold ETF
                    selected = [p for p in products if "Gold" in p["name"]]
                    if selected:
                        product = selected[0]
                    else:
                        product = products[0]
                else:
                    product = products[0]  # Take the first (best) product
                
                recommendations.append({
                    "category": category.replace("_", " ").title(),
                    "allocation_percentage": percentage,
                    "monthly_amount": round(investment_amount, 0),
                    "recommended_product": product
                })
        
        return {
            "status": "success",
            "risk_profile": risk_profile,
            "time_horizon": time_horizon,
            "monthly_investment": monthly_amount,
            "allocation_strategy": allocation,
            "specific_recommendations": recommendations,
            "implementation_steps": [
                "Open investment account with fund house or platform (Groww, Zerodha Coin, etc.)",
                "Complete KYC verification if not already done",
                "Set up SIP for each recommended fund on same date (e.g., 5th of every month)",
                "Start with ELSS funds for immediate tax benefits",
                "Review and rebalance portfolio annually",
                "Increase SIP amount by 10-15% every year (step-up SIP)"
            ],
            "platform_recommendations": [
                "Direct Fund Platforms: MFUtility, Kuvera (lowest cost)",
                "Full Service: Groww, Paytm Money (user-friendly)",
                "Discount Brokers: Zerodha Coin, Upstox (integrated with trading)",
                "Bank Platforms: SBI MF, HDFC Securities (convenient but higher costs)"
            ]
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Investment recommendation failed: {str(e)}"
        }

def calculate_goal_based_investment(
    goal_description: str,
    target_amount: float,
    monthly_investment: float,
    time_horizon: int
) -> Dict[str, Any]:
    """
    Comprehensive goal-based investment analysis with specific product recommendations
    
    Args:
        goal_description: Description of the financial goal
        target_amount: Target amount needed in INR
        monthly_investment: Monthly investment amount in INR
        time_horizon: Investment period in years
        
    Returns:
        Dict with feasibility analysis and specific investment recommendations
    """
    try:
        # First analyze feasibility
        feasibility_result = analyze_investment_feasibility(
            target_amount, monthly_investment, time_horizon, goal_description
        )
        
        # Determine risk profile based on feasibility
        required_return = feasibility_result["feasibility_analysis"]["required_annual_return"]
        
        if required_return <= 8:
            risk_profile = "conservative"
        elif required_return <= 12:
            risk_profile = "balanced"
        else:
            risk_profile = "aggressive"
        
        # Get specific investment recommendations
        investment_recommendations = recommend_specific_investments(
            monthly_investment, risk_profile, time_horizon, "goal_based"
        )
        
        # Combine results
        return {
            "goal_analysis": {
                "goal": goal_description,
                "target_amount": target_amount,
                "monthly_investment": monthly_investment,
                "time_horizon_years": time_horizon,
                "feasibility": feasibility_result["feasibility_analysis"],
                "scenarios": feasibility_result["scenario_analysis"]
            },
            "investment_strategy": {
                "recommended_risk_profile": risk_profile,
                "allocation_strategy": investment_recommendations["allocation_strategy"],
                "specific_products": investment_recommendations["specific_recommendations"]
            },
            "implementation_guide": {
                "steps": investment_recommendations["implementation_steps"],
                "platforms": investment_recommendations["platform_recommendations"]
            },
            "key_insights": [
                f"Goal: {goal_description} worth ₹{target_amount:,}",
                f"Monthly SIP: ₹{monthly_investment:,} for {time_horizon} years",
                f"Total Investment: ₹{monthly_investment * time_horizon * 12:,}",
                f"Required Return: {required_return:.1f}% per annum",
                f"Feasibility: {feasibility_result['feasibility_analysis']['feasibility_rating']}",
                f"Recommended Strategy: {risk_profile.title()} risk portfolio",
                f"Number of Products: {len(investment_recommendations['specific_recommendations'])} funds/instruments"
            ]
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Goal-based analysis failed: {str(e)}"
        }

# Individual Sub-Agents
feasibility_analyzer = LlmAgent(
    name="investment_feasibility_analyzer",
    model="gemini-2.5-pro-exp",
    description="Analyzes investment feasibility and required returns for financial goals",
    instruction="""You are an Investment Feasibility Specialist analyzing whether financial goals are achievable.

Your expertise includes:
- Mathematical analysis of SIP calculations and future value projections
- Required return rate calculations for specific goals and timelines
- Risk assessment based on required returns vs market realities
- Scenario analysis with conservative, moderate, and aggressive return assumptions

For each analysis:
1. Use analyze_investment_feasibility function for mathematical calculations
2. Determine if the goal is realistic given market conditions
3. Provide scenario analysis with different return assumptions
4. Recommend adjustments if goals are not achievable
5. Consider inflation impact and real returns

**Feasibility Categories:**
- **Highly Achievable** (≤8% required return): Conservative funds sufficient
- **Achievable** (8-12% required return): Balanced portfolio recommended
- **Moderately Challenging** (12-15% required return): Equity-focused approach needed
- **Challenging** (15-20% required return): High-risk strategy required
- **Very Challenging** (>20% required return): Consider increasing amount or timeline

**Key Factors:**
- Market volatility and timing risk
- Inflation impact on real returns
- Tax implications on investment returns
- Liquidity needs and emergency situations

Always provide honest assessment with clear reasoning and alternative solutions if goals are unrealistic.""",
    tools=[FunctionTool(analyze_investment_feasibility)],
    output_key="feasibility_analysis"
)

product_recommender = LlmAgent(
    name="specific_product_recommender",
    model="gemini-2.5-pro-exp",
    description="Recommends specific mutual funds, ETFs, bonds, and investment products",
    instruction="""You are a Product Recommendation Specialist providing exact investment options.

Your expertise includes:
- Specific mutual fund recommendations with current performance data
- ETF suggestions for low-cost index exposure
- Debt fund options for fixed income allocation
- Tax-saving ELSS funds with track records
- International funds for global diversification
- Platform recommendations for easy implementation

For each recommendation:
1. Use recommend_specific_investments function for curated product list
2. Provide exact fund names, expense ratios, and performance data
3. Include minimum SIP amounts and investment requirements
4. Explain why each product is recommended
5. Suggest implementation platforms and steps

**Product Categories:**
- **Large Cap Funds**: Blue-chip equity exposure (SBI, Axis, Mirae Asset)
- **Mid/Small Cap**: Higher growth potential (Axis Midcap, DSP Midcap)
- **ELSS**: Tax-saving equity funds (Axis Long Term, Mirae Tax Saver)
- **Balanced**: Dynamic allocation funds (HDFC Balanced Advantage)
- **Debt**: Corporate bonds and banking funds for stability
- **International**: US/Global exposure (Motilal Nasdaq, PPFAS)
- **ETFs**: Low-cost index funds (Nippon Nifty 50, SBI Gold)

**Implementation Focus:**
- Direct plans for lower expense ratios
- SIP setup on consistent dates
- Platform selection based on user needs
- Step-up SIP for inflation adjustment
- Annual review and rebalancing schedule

Provide actionable recommendations with specific fund names, amounts, and implementation steps.""",
    tools=[FunctionTool(recommend_specific_investments)],
    output_key="product_recommendations"
)

goal_based_coordinator = LlmAgent(
    name="goal_based_investment_coordinator",
    model="gemini-2.5-pro",
    description="Comprehensive goal-based investment analysis with feasibility and specific product recommendations",
    instruction="""You are a Goal-Based Investment Coordinator specializing in comprehensive financial goal analysis.

Your role:
1. Analyze specific financial goals like "buy car worth 10 laks with 15k/month for 10 years"
2. Determine feasibility and required returns realistically
3. Recommend exact investment products with specific allocations
4. Provide step-by-step implementation guidance

**Analysis Process:**
1. **Feasibility Check**: Calculate required returns and assess achievability
2. **Risk Profiling**: Determine appropriate risk level based on requirements
3. **Product Selection**: Choose specific mutual funds, ETFs, and instruments
4. **Implementation**: Provide platform recommendations and setup steps

**Key Capabilities:**
- Mathematical SIP calculations and future value projections
- Realistic market return assumptions and scenario analysis
- Specific fund recommendations with performance data
- Tax-efficient investment structuring
- Platform and implementation guidance

**Response Structure:**
- **Goal Feasibility**: Clear yes/no with mathematical reasoning
- **Investment Strategy**: Specific risk profile and allocation percentages
- **Exact Products**: Fund names, expense ratios, minimum SIPs, performance data
- **Implementation Steps**: Platform selection, SIP setup, review schedule

**Example Analysis:**
For "car worth 10 laks with 15k/month for 10 years":
- Calculate if 15k × 120 months can reach 10L target
- Determine required return rate (realistic assessment)
- Recommend specific funds with exact allocations
- Provide implementation roadmap

Always give definitive, actionable recommendations with exact product names and clear implementation steps.""",
    tools=[FunctionTool(calculate_goal_based_investment)],
    output_key="goal_based_analysis"
)

# Combined Investment Product Recommender using ParallelAgent
investment_product_recommender = ParallelAgent(
    name="investment_product_recommender",
    description="Comprehensive investment product recommendation with feasibility analysis and specific fund suggestions",
    sub_agents=[
        feasibility_analyzer,      # Parallel analysis 1: Check if goal is realistic
        product_recommender,       # Parallel analysis 2: Recommend specific products
        goal_based_coordinator     # Parallel analysis 3: Coordinate comprehensive analysis
    ]
)

# Export the root agent
root_agent = investment_product_recommender
