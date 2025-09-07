#!/usr/bin/env python3
"""Debug script to identify tool compatibility issues in agent configuration"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from financial_advisor.agent import (
    financial_coordinator,
    enhanced_investment_pipeline,
    enhanced_market_analysis,
    search_validation_parallel,
    goal_analysis_parallel,
)

def analyze_agent_tools(agent, path=""):
    """Recursively analyze agent tools to identify compatibility issues"""
    agent_name = getattr(agent, 'name', 'unknown')
    current_path = f"{path}/{agent_name}" if path else agent_name
    
    print(f"\n=== Analyzing: {current_path} ===")
    print(f"Agent Type: {type(agent).__name__}")
    
    # Check for tools attribute
    if hasattr(agent, 'tools') and agent.tools:
        print(f"Tools ({len(agent.tools)}):")
        for i, tool in enumerate(agent.tools):
            tool_type = type(tool).__name__
            tool_name = getattr(tool, 'name', 'unnamed')
            print(f"  [{i}] {tool_type}: {tool_name}")
            
            # Check if it's a FunctionTool
            if 'FunctionTool' in tool_type:
                func_name = getattr(tool.function, '__name__', 'unknown') if hasattr(tool, 'function') else 'unknown'
                print(f"      Function: {func_name}")
            # Check if it's google_search
            elif hasattr(tool, '__name__') and 'google_search' in str(tool):
                print(f"      Type: Google Search Tool")
    else:
        print("Tools: None")
    
    # If it's a composite agent, analyze sub-agents
    if hasattr(agent, 'sub_agents') and agent.sub_agents:
        print(f"Sub-agents ({len(agent.sub_agents)}):")
        tool_types = set()
        
        for i, sub_agent in enumerate(agent.sub_agents):
            sub_name = getattr(sub_agent, 'name', f'sub_agent_{i}')
            sub_type = type(sub_agent).__name__
            print(f"  [{i}] {sub_type}: {sub_name}")
            
            # Check sub-agent tools
            if hasattr(sub_agent, 'tools') and sub_agent.tools:
                for tool in sub_agent.tools:
                    if 'FunctionTool' in type(tool).__name__:
                        tool_types.add('FunctionTool')
                    elif hasattr(tool, '__name__') and 'google_search' in str(tool):
                        tool_types.add('google_search')
                    else:
                        tool_types.add(type(tool).__name__)
            else:
                tool_types.add('no_tools')
        
        # Check for compatibility issues in ParallelAgent
        if type(agent).__name__ == 'ParallelAgent':
            print(f"\n  ⚠️  PARALLEL AGENT TOOL ANALYSIS:")
            print(f"  Tool types found: {tool_types}")
            
            # Check compatibility
            if 'FunctionTool' in tool_types and 'google_search' in tool_types:
                print(f"  ❌ INCOMPATIBLE: Mixed FunctionTool + google_search")
            elif 'FunctionTool' in tool_types and len(tool_types) > 1 and 'no_tools' not in tool_types:
                print(f"  ❌ POTENTIAL ISSUE: FunctionTool mixed with other tools")
            elif len([t for t in tool_types if t not in ['google_search', 'no_tools']]) > 0:
                print(f"  ❌ POTENTIAL ISSUE: Non-search tools in parallel")
            else:
                print(f"  ✅ COMPATIBLE: All tools are search-compatible")
        
        # Recursively analyze sub-agents
        for sub_agent in agent.sub_agents:
            analyze_agent_tools(sub_agent, current_path)

if __name__ == "__main__":
    print("🔍 Analyzing Agent Tool Configuration...")
    print("=" * 60)
    
    # Analyze main agent
    analyze_agent_tools(financial_coordinator)
    
    print("\n" + "=" * 60)
    print("🔍 Analysis Complete")
