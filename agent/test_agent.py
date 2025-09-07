#!/usr/bin/env python3
"""Test script to verify agent structure and functionality"""

import os
import sys

def test_import():
    """Test basic import of the agent"""
    try:
        from financial_advisor import root_agent
        print(f"✅ Successfully imported root agent: {root_agent.name}")
        print(f"   Type: {type(root_agent).__name__}")
        print(f"   Model: {root_agent.model}")
        print(f"   Tools: {len(root_agent.tools) if hasattr(root_agent, 'tools') and root_agent.tools else 0}")
        return root_agent
    except Exception as e:
        print(f"❌ Failed to import root agent: {e}")
        return None

def test_agent_tools(agent):
    """Test agent tool configuration"""
    if not hasattr(agent, 'tools') or not agent.tools:
        print("⚠️  Agent has no tools configured")
        return
    
    print(f"\n🔧 Testing {len(agent.tools)} agent tools:")
    for i, tool in enumerate(agent.tools):
        print(f"   Tool {i+1}: {type(tool).__name__}")
        if hasattr(tool, 'agent'):
            print(f"      -> Agent: {tool.agent.name}")
            print(f"      -> Type: {type(tool.agent).__name__}")
            test_sequential_agent_structure(tool.agent)

def test_sequential_agent_structure(seq_agent):
    """Test SequentialAgent structure for tool conflicts"""
    if not hasattr(seq_agent, 'sub_agents') or not seq_agent.sub_agents:
        return
        
    print(f"      -> Sequential Agent '{seq_agent.name}' has {len(seq_agent.sub_agents)} sub-agents:")
    
    for i, sub_agent in enumerate(seq_agent.sub_agents):
        agent_type = type(sub_agent).__name__
        tool_count = 0
        tool_types = []
        
        if hasattr(sub_agent, 'tools') and sub_agent.tools:
            tool_count = len(sub_agent.tools)
            tool_types = [type(tool).__name__ for tool in sub_agent.tools]
        
        if hasattr(sub_agent, 'sub_agents') and sub_agent.sub_agents:
            sub_count = len(sub_agent.sub_agents)
            print(f"         {i+1}. {agent_type} '{sub_agent.name}' - {sub_count} sub-agents")
            test_parallel_agent_tools(sub_agent)
        else:
            print(f"         {i+1}. {agent_type} '{sub_agent.name}' - {tool_count} tools {tool_types}")

def test_parallel_agent_tools(parallel_agent):
    """Test ParallelAgent for tool compatibility issues"""
    if not hasattr(parallel_agent, 'sub_agents') or not parallel_agent.sub_agents:
        return
        
    print(f"            ParallelAgent '{parallel_agent.name}' analysis:")
    
    # Check for tool conflicts in parallel sub-agents
    search_tools = []
    function_tools = []
    no_tools = []
    
    for sub_agent in parallel_agent.sub_agents:
        if not hasattr(sub_agent, 'tools') or not sub_agent.tools:
            no_tools.append(sub_agent.name)
        else:
            for tool in sub_agent.tools:
                tool_type = type(tool).__name__
                if 'search' in str(tool).lower() or tool_type == 'GoogleSearchTool':
                    search_tools.append((sub_agent.name, tool_type))
                elif tool_type == 'FunctionTool':
                    function_tools.append((sub_agent.name, tool_type))
    
    print(f"            - Search tools: {len(search_tools)} agents {[name for name, _ in search_tools]}")
    print(f"            - Function tools: {len(function_tools)} agents {[name for name, _ in function_tools]}")  
    print(f"            - No tools: {len(no_tools)} agents {no_tools}")
    
    # Check for potential ADK conflicts
    if len(search_tools) > 0 and len(function_tools) > 0:
        print("            ⚠️  POTENTIAL CONFLICT: Mixed search and function tools in parallel group")
        print("               Gemini API only allows multiple tools if they are all search tools")
    elif len(function_tools) > 1:
        print("            ⚠️  POTENTIAL CONFLICT: Multiple function tools in parallel group")
        print("               Gemini API may not support multiple non-search tools")
    else:
        print("            ✅ Tool configuration looks compatible")

def main():
    """Main test function"""
    print("🧪 Testing ADK Agent Structure\n")
    
    # Test basic import
    agent = test_import()
    if not agent:
        sys.exit(1)
    
    # Test tool configuration
    test_agent_tools(agent)
    
    print("\n✅ Agent structure tests completed!")

if __name__ == "__main__":
    main()
