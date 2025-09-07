"""
Enhanced function tools following ADK patterns for financial advisory agents
Based on ADK_COMPLETE_GUIDE.md and ADK_SUMMARY.md
"""

from datetime import datetime, timedelta
from typing import Dict, Any, Union, List
import json
import random


def get_current_market_status() -> Dict[str, Any]:
    """Get current Indian market status and trading hours"""
    try:
        now = datetime.now()
        
        # Mock current market data (in real implementation, use API)
        market_data = {
            "status": "success",
            "market_open": True,
            "nifty_50": 21847.90,
            "sensex": 72240.26,
            "market_hours": "9:15 AM - 3:30 PM IST",
            "current_time": now.strftime("%Y-%m-%d %H:%M:%S IST"),
            "trading_day": now.weekday() < 5,  # Monday=0 to Friday=4
            "currency": "INR",
            "last_updated": now.strftime("%Y-%m-%d %H:%M:%S")
        }
        
        return market_data
        
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Failed to get market status: {str(e)}",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }


def calculate_sip_returns(monthly_amount: float, years: int, expected_return: float = 12.0) -> Dict[str, Any]:
    """
    Calculate SIP (Systematic Investment Plan) returns for Indian mutual funds
    
    Args:
        monthly_amount: Monthly SIP amount in INR
        years: Investment period in years  
        expected_return: Expected annual return percentage (default 12%)
    """
    try:
        if monthly_amount <= 0 or years <= 0:
            return {
                "status": "error",
                "error_message": "Monthly amount and years must be positive numbers"
            }
        
        months = years * 12
        monthly_rate = expected_return / 100 / 12
        
        # SIP future value formula: FV = P × ((1 + r)^n - 1) / r × (1 + r)
        if monthly_rate == 0:
            future_value = monthly_amount * months
        else:
            future_value = monthly_amount * (((1 + monthly_rate) ** months - 1) / monthly_rate) * (1 + monthly_rate)
        
        total_invested = monthly_amount * months
        total_returns = future_value - total_invested
        
        return {
            "status": "success",
            "monthly_sip": monthly_amount,
            "investment_period_years": years,
            "total_months": months,
            "expected_annual_return": expected_return,
            "total_invested": round(total_invested, 2),
            "future_value": round(future_value, 2), 
            "total_returns": round(total_returns, 2),
            "return_percentage": round((total_returns / total_invested) * 100, 2),
            "calculation_date": datetime.now().strftime("%Y-%m-%d"),
            "currency": "INR"
        }
        
    except Exception as e:
        return {
            "status": "error", 
            "error_message": f"SIP calculation failed: {str(e)}"
        }


def get_tax_saving_options(income_bracket: str = "middle", investment_limit: float = 150000) -> Dict[str, Any]:
    """
    Get tax saving investment options under Section 80C for Indian investors
    
    Args:
        income_bracket: Income category (low/middle/high)
        investment_limit: Maximum 80C limit (default ₹1.5 lakh)
    """
    try:
        tax_saving_options = {
            "ELSS": {
                "name": "Equity Linked Savings Scheme",
                "lock_in_period": 3,
                "expected_return": "10-15%",
                "risk_level": "High", 
                "liquidity": "Low (3-year lock-in)",
                "suitability": ["middle", "high"]
            },
            "PPF": {
                "name": "Public Provident Fund",
                "lock_in_period": 15,
                "expected_return": "7.1%", 
                "risk_level": "Very Low",
                "liquidity": "Very Low (15-year lock-in)",
                "suitability": ["low", "middle", "high"]
            },
            "NSC": {
                "name": "National Savings Certificate", 
                "lock_in_period": 5,
                "expected_return": "6.8%",
                "risk_level": "Very Low",
                "liquidity": "Low (5-year lock-in)",
                "suitability": ["low", "middle"]
            },
            "Tax_Saver_FD": {
                "name": "Tax Saver Fixed Deposit",
                "lock_in_period": 5,
                "expected_return": "5.5-7%", 
                "risk_level": "Very Low",
                "liquidity": "Low (5-year lock-in)",
                "suitability": ["low", "middle"]
            }
        }
        
        # Filter based on income bracket
        suitable_options = {
            k: v for k, v in tax_saving_options.items() 
            if income_bracket in v["suitability"]
        }
        
        return {
            "status": "success",
            "section": "80C",
            "annual_limit": investment_limit,
            "income_bracket": income_bracket,
            "suitable_options": suitable_options,
            "total_options": len(suitable_options),
            "recommendation": "Diversify across 2-3 options for optimal tax and return benefits",
            "generated_on": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Failed to get tax saving options: {str(e)}"
        }


def assess_risk_profile(age: int, income: float, dependents: int, investment_experience: str = "beginner") -> Dict[str, Any]:
    """
    Assess investor risk profile based on personal parameters
    
    Args:
        age: Investor age in years
        income: Annual income in INR
        dependents: Number of financial dependents
        investment_experience: Experience level (beginner/intermediate/expert)
    """
    try:
        if age < 18 or age > 80:
            return {
                "status": "error",
                "error_message": "Age must be between 18 and 80 years"
            }
        
        # Risk scoring algorithm
        age_score = max(0, 100 - age)  # Younger = higher risk capacity
        income_score = min(50, income / 100000)  # Higher income = higher risk capacity
        dependent_penalty = dependents * 10  # More dependents = lower risk capacity
        
        experience_multiplier = {
            "beginner": 0.8,
            "intermediate": 1.0, 
            "expert": 1.2
        }
        
        base_score = age_score + income_score - dependent_penalty
        risk_score = base_score * experience_multiplier.get(investment_experience, 1.0)
        
        # Determine risk category
        if risk_score >= 70:
            risk_category = "Aggressive"
            equity_allocation = "70-90%"
            suitable_investments = ["Small/Mid-cap funds", "Equity mutual funds", "Direct stocks", "ELSS"]
        elif risk_score >= 50:
            risk_category = "Moderate" 
            equity_allocation = "50-70%"
            suitable_investments = ["Large-cap funds", "Hybrid funds", "Balanced funds", "PPF+ELSS combo"]
        elif risk_score >= 30:
            risk_category = "Conservative"
            equity_allocation = "20-40%" 
            suitable_investments = ["Debt funds", "PPF", "NSC", "Tax-saver FDs"]
        else:
            risk_category = "Very Conservative"
            equity_allocation = "0-20%"
            suitable_investments = ["PPF", "NSC", "Fixed deposits", "Government bonds"]
        
        return {
            "status": "success",
            "risk_score": round(risk_score, 1),
            "risk_category": risk_category,
            "equity_allocation_recommended": equity_allocation,
            "suitable_investments": suitable_investments,
            "age_factor": age_score,
            "income_factor": income_score,
            "dependent_penalty": dependent_penalty,
            "experience_level": investment_experience,
            "assessment_date": datetime.now().strftime("%Y-%m-%d"),
            "review_frequency": "Annual or on major life events"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Risk assessment failed: {str(e)}"
        }


def get_mutual_fund_recommendations(risk_category: str, investment_amount: float, goal_timeline: int) -> Dict[str, Any]:
    """
    Get mutual fund recommendations based on risk profile and timeline
    
    Args:
        risk_category: Risk tolerance (Conservative/Moderate/Aggressive)
        investment_amount: Total investment amount in INR
        goal_timeline: Investment timeline in years
    """
    try:
        fund_database = {
            "Conservative": {
                "debt_funds": ["SBI Magnum Income Fund", "ICICI Prudential All Seasons Bond Fund"],
                "hybrid_funds": ["HDFC Balanced Advantage Fund", "SBI Conservative Hybrid Fund"],
                "expected_return": "8-10%",
                "volatility": "Low"
            },
            "Moderate": {
                "large_cap": ["SBI Blue Chip Fund", "ICICI Prudential Bluechip Fund"], 
                "multi_cap": ["HDFC Top 100 Fund", "Axis Bluechip Fund"],
                "hybrid_funds": ["SBI Equity Hybrid Fund", "ICICI Balanced Advantage Fund"],
                "expected_return": "10-12%",
                "volatility": "Medium"
            },
            "Aggressive": {
                "small_cap": ["SBI Small Cap Fund", "HDFC Small Cap Fund"],
                "mid_cap": ["HDFC Mid-Cap Opportunities Fund", "SBI Magnum Midcap Fund"],
                "flexi_cap": ["Parag Parikh Flexi Cap Fund", "PGIM India Flexi Cap Fund"],
                "expected_return": "12-15%",
                "volatility": "High"
            }
        }
        
        # Timeline-based adjustments
        if goal_timeline < 3:
            risk_category = "Conservative"  # Force conservative for short timeline
        elif goal_timeline > 10:
            # Can take more risk for longer timeline
            pass
        
        recommendations = fund_database.get(risk_category, fund_database["Moderate"])
        
        # SIP allocation recommendation
        monthly_sip = round(investment_amount / (goal_timeline * 12), 2)
        
        return {
            "status": "success", 
            "risk_category": risk_category,
            "investment_timeline_years": goal_timeline,
            "total_investment_amount": investment_amount,
            "recommended_monthly_sip": monthly_sip,
            "fund_categories": list(recommendations.keys()),
            "fund_recommendations": recommendations,
            "diversification_tip": "Allocate across 3-4 funds for optimal diversification",
            "rebalancing_frequency": "Quarterly review, annual rebalancing",
            "expense_ratio_check": "Prefer funds with expense ratio < 1.5%",
            "generated_on": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Fund recommendation failed: {str(e)}"
        }


def calculate_goal_based_investment(goal_amount: float, current_savings: float, timeline_years: int, expected_return: float = 12.0) -> Dict[str, Any]:
    """
    Calculate required monthly investment to achieve financial goal
    
    Args:
        goal_amount: Target amount in INR
        current_savings: Current savings towards goal in INR  
        timeline_years: Time to achieve goal in years
        expected_return: Expected annual return percentage
    """
    try:
        if goal_amount <= current_savings:
            return {
                "status": "success",
                "message": "Goal already achieved with current savings!",
                "goal_amount": goal_amount,
                "current_savings": current_savings,
                "surplus": current_savings - goal_amount
            }
        
        remaining_amount = goal_amount - current_savings
        months = timeline_years * 12
        monthly_rate = expected_return / 100 / 12
        
        # Future value of current savings
        fv_current_savings = current_savings * ((1 + monthly_rate) ** months)
        
        # Required amount from future investments
        required_from_sip = goal_amount - fv_current_savings
        
        # Calculate required monthly SIP
        if required_from_sip <= 0:
            monthly_sip_required = 0
        else:
            if monthly_rate == 0:
                monthly_sip_required = required_from_sip / months
            else:
                monthly_sip_required = (required_from_sip * monthly_rate) / (((1 + monthly_rate) ** months - 1) * (1 + monthly_rate))
        
        return {
            "status": "success",
            "goal_amount": goal_amount,
            "current_savings": current_savings,
            "timeline_years": timeline_years,
            "timeline_months": months,
            "expected_annual_return": expected_return,
            "future_value_current_savings": round(fv_current_savings, 2),
            "required_from_new_investments": round(required_from_sip, 2),
            "required_monthly_sip": round(monthly_sip_required, 2),
            "total_monthly_commitment": round(monthly_sip_required, 2),
            "feasibility": "Achievable" if monthly_sip_required < 50000 else "Challenging - Consider extending timeline",
            "calculation_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Goal calculation failed: {str(e)}"
        }


# Export all functions for easy import
__all__ = [
    'get_current_market_status',
    'calculate_sip_returns', 
    'get_tax_saving_options',
    'assess_risk_profile',
    'get_mutual_fund_recommendations',
    'calculate_goal_based_investment'
]

