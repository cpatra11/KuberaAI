"""
Quick diagnostic script to identify the tool conflict in parallel agents
"""

import sys
sys.path.insert(0, ".")

def check_agent_tools():
    """Check each agent's tools to identify conflicts"""
    
    try:
        # Import the agents that are in parallel groups
        from financial_advisor.sub_agents.regulatory_compliance_checker import root_agent as regulatory_agent
        from financial_advisor.sub_agents.market_sentiment_analyzer import root_agent as sentiment_agent
        from financial_advisor.sub_agents.goal_feasibility_analyzer import root_agent as feasibility_agent
        from financial_advisor.sub_agents.timeline_calculator import root_agent as timeline_agent
        from financial_advisor.sub_agents.alternative_goal_suggester import root_agent as alternative_agent
        from financial_advisor.sub_agents.stock_analyzer import stock_analyzer_agent
        from financial_advisor.sub_agents.mutual_fund_analyzer import mutual_fund_analyzer_agent
        from financial_advisor.sub_agents.bond_analyzer import bond_analyzer_agent
        from financial_advisor.sub_agents.tax_optimization_agent import root_agent as tax_agent
        
        print("🔍 Analyzing ParallelAgent configurations...\n")
        
        # Check search_validation_parallel group
        print("1️⃣ search_validation_parallel:")
        print(f"   - regulatory_compliance_agent: {getattr(regulatory_agent, 'tools', None)}")
        print(f"   - market_sentiment_agent: {getattr(sentiment_agent, 'tools', None)}")
        
        # Check goal_analysis_parallel group 
        print("\n2️⃣ goal_analysis_parallel:")
        print(f"   - goal_feasibility_agent: {getattr(feasibility_agent, 'tools', None)}")
        print(f"   - timeline_calculator_agent: {getattr(timeline_agent, 'tools', None)}")
        print(f"   - alternative_goal_agent: {getattr(alternative_agent, 'tools', None)}")
        
        # Check enhanced_market_analysis group
        print("\n3️⃣ enhanced_market_analysis:")
        print(f"   - stock_analyzer_agent: {getattr(stock_analyzer_agent, 'tools', None)}")
        print(f"   - mutual_fund_analyzer_agent: {getattr(mutual_fund_analyzer_agent, 'tools', None)}")  
        print(f"   - bond_analyzer_agent: {getattr(bond_analyzer_agent, 'tools', None)}")
        print(f"   - tax_optimization_agent: {getattr(tax_agent, 'tools', None)}")
        
        # Analyze tool types
        print("\n🔍 Tool Type Analysis:")
        
        agents_and_tools = [
            ("regulatory_compliance_agent", getattr(regulatory_agent, 'tools', [])),
            ("market_sentiment_agent", getattr(sentiment_agent, 'tools', [])),
            ("goal_feasibility_agent", getattr(feasibility_agent, 'tools', [])),
            ("timeline_calculator_agent", getattr(timeline_agent, 'tools', [])),
            ("alternative_goal_agent", getattr(alternative_agent, 'tools', [])),
            ("stock_analyzer_agent", getattr(stock_analyzer_agent, 'tools', [])),
            ("mutual_fund_analyzer_agent", getattr(mutual_fund_analyzer_agent, 'tools', [])),
            ("bond_analyzer_agent", getattr(bond_analyzer_agent, 'tools', [])),
            ("tax_optimization_agent", getattr(tax_agent, 'tools', []))
        ]
        
        for name, tools in agents_and_tools:
            if not tools:
                print(f"   ✓ {name}: No tools")
            else:
                tool_types = [type(tool).__name__ for tool in tools]
                print(f"   ⚡ {name}: {len(tools)} tools - {tool_types}")
                
        print("\n✅ Analysis complete!")
        
    except Exception as e:
        print(f"❌ Error during analysis: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    check_agent_tools()
