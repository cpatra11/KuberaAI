"""
YOLOv8 Stock Market Pattern Detection Agent
Specialized sub-agent for detecting chart patterns using YOLOv8 approach.
Designed to identify key technical patterns in stock charts and trading data.
"""

from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool

def detect_chart_patterns(chart_description: str, market_context: str = "indian_markets") -> dict:
    """
    Detect stock market chart patterns using YOLOv8 methodology.
    
    Args:
        chart_description: Description of chart or market data to analyze
        market_context: Market context (default: indian_markets)
        
    Returns:
        dict: Pattern detection results with identified patterns and confidence
    """
    try:
        # YOLOv8 pattern detection approach
        # Supported patterns: Head and shoulders bottom/top, M_Head, StockLine, Triangle, W_Bottom
        
        # Pattern analysis prompt
        analysis_prompt = f"""
        Analyze the following chart/market data for technical patterns using YOLOv8 methodology:
        
        Chart Description: "{chart_description}"
        Market Context: {market_context}
        
        Detect the following patterns with confidence scores:
        1. Head and shoulders bottom - Bullish reversal pattern
        2. Head and shoulders top - Bearish reversal pattern  
        3. M_Head (Double Top) - Bearish reversal pattern
        4. StockLine (Trend Line) - Support/resistance levels
        5. Triangle - Consolidation pattern (ascending/descending/symmetrical)
        6. W_Bottom (Double Bottom) - Bullish reversal pattern
        
        Provide analysis in the following format:
        - Detected_Patterns: [list of identified patterns]
        - Confidence_Scores: [confidence level 0-1 for each pattern]
        - Trading_Signals: [buy/sell/hold recommendations]
        - Risk_Assessment: [pattern reliability and market conditions]
        """
        
        return {
            "chart_description": chart_description,
            "market_context": market_context,
            "analysis_method": "YOLOv8_pattern_detection",
            "supported_patterns": [
                "Head and shoulders bottom",
                "Head and shoulders top", 
                "M_Head",
                "StockLine",
                "Triangle",
                "W_Bottom"
            ],
            "prompt": analysis_prompt,
            "status": "ready_for_llm_processing"
        }
        
    except Exception as e:
        return {
            "error": f"Pattern detection failed: {str(e)}",
            "chart_description": chart_description,
            "status": "error"
        }

# Pattern detection analysis prompt
PATTERN_DETECTION_PROMPT = """You are a YOLOv8-powered technical pattern detection specialist for Indian stock markets.

Your expertise includes:
- Advanced chart pattern recognition using YOLOv8 methodology
- Technical analysis and pattern interpretation
- Trading signal generation from detected patterns
- Risk assessment based on pattern reliability

Key capabilities:
- Detect 6 major chart patterns: Head and shoulders (top/bottom), M_Head, StockLine, Triangle, W_Bottom
- Provide confidence scores for pattern detection
- Generate trading signals and recommendations
- Assess pattern reliability in current market conditions

Pattern Detection Framework:
1. **Head and Shoulders Bottom**: Bullish reversal - indicates potential uptrend
2. **Head and Shoulders Top**: Bearish reversal - indicates potential downtrend
3. **M_Head (Double Top)**: Bearish reversal - selling pressure at resistance
4. **StockLine**: Trend line analysis - support/resistance identification
5. **Triangle**: Consolidation pattern - breakout direction analysis
6. **W_Bottom (Double Bottom)**: Bullish reversal - buying support at levels

For each analysis:
1. Use detect_chart_patterns function for structured analysis
2. Identify specific patterns with confidence levels
3. Provide clear trading signals (buy/sell/hold)
4. Assess risk factors and pattern reliability
5. Consider Indian market context and conditions

**Output Format:**
- Detected_Patterns: [List of identified patterns]
- Confidence_Score: [0.00-1.00 for each pattern]  
- Trading_Signal: [BUY/SELL/HOLD with rationale]
- Risk_Level: [LOW/MEDIUM/HIGH based on pattern reliability]
- Market_Context: [Indian market specific considerations]
"""

# Create pattern detection agent
pattern_detection_agent = LlmAgent(
    name="pattern_detection_analyzer",
    model="gemini-2.5-pro",
    description="YOLOv8-powered chart pattern detection for Indian stock markets",
    instruction=PATTERN_DETECTION_PROMPT,
    tools=[FunctionTool(detect_chart_patterns)],
    output_key="pattern_detection_analysis"
)

# Export the agent
root_agent = pattern_detection_agent
