"""
Simple validation script to check agent structure without running ADK
"""
import importlib
import sys
from pathlib import Path

def validate_agent_structure():
    """Validate the agent structure by checking imports and basic configurations"""
    print("🔍 Validating agent structure...")
    
    # Mock the ADK modules to avoid import errors
    class MockLlmAgent:
        def __init__(self, **kwargs):
            self.name = kwargs.get('name', 'unknown')
            self.tools = kwargs.get('tools', [])
            print(f"  ✓ LlmAgent '{self.name}' - Tools: {len(self.tools)}")
    
    class MockParallelAgent:
        def __init__(self, **kwargs):
            self.name = kwargs.get('name', 'unknown')
            self.sub_agents = kwargs.get('sub_agents', [])
            # Check for tool conflicts in parallel agents
            tool_types = []
            for agent in self.sub_agents:
                if hasattr(agent, 'tools'):
                    for tool in agent.tools:
                        tool_type = type(tool).__name__
                        tool_types.append(tool_type)
            
            if len(set(tool_types)) > 1 and 'google_search' in [str(t) for t in tool_types]:
                print(f"  ⚠️  ParallelAgent '{self.name}' - Mixed tool types detected!")
            else:
                print(f"  ✓ ParallelAgent '{self.name}' - Sub-agents: {len(self.sub_agents)}")
    
    class MockSequentialAgent:
        def __init__(self, **kwargs):
            self.name = kwargs.get('name', 'unknown')
            self.sub_agents = kwargs.get('sub_agents', [])
            print(f"  ✓ SequentialAgent '{self.name}' - Sub-agents: {len(self.sub_agents)}")
    
    class MockFunctionTool:
        def __init__(self, func):
            self.func = func
            print(f"  ✓ FunctionTool - Function: {func.__name__ if hasattr(func, '__name__') else 'unknown'}")
    
    class MockAgentTool:
        def __init__(self, **kwargs):
            self.agent = kwargs.get('agent')
            print(f"  ✓ AgentTool - Agent: {self.agent.name if hasattr(self.agent, 'name') else 'unknown'}")
    
    # Mock google_search
    mock_google_search = "google_search"
    
    # Inject mocks into sys.modules
    sys.modules['google'] = type('MockModule', (), {})()
    sys.modules['google.adk'] = type('MockModule', (), {})()
    sys.modules['google.adk.agents'] = type('MockModule', (), {
        'LlmAgent': MockLlmAgent,
        'ParallelAgent': MockParallelAgent,
        'SequentialAgent': MockSequentialAgent
    })()
    sys.modules['google.adk.tools'] = type('MockModule', (), {
        'google_search': mock_google_search,
        'FunctionTool': MockFunctionTool,
        'AgentTool': MockAgentTool
    })()
    
    try:
        # Import the main agent
        from financial_advisor.agent import root_agent
        print(f"✅ Successfully imported root agent: {root_agent.name}")
        return True
        
    except Exception as e:
        print(f"❌ Error importing agent: {e}")
        return False

if __name__ == "__main__":
    success = validate_agent_structure()
    sys.exit(0 if success else 1)
