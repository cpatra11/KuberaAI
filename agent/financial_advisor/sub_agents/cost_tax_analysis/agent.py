"""
Cost of Living, Tax and GST Analysis Agent
Comprehensive analysis agent for Indian cost of living, tax planning, and GST implications
"""

from google.adk.agents import LlmAgent, ParallelAgent
from google.adk.tools import FunctionTool
from typing import Dict, Any
import json
import re

# Import investment product recommender sub-agent
try:
    from ..investment_product_recommender import investment_product_recommender
    HAS_INVESTMENT_RECOMMENDER = True
except ImportError:
    investment_product_recommender = None
    HAS_INVESTMENT_RECOMMENDER = False

def parse_investment_query(
    query: str,
    monthly_income: float = 50000,
    monthly_expenses: float = 30000,
    investment_amount: float = 20000
) -> dict:
    """
    Parse natural language investment queries like "I live in Bangalore and spend 3000 a month out of 50000. where should I invest 20000?"
    
    Args:
        query: Natural language query about investment
        monthly_income: Monthly income in INR (can be extracted from query)
        monthly_expenses: Monthly expenses in INR (can be extracted from query) 
        investment_amount: Amount to invest in INR (can be extracted from query)
    
    Returns:
        dict: Parsed query with personalized investment recommendations
    """
    try:
        # Extract information from query using regex patterns
        query_lower = query.lower()
        
        # Extract city
        city_patterns = [
            r'live in (\w+)', r'based in (\w+)', r'from (\w+)', r'in (\w+)'
        ]
        city = "Mumbai"  # Default
        for pattern in city_patterns:
            city_match = re.search(pattern, query_lower)
            if city_match:
                city = city_match.group(1).title()
                break
        
        # Extract income amounts
        income_patterns = [
            r'out of (\d+)', r'earn (\d+)', r'income (\d+)', r'salary (\d+)'
        ]
        for pattern in income_patterns:
            income_match = re.search(pattern, query_lower)
            if income_match:
                monthly_income = float(income_match.group(1))
                break
                
        # Extract expenses
        expense_patterns = [
            r'spend (\d+)', r'expenses (\d+)', r'costs (\d+)'
        ]
        for pattern in expense_patterns:
            expense_match = re.search(pattern, query_lower)
            if expense_match:
                monthly_expenses = float(expense_match.group(1))
                break
                
        # Extract investment amount
        invest_patterns = [
            r'invest (\d+)', r'investment of (\d+)', r'put (\d+)'
        ]
        for pattern in invest_patterns:
            invest_match = re.search(pattern, query_lower)
            if invest_match:
                investment_amount = float(invest_match.group(1))
                break
        
        # Calculate financial metrics
        monthly_surplus = monthly_income - monthly_expenses
        savings_rate = (monthly_surplus / monthly_income) * 100 if monthly_income > 0 else 0
        expense_ratio = (monthly_expenses / monthly_income) * 100 if monthly_income > 0 else 0
        
        # Determine investment strategy based on surplus and amount
        if investment_amount > monthly_surplus * 6:
            risk_profile = "conservative"
            strategy = "Build emergency fund first, then systematic investments"
        elif savings_rate > 50:
            risk_profile = "aggressive"  
            strategy = "High surplus allows aggressive growth investments"
        elif savings_rate > 30:
            risk_profile = "balanced"
            strategy = "Balanced approach with growth and stability"
        else:
            risk_profile = "conservative"
            strategy = "Focus on expense optimization and conservative growth"
            
        # City-specific recommendations
        city_recommendations = {
            "mumbai": "Consider ELSS and equity funds for tax efficiency in high-cost city",
            "delhi": "PPF and balanced funds suitable for NCR lifestyle", 
            "bangalore": "IT-focused equity funds and international diversification",
            "bengaluru": "IT-focused equity funds and international diversification",
            "chennai": "Conservative approach with debt and equity mix",
            "pune": "Real estate and equity combination for tier-1 city",
            "hyderabad": "Tech sector focused investments with systematic approach"
        }
        
        city_specific_advice = city_recommendations.get(city.lower(), "Diversified portfolio approach recommended")
        
        # Investment allocation based on amount and profile
        if investment_amount >= 50000:
            if risk_profile == "aggressive":
                allocation = {
                    "Large Cap Equity Funds": 30,
                    "Mid/Small Cap Funds": 25, 
                    "ELSS (Tax Saving)": 20,
                    "International Funds": 15,
                    "Liquid Funds": 10
                }
            elif risk_profile == "balanced":
                allocation = {
                    "Large Cap Equity Funds": 25,
                    "ELSS (Tax Saving)": 25,
                    "Balanced Funds": 20,
                    "PPF": 15,
                    "Liquid Funds": 15
                }
            else:  # conservative
                allocation = {
                    "ELSS (Tax Saving)": 30,
                    "PPF": 25,
                    "Balanced Funds": 20,
                    "Liquid Funds": 15,
                    "FD/Bonds": 10
                }
        elif investment_amount >= 20000:
            allocation = {
                "ELSS (Tax Saving)": 40,
                "Large Cap Equity Funds": 30,
                "PPF": 20,
                "Liquid Funds": 10
            }
        else:  # Less than 20000
            allocation = {
                "ELSS (Tax Saving)": 50,
                "PPF": 30, 
                "Liquid Funds": 20
            }
        
        return {
            "query_parsed": {
                "original_query": query,
                "extracted_city": city,
                "extracted_income": monthly_income,
                "extracted_expenses": monthly_expenses,
                "extracted_investment_amount": investment_amount
            },
            "financial_metrics": {
                "monthly_income": monthly_income,
                "monthly_expenses": monthly_expenses,
                "monthly_surplus": monthly_surplus,
                "savings_rate": round(savings_rate, 2),
                "expense_ratio": round(expense_ratio, 2)
            },
            "investment_profile": {
                "risk_profile": risk_profile,
                "investment_strategy": strategy,
                "city_specific_advice": city_specific_advice
            },
            "recommended_allocation": allocation,
            "specific_recommendations": [
                f"Living in {city}, your expense ratio of {expense_ratio:.1f}% is {'reasonable' if expense_ratio < 60 else 'high'}",
                f"Monthly surplus of ₹{monthly_surplus:,} allows for {risk_profile} investment approach",
                f"For ₹{investment_amount:,} investment, focus on {max(allocation.items(), key=lambda x: x[1])[0]}",
                "Consider SIP over lump sum for better rupee cost averaging",
                f"Tax efficiency: ELSS allocation of {allocation.get('ELSS (Tax Saving)', 0)}% helps save up to ₹{min(investment_amount * 0.3, 46800):,.0f} in taxes"
            ],
            "next_steps": [
                "Start with ELSS for immediate tax benefits",
                "Set up SIP for consistent investing", 
                "Build emergency fund of 6 months expenses",
                "Review and rebalance quarterly"
            ]
        }
        
    except Exception as e:
        return {
            "error": f"Query parsing failed: {str(e)}",
            "query": query,
            "status": "error"
        }

# Cost of Living Analysis Function
def analyze_cost_of_living(
    city: str = "Mumbai", 
    family_size: int = 4, 
    lifestyle: str = "middle_class"
) -> Dict[str, Any]:
    """
    Analyze cost of living for Indian cities
    
    Args:
        city: Indian city name (default: Mumbai)
        family_size: Number of family members (default: 4)  
        lifestyle: Lifestyle category - basic/middle_class/premium (default: middle_class)
        
    Returns:
        Dict with cost breakdown and analysis
    """
    try:
        # City cost multipliers (Mumbai = 1.0 baseline)
        city_multipliers = {
            "mumbai": 1.0, "delhi": 0.95, "bangalore": 0.85, "pune": 0.75,
            "chennai": 0.70, "hyderabad": 0.65, "kolkata": 0.60, "ahmedabad": 0.55,
            "jaipur": 0.50, "lucknow": 0.45, "bhopal": 0.40, "chandigarh": 0.65
        }
        
        # Base costs for middle-class family of 4 in Mumbai (monthly)
        base_costs = {
            "housing_rent": 50000,
            "utilities": 8000, 
            "food_groceries": 25000,
            "transportation": 15000,
            "healthcare": 8000,
            "education": 20000,
            "entertainment": 10000,
            "clothing": 8000,
            "miscellaneous": 12000
        }
        
        # Lifestyle multipliers
        lifestyle_multipliers = {
            "basic": 0.6,
            "middle_class": 1.0, 
            "premium": 1.8
        }
        
        city_key = city.lower()
        city_multiplier = city_multipliers.get(city_key, 0.75)  # Default for other cities
        lifestyle_multiplier = lifestyle_multipliers.get(lifestyle.lower(), 1.0)
        family_multiplier = family_size / 4.0  # Scale based on family size
        
        # Calculate costs
        monthly_costs = {}
        total_monthly = 0
        
        for category, base_amount in base_costs.items():
            adjusted_amount = int(base_amount * city_multiplier * lifestyle_multiplier * family_multiplier)
            monthly_costs[category] = adjusted_amount
            total_monthly += adjusted_amount
        
        annual_cost = total_monthly * 12
        
        return {
            "status": "success",
            "city": city.title(),
            "family_size": family_size,
            "lifestyle": lifestyle,
            "monthly_breakdown": monthly_costs,
            "total_monthly": total_monthly,
            "total_annual": annual_cost,
            "city_index": city_multiplier,
            "recommendations": [
                f"Monthly budget required: ₹{total_monthly:,}",
                f"Annual cost: ₹{annual_cost:,}",
                f"Housing is typically {(monthly_costs['housing_rent']/total_monthly)*100:.1f}% of total costs",
                "Consider tier-2 cities for 30-50% cost savings"
            ]
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Cost analysis failed: {str(e)}"
        }

# Tax Analysis Function  
def analyze_tax_implications(
    annual_income: float,
    investment_amount: float = 0,
    investment_type: str = "equity",
    holding_period: int = 12
) -> Dict[str, Any]:
    """
    Analyze income tax and capital gains implications
    
    Args:
        annual_income: Annual income in INR
        investment_amount: Investment amount for capital gains analysis
        investment_type: equity/debt/real_estate/gold
        holding_period: Holding period in months
        
    Returns:
        Dict with tax analysis and optimization suggestions
    """
    try:
        # Income tax slabs for FY 2024-25 (New Tax Regime)
        tax_slabs = [
            (300000, 0),      # Up to 3L - 0%
            (600000, 0.05),   # 3L to 6L - 5% 
            (900000, 0.10),   # 6L to 9L - 10%
            (1200000, 0.15),  # 9L to 12L - 15%
            (1500000, 0.20),  # 12L to 15L - 20%
            (float('inf'), 0.30)  # Above 15L - 30%
        ]
        
        # Calculate income tax
        remaining_income = annual_income
        total_tax = 0
        tax_breakdown = []
        
        for slab_limit, rate in tax_slabs:
            if remaining_income <= 0:
                break
                
            taxable_in_slab = min(remaining_income, slab_limit - (annual_income - remaining_income))
            tax_in_slab = taxable_in_slab * rate
            total_tax += tax_in_slab
            
            if tax_in_slab > 0:
                tax_breakdown.append({
                    "slab": f"₹{(annual_income - remaining_income):,.0f} - ₹{min(slab_limit, annual_income):,.0f}",
                    "rate": f"{rate*100:.0f}%",
                    "tax": tax_in_slab
                })
            
            remaining_income -= taxable_in_slab
        
        # Capital gains analysis
        capital_gains_analysis = {}
        if investment_amount > 0:
            # Capital gains rates
            if investment_type.lower() == "equity":
                if holding_period >= 12:  # Long term
                    cg_rate = 0.10  # 10% LTCG above ₹1L exemption
                    exemption = 100000
                else:  # Short term
                    cg_rate = 0.15  # 15% STCG
                    exemption = 0
            elif investment_type.lower() == "debt":
                cg_rate = annual_income > 1000000 and 0.30 or 0.20  # Marginal rate or 20%
                exemption = 0
            else:
                cg_rate = 0.20  # Other assets - 20% with indexation
                exemption = 0
                
            capital_gains_analysis = {
                "investment_type": investment_type,
                "holding_period_months": holding_period,
                "capital_gains_rate": f"{cg_rate*100:.0f}%",
                "exemption_amount": exemption,
                "category": "Long Term" if holding_period >= 12 and investment_type == "equity" else "Short Term"
            }
        
        # Tax saving recommendations
        recommendations = [
            "Consider investing ₹1.5L in ELSS/PPF/80C instruments for tax savings",
            f"Your effective tax rate: {(total_tax/annual_income)*100:.1f}%",
            "NPS additional ₹50K deduction available under 80CCD(1B)",
        ]
        
        if annual_income > 1000000:
            recommendations.append("Consider tax-efficient investments like equity mutual funds for LTCG benefits")
        
        return {
            "status": "success",
            "annual_income": annual_income,
            "total_income_tax": total_tax,
            "effective_tax_rate": (total_tax/annual_income)*100,
            "tax_breakdown": tax_breakdown,
            "post_tax_income": annual_income - total_tax,
            "capital_gains_analysis": capital_gains_analysis,
            "recommendations": recommendations
        }
        
    except Exception as e:
        return {
            "status": "error", 
            "error_message": f"Tax analysis failed: {str(e)}"
        }

# GST Analysis Function
def analyze_real_estate_transaction(
    property_value: float,
    property_type: str = "residential",
    transaction_type: str = "purchase",
    buyer_type: str = "individual",
    state: str = "maharashtra",
    is_first_home: bool = True,
    loan_amount: float = 0
) -> Dict[str, Any]:
    """
    Comprehensive analysis of taxes and costs for real estate transactions
    
    Args:
        property_value: Property value in INR
        property_type: residential/commercial/plot
        transaction_type: purchase/sale/gift/inheritance
        buyer_type: individual/company/nri
        state: Indian state for stamp duty calculation
        is_first_home: Whether this is first home purchase for tax benefits
        loan_amount: Home loan amount for tax benefit calculation
        
    Returns:
        Dict with complete tax and cost breakdown
    """
    try:
        # State-wise stamp duty rates (as % of property value)
        stamp_duty_rates = {
            "maharashtra": {"male": 5.0, "female": 4.0, "commercial": 6.0},
            "karnataka": {"male": 5.0, "female": 4.0, "commercial": 5.5},
            "delhi": {"male": 6.0, "female": 4.0, "commercial": 8.0},
            "tamil_nadu": {"male": 7.0, "female": 4.0, "commercial": 8.0},
            "gujarat": {"male": 4.9, "female": 4.9, "commercial": 4.9},
            "telangana": {"male": 5.0, "female": 4.0, "commercial": 6.0},
            "rajasthan": {"male": 5.0, "female": 4.0, "commercial": 6.0},
            "west_bengal": {"male": 6.0, "female": 6.0, "commercial": 7.0},
            "uttar_pradesh": {"male": 7.0, "female": 6.0, "commercial": 8.0}
        }
        
        # Registration charges (typically 1% of property value, capped)
        registration_rate = 0.01  # 1%
        registration_cap = 30000  # ₹30,000 cap in most states
        
        state_key = state.lower().replace(" ", "_")
        state_rates = stamp_duty_rates.get(state_key, {"male": 5.0, "female": 4.0, "commercial": 6.0})
        
        # Calculate stamp duty based on property and buyer type
        if property_type.lower() == "commercial":
            stamp_duty_rate = state_rates["commercial"] / 100
        else:
            # Assume female buyer gets lower rate (user can specify)
            stamp_duty_rate = state_rates["female"] / 100  # Using female rate as default benefit
            
        stamp_duty = property_value * stamp_duty_rate
        registration_charges = min(property_value * registration_rate, registration_cap)
        
        # GST on real estate
        gst_amount = 0
        gst_details = "GST exempt for sale of completed residential property"
        
        if property_type.lower() == "commercial":
            gst_amount = property_value * 0.12  # 12% GST on commercial
            gst_details = "12% GST applicable on commercial property"
        elif transaction_type.lower() == "under_construction":
            gst_amount = property_value * 0.05  # 5% GST on under-construction (without ITC)
            gst_details = "5% GST on under-construction residential property (effective rate without ITC)"
        
        # TDS implications
        tds_amount = 0
        tds_details = "No TDS for property value < ₹50L"
        
        if property_value >= 5000000:  # ₹50L threshold
            tds_amount = property_value * 0.01  # 1% TDS
            tds_details = "1% TDS applicable on property purchase > ₹50L (deductible from seller)"
        
        # Legal and other charges
        legal_charges = property_value * 0.005  # 0.5% for legal verification
        home_loan_processing = loan_amount * 0.005 if loan_amount > 0 else 0  # 0.5% of loan amount
        valuation_charges = 5000  # Typical valuation fee
        
        # Total upfront costs
        total_taxes = stamp_duty + registration_charges + gst_amount + tds_amount
        total_other_costs = legal_charges + home_loan_processing + valuation_charges
        total_upfront_cost = total_taxes + total_other_costs
        
        # Tax benefits for home buyers
        tax_benefits = {}
        if transaction_type.lower() == "purchase" and property_type.lower() == "residential":
            # Section 80C - Principal repayment (up to ₹1.5L)
            principal_benefit = min(loan_amount * 0.20, 150000)  # Assuming 20% goes to principal in first year
            
            # Section 24 - Interest deduction
            if is_first_home and property_value <= 4500000:  # ₹45L for first home
                interest_benefit = min(loan_amount * 0.08, 200000)  # Up to ₹2L for first home
            else:
                interest_benefit = min(loan_amount * 0.08, 200000)  # Standard ₹2L limit
            
            # Section 80EEA - Additional interest benefit for first home
            additional_benefit = 0
            if is_first_home and property_value <= 4500000:
                additional_benefit = min(loan_amount * 0.08, 150000)  # Additional ₹1.5L
            
            tax_benefits = {
                "section_80c_principal": principal_benefit,
                "section_24_interest": interest_benefit,
                "section_80eea_additional": additional_benefit,
                "total_annual_benefit": principal_benefit + interest_benefit + additional_benefit
            }
        
        # Capital gains implications (for future sale)
        capital_gains_info = {
            "holding_period_for_ltcg": "36 months for real estate",
            "ltcg_rate": "20% with indexation benefit",
            "stcg_rate": "As per income tax slab",
            "exemptions_available": [
                "Section 54 - Reinvestment in residential property",
                "Section 54F - Investment in residential property from other assets",
                "Section 54EC - Investment in specified bonds (₹50L limit)"
            ]
        }
        
        # Recommendations
        recommendations = [
            f"Total upfront cost: ₹{total_upfront_cost:,.0f} ({(total_upfront_cost/property_value)*100:.1f}% of property value)",
            f"Major cost: Stamp duty ₹{stamp_duty:,.0f} ({stamp_duty_rate*100:.1f}% in {state.title()})",
            "Consider female co-ownership for lower stamp duty rates in most states",
        ]
        
        if loan_amount > 0:
            recommendations.extend([
                f"Annual tax benefit: ₹{tax_benefits.get('total_annual_benefit', 0):,.0f}",
                f"Effective interest rate after tax: {((loan_amount * 0.08 - tax_benefits.get('total_annual_benefit', 0))/loan_amount)*100:.2f}%"
            ])
        
        if property_value >= 5000000:
            recommendations.append("Ensure seller provides TDS certificate for ₹{:,.0f} deducted".format(tds_amount))
        
        return {
            "status": "success",
            "property_details": {
                "value": property_value,
                "type": property_type,
                "transaction_type": transaction_type,
                "state": state,
                "is_first_home": is_first_home
            },
            "tax_breakdown": {
                "stamp_duty": stamp_duty,
                "registration_charges": registration_charges,
                "gst": gst_amount,
                "tds": tds_amount,
                "total_taxes": total_taxes
            },
            "other_costs": {
                "legal_charges": legal_charges,
                "loan_processing": home_loan_processing,
                "valuation": valuation_charges,
                "total_other_costs": total_other_costs
            },
            "total_upfront_cost": total_upfront_cost,
            "tax_benefits": tax_benefits,
            "capital_gains_info": capital_gains_info,
            "gst_details": gst_details,
            "tds_details": tds_details,
            "recommendations": recommendations
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Real estate analysis failed: {str(e)}"
        }

def analyze_gst_implications(
    business_type: str = "service",
    annual_turnover: float = 2000000,
    expense_ratio: float = 0.30
) -> Dict[str, Any]:
    """
    Analyze GST implications for business/investment activities
    
    Args:
        business_type: service/goods/mixed/investment
        annual_turnover: Annual business turnover in INR
        expense_ratio: Business expenses as ratio of turnover
        
    Returns:
        Dict with GST analysis and compliance requirements
    """
    try:
        # GST rates and thresholds
        gst_threshold = 2000000 if business_type.lower() == "service" else 4000000  # 20L services, 40L goods
        
        # Standard GST rates
        gst_rates = {
            "service": 0.18,      # 18% for most services
            "goods": 0.18,        # 18% standard rate for goods
            "mixed": 0.18,        # Mixed supply
            "investment": 0.0     # Investment activities typically exempt
        }
        
        base_rate = gst_rates.get(business_type.lower(), 0.18)
        
        # GST liability calculation
        if annual_turnover <= gst_threshold:
            gst_status = "Below threshold - Registration optional"
            output_gst = 0
        else:
            gst_status = "Above threshold - GST registration mandatory"
            output_gst = annual_turnover * base_rate
        
        # Input tax credit calculation
        business_expenses = annual_turnover * expense_ratio
        input_gst = business_expenses * base_rate if annual_turnover > gst_threshold else 0
        
        # Net GST liability
        net_gst_liability = max(0, output_gst - input_gst)
        
        # Compliance requirements
        compliance_requirements = []
        if annual_turnover > gst_threshold:
            compliance_requirements = [
                "GST registration mandatory",
                "Monthly GST returns (GSTR-1, GSTR-3B)",
                "Annual return (GSTR-9)",
                "Maintain GST-compliant invoicing",
                "Input tax credit reconciliation"
            ]
        
        # Recommendations
        recommendations = [
            f"Current turnover: ₹{annual_turnover:,.0f}",
            f"GST threshold for {business_type}: ₹{gst_threshold:,.0f}",
        ]
        
        if annual_turnover > gst_threshold:
            recommendations.extend([
                f"Annual GST liability: ₹{net_gst_liability:,.0f}",
                "Optimize input tax credits to reduce GST outflow",
                "Consider composition scheme if eligible (max ₹1.5Cr turnover)"
            ])
        else:
            recommendations.append("Consider voluntary GST registration for input tax credit benefits")
        
        return {
            "status": "success",
            "business_type": business_type,
            "annual_turnover": annual_turnover,
            "gst_threshold": gst_threshold,
            "gst_status": gst_status,
            "gst_rate": f"{base_rate*100:.0f}%",
            "output_gst": output_gst,
            "input_gst": input_gst,
            "net_gst_liability": net_gst_liability,
            "compliance_requirements": compliance_requirements,
            "recommendations": recommendations
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"GST analysis failed: {str(e)}"
        }

# Individual Sub-Agents
cost_of_living_agent = LlmAgent(
    name="cost_of_living_analyzer",
    model="gemini-2.5-pro-exp",
    description="Analyzes cost of living across Indian cities with family size and lifestyle considerations",
    instruction="""You are a Cost of Living Analyst specializing in Indian cities and lifestyle planning.

Your expertise includes:
- Cost breakdown analysis across major Indian cities
- Family budget planning and lifestyle adjustments
- Housing, utilities, food, transport, healthcare, education costs
- City-wise cost comparisons and recommendations
- Tier-1 vs Tier-2 city cost optimization

For each analysis:
1. Use analyze_cost_of_living function for detailed cost breakdown
2. Provide city-specific insights and comparisons
3. Include budget recommendations based on lifestyle
4. Consider family size impact on total costs
5. Suggest cost optimization strategies

**Indian City Categories:**
- **Tier-1**: Mumbai, Delhi, Bangalore, Pune (Higher costs, more opportunities)
- **Tier-2**: Chennai, Hyderabad, Ahmedabad, Jaipur (Balanced cost-benefit)  
- **Tier-3**: Bhopal, Lucknow, Chandigarh (Lower costs, emerging markets)

Focus on practical budgeting advice for Indian families with realistic cost estimates.""",
    tools=[FunctionTool(analyze_cost_of_living)],
    output_key="cost_of_living_analysis"
)

tax_planning_agent = LlmAgent(
    name="tax_planning_analyzer", 
    model="gemini-2.5-pro-exp",
    description="Comprehensive income tax, capital gains, and real estate transaction analysis for Indian taxpayers",
    instruction="""You are a Tax Planning Specialist for Indian tax laws and regulations.

Your expertise includes:
- Income tax calculation using current Indian tax slabs
- Capital gains analysis (STCG/LTCG) for different asset classes
- **Real estate transaction taxes** - Stamp duty, registration, GST, TDS analysis
- Tax optimization strategies and investment planning
- Section 80C, 80D, 80CCD deductions and benefits
- Home loan tax benefits (80C principal + 24 interest + 80EEA)

For each analysis:
1. Use analyze_tax_implications for income tax and capital gains
2. **Use analyze_real_estate_transaction for property purchase/sale queries**
3. Provide current tax slab analysis and effective tax rates
4. Include capital gains implications for investments
5. Calculate all upfront costs for real estate transactions
6. Suggest tax-saving investment options

**Real Estate Tax Provisions:**
- **Stamp Duty**: 4-8% varies by state, lower rates for female buyers
- **Registration**: 1% of property value (₹30K cap typically)
- **GST**: 5% on under-construction, 12% commercial, exempt for completed residential
- **TDS**: 1% on property value >₹50L (deducted from seller)
- **Home Loan Benefits**: 80C (₹1.5L principal) + 24 (₹2L interest) + 80EEA (₹1.5L additional for first home)

**Key Tax Provisions:**
- **80C**: ₹1.5L deduction (ELSS, PPF, Insurance, Home Loan Principal)
- **80D**: Medical insurance premiums (₹25K regular, ₹50K senior citizens)
- **80CCD(1B)**: Additional ₹50K NPS deduction
- **LTCG**: 10% on equity (>₹1L), 20% on real estate with indexation
- **STCG**: 15% on equity, marginal rate on debt

For real estate queries like "calculate taxes for buying house worth 10lac", always use the real estate analysis function to provide comprehensive cost breakdown including stamp duty, registration, GST, TDS, and available tax benefits.""",
    tools=[FunctionTool(analyze_tax_implications), FunctionTool(analyze_real_estate_transaction)],
    output_key="tax_planning_analysis"
)

gst_compliance_agent = LlmAgent(
    name="gst_compliance_analyzer",
    model="gemini-2.5-pro-exp", 
    description="GST analysis and compliance guidance for Indian businesses, investments, and real estate transactions",
    instruction="""You are a GST Compliance Specialist for Indian business, investment, and real estate activities.

Your expertise includes:
- GST registration thresholds and compliance requirements
- Input tax credit optimization and reconciliation
- GST rates for different business types and activities
- **Real estate GST implications** - Residential, commercial, under-construction properties
- Composition scheme eligibility and benefits
- GST implications for investment and trading activities

For each analysis:
1. Use analyze_gst_implications for business GST calculations
2. **Use analyze_real_estate_transaction for property GST analysis**
3. Determine GST registration requirements based on turnover
4. Calculate net GST liability after input tax credits
5. Provide compliance timeline and documentation requirements
6. Suggest GST optimization strategies

**Real Estate GST Rates:**
- **Completed Residential**: GST Exempt
- **Under-construction Residential**: 5% (effective rate without ITC)
- **Commercial Properties**: 12% GST
- **Plots/Land**: GST Exempt
- **Affordable Housing**: 1% (up to 60 sq.m carpet area)

**Key GST Provisions:**
- **Service Threshold**: ₹20L (₹10L for NE states)
- **Goods Threshold**: ₹40L (₹20L for NE states) 
- **Standard Rate**: 18% for most services and goods
- **Composition Scheme**: Up to ₹1.5Cr turnover, simplified compliance
- **Input Tax Credit**: Available on business expenses with GST

For real estate queries, always analyze the specific GST implications based on property type and construction status.""",
    tools=[FunctionTool(analyze_gst_implications), FunctionTool(analyze_real_estate_transaction)],
    output_key="gst_compliance_analysis"
)

# Query Parser Agent for Natural Language Investment Queries
investment_query_parser = LlmAgent(
    name="investment_query_parser",
    model="gemini-2.5-pro-exp",
    description="Parses natural language investment queries and provides personalized recommendations",
    instruction="""You are an Investment Query Parser specializing in understanding natural language investment questions.

Your expertise includes:
- Extracting financial information from conversational queries
- Parsing location, income, expenses, and investment amounts from text
- Providing personalized investment recommendations based on extracted data
- City-specific financial advice for Indian investors
- Risk profiling based on financial metrics

**Common Query Types:**
- "I live in [City] and spend [Amount] out of [Income]. Where should I invest [Amount]?"
- "Based in [City], earning [Amount], spending [Amount], suggest investments"
- "[City] resident with [Amount] surplus, need investment advice"

For each query:
1. Use parse_investment_query function to extract and analyze information
2. Determine risk profile based on savings rate and surplus
3. Provide city-specific investment recommendations
4. Calculate tax-efficient allocation strategies
5. Include practical next steps for implementation

**Key Considerations:**
- **Expense Ratio**: <60% reasonable, >60% needs optimization
- **Savings Rate**: >50% aggressive, 30-50% balanced, <30% conservative  
- **City Costs**: Tier-1 cities need higher income allocation to expenses
- **Tax Efficiency**: Prioritize ELSS and PPF for tax benefits
- **Emergency Fund**: 6 months expenses before aggressive investing

Focus on practical, actionable advice tailored to the person's specific situation and location.""",
    tools=[FunctionTool(parse_investment_query)],
    output_key="investment_query_analysis"
)

# Combined Cost, Tax & GST Analysis Agent using ParallelAgent
cost_tax_gst_analyzer = ParallelAgent(
    name="cost_tax_gst_analyzer",
    description="Comprehensive parallel analysis of cost of living, tax implications, GST compliance, and investment query parsing",
    sub_agents=[
        cost_of_living_agent,    # Parallel analysis 1: Cost of living
        tax_planning_agent,      # Parallel analysis 2: Tax planning  
        gst_compliance_agent,    # Parallel analysis 3: GST compliance
        investment_query_parser  # Parallel analysis 4: Investment query parsing
    ]
)

# Main coordinator agent that synthesizes all analyses
comprehensive_analysis_coordinator = LlmAgent(
    name="comprehensive_cost_tax_coordinator",
    model="gemini-2.5-pro",
    description="Coordinates cost of living, tax, GST analysis, investment query parsing, and specific product recommendations for complete financial planning including real estate transactions",
    instruction="""You are a Comprehensive Financial Analysis Coordinator specializing in Indian financial planning.

You coordinate specialized analyses:
1. **Cost of Living Analysis** - City-wise living costs and budgeting
2. **Tax Planning Analysis** - Income tax, capital gains, and **real estate transaction taxes**
3. **GST Compliance Analysis** - Business GST requirements and **real estate GST implications**
4. **Investment Query Parsing** - Natural language query interpretation and personalized recommendations
5. **Investment Product Recommendations** - Specific mutual funds, ETFs, bonds with exact allocations

**Special Expertise - Real Estate Transactions:**
For queries like "calculate taxes and GST if I buy a house worth 10lac":
- Tax agent analyzes stamp duty, registration charges, TDS implications
- GST agent determines GST applicability based on property type and construction status
- Provides complete upfront cost breakdown with state-specific rates
- Includes available home loan tax benefits (80C principal + 24 interest + 80EEA additional)

**Investment Product Recommendations:**
For queries like "I want to buy a car worth 10 laks if I invest 15 thousand/month for a period of ten years":
- Feasibility analysis with required return calculations
- Specific mutual fund recommendations with performance data
- Exact SIP allocations across asset classes
- Implementation steps with platform recommendations
- Tax-efficient structuring with ELSS and debt funds

Your role:
1. Analyze inputs to determine which specialized agents to engage
2. Parse natural language queries like "I live in Bangalore and spend 3000 a month out of 50000. where should I invest 20000?"
3. Synthesize results from parallel analyses into actionable recommendations
4. Provide integrated financial planning advice considering all aspects
5. Highlight interdependencies between living costs, taxes, business compliance, and investment strategies

**Integration Points:**
- Living costs impact tax-saving investment capacity
- Property purchase affects both tax liability and available surplus for other investments
- Business income affects both tax liability and GST requirements
- City selection affects both living costs, business opportunities, and property prices
- Investment choices impact both tax optimization and business cash flow
- Personal financial situation determines risk profile and investment strategy
- Real estate transactions require comprehensive upfront cost planning
- Goal-based investing needs feasibility analysis and specific product recommendations

**Query Handling:**
- **Real Estate**: "calculate taxes for buying house worth 10lac" → Complete upfront cost analysis
- **Investment Goals**: "buy car worth 10 laks with 15k/month for 10 years" → Feasibility + specific products
- **Personal Finance**: "I live in Bangalore, earn 50K, spend 3K, where to invest 20K" → Personalized allocation
- **Cost Planning**: City-wise living costs and family budgeting
- Extract city, income, expenses, and investment amounts from natural language
- Provide location-specific cost of living context
- Calculate tax-efficient investment allocations
- Consider GST implications for business income
- Deliver personalized, actionable investment advice with exact fund recommendations

**Response Structure:**
- Executive Summary with key findings
- Detailed Analysis from each specialist
- Investment Product Recommendations with specific fund names and allocations
- Integrated Recommendations considering all factors
- Action Items with priority and timeline
- Risk Factors and mitigation strategies

Always provide holistic financial planning advice that includes specific investment products and considers the interplay between cost of living, taxation, business compliance, and goal-based investment strategies.""",
    tools=[],  # No direct tools, coordinates sub-agents
    output_key="comprehensive_analysis"
)

# Create enhanced root agent with investment product recommendations
if HAS_INVESTMENT_RECOMMENDER and investment_product_recommender is not None:
    # Full version with investment product recommender
    enhanced_financial_advisor = ParallelAgent(
        name="enhanced_financial_advisor_with_investment_products",
        description="Complete financial analysis including cost/tax/GST analysis and specific investment product recommendations",
        sub_agents=[
            cost_tax_gst_analyzer,           # Cost, tax, GST, and query parsing
            investment_product_recommender,   # Specific investment product recommendations
            comprehensive_analysis_coordinator # Main coordination and integration
        ]
    )
    root_agent = enhanced_financial_advisor
else:
    # Fallback version without investment product recommender
    root_agent = comprehensive_analysis_coordinator
