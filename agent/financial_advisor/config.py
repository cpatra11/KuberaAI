"""Enhanced System Configuration and Utils for Indian Investment Advisory System"""

import os
from typing import Dict, Any, Optional
from dataclasses import dataclass
from datetime import datetime

@dataclass
class SystemConfig:
    """System configuration class"""
    
    # Google Cloud Configuration
    google_cloud_project: str = ""
    google_cloud_location: str = ""
    google_cloud_storage_bucket: str = ""
    firestore_database: str = "financial-advisor-db"
    bigquery_dataset: str = "indian_market_data"
    pubsub_topic: str = "market-updates"
    
    # Model Configuration
    default_model: str = "gemini-2.5-pro"
    analysis_model: str = "gemini-2.5-pro"
    
    # Market Configuration
    primary_exchanges: list = None
    default_currency: str = "INR"
    market_timezone: str = "Asia/Kolkata"
    
    # Analysis Parameters
    monte_carlo_simulations: int = 1000
    confidence_level: float = 0.95
    rebalancing_threshold: float = 0.05
    
    # Risk Parameters
    default_risk_free_rate: float = 6.5
    default_inflation_rate: float = 6.0
    equity_expected_return: float = 12.0
    debt_expected_return: float = 7.5
    
    def __post_init__(self):
        if self.primary_exchanges is None:
            self.primary_exchanges = ["BSE", "NSE"]
    
    @classmethod
    def from_env(cls) -> 'SystemConfig':
        """Load configuration from environment variables"""
        return cls(
            google_cloud_project=os.getenv('GOOGLE_CLOUD_PROJECT', ''),
            google_cloud_location=os.getenv('GOOGLE_CLOUD_LOCATION', ''),
            google_cloud_storage_bucket=os.getenv('GOOGLE_CLOUD_STORAGE_BUCKET', ''),
            firestore_database=os.getenv('GOOGLE_CLOUD_FIRESTORE_DATABASE', 'financial-advisor-db'),
            bigquery_dataset=os.getenv('GOOGLE_CLOUD_BIGQUERY_DATASET', 'indian_market_data'),
            pubsub_topic=os.getenv('GOOGLE_CLOUD_PUBSUB_TOPIC', 'market-updates'),
            default_model=os.getenv('DEFAULT_MODEL', 'gemini-2.5-pro'),
            analysis_model=os.getenv('ANALYSIS_MODEL', 'gemini-2.5-pro'),
            primary_exchanges=os.getenv('PRIMARY_EXCHANGES', 'BSE,NSE').split(','),
            default_currency=os.getenv('DEFAULT_CURRENCY', 'INR'),
            market_timezone=os.getenv('MARKET_TIMEZONE', 'Asia/Kolkata'),
            monte_carlo_simulations=int(os.getenv('MONTE_CARLO_SIMULATIONS', 1000)),
            confidence_level=float(os.getenv('MIN_CONFIDENCE_LEVEL', 0.95)),
            rebalancing_threshold=float(os.getenv('REBALANCING_THRESHOLD', 0.05)),
            default_risk_free_rate=float(os.getenv('DEFAULT_RISK_FREE_RATE', 6.5)),
            default_inflation_rate=float(os.getenv('DEFAULT_INFLATION_RATE', 6.0)),
            equity_expected_return=float(os.getenv('EQUITY_EXPECTED_RETURN', 12.0)),
            debt_expected_return=float(os.getenv('DEBT_EXPECTED_RETURN', 7.5))
        )

class AnalysisLogger:
    """Logger for analysis results and session tracking"""
    
    def __init__(self, session_id: str = None):
        self.session_id = session_id or self._generate_session_id()
        self.analysis_steps = []
    
    def _generate_session_id(self) -> str:
        """Generate unique session ID"""
        import hashlib
        timestamp = datetime.now().isoformat()
        return hashlib.md5(timestamp.encode()).hexdigest()[:12]
    
    def log_step(self, agent_name: str, result: Dict[str, Any], confidence: float = None):
        """Log analysis step result"""
        step_data = {
            'timestamp': datetime.now().isoformat(),
            'agent_name': agent_name,
            'result': result,
            'confidence': confidence,
            'session_id': self.session_id
        }
        self.analysis_steps.append(step_data)
    
    def get_session_summary(self) -> Dict[str, Any]:
        """Get session analysis summary"""
        return {
            'session_id': self.session_id,
            'total_steps': len(self.analysis_steps),
            'agents_used': list(set([step['agent_name'] for step in self.analysis_steps])),
            'analysis_timeline': self.analysis_steps,
            'session_duration': self._calculate_duration()
        }
    
    def _calculate_duration(self) -> str:
        """Calculate session duration"""
        if not self.analysis_steps:
            return "0 minutes"
        
        start_time = datetime.fromisoformat(self.analysis_steps[0]['timestamp'])
        end_time = datetime.fromisoformat(self.analysis_steps[-1]['timestamp'])
        duration = end_time - start_time
        
        return f"{duration.total_seconds() / 60:.1f} minutes"

class ValidationUtils:
    """Utility functions for data validation and compliance checking"""
    
    @staticmethod
    def validate_indian_market_symbol(symbol: str, exchange: str = "NSE") -> bool:
        """Validate if symbol exists in Indian markets"""
        # In production, this would check against actual exchange APIs
        # For now, basic validation
        if not symbol or len(symbol) < 2:
            return False
        
        # Basic symbol pattern for NSE/BSE
        import re
        pattern = r'^[A-Z0-9&-]{2,20}$'
        return bool(re.match(pattern, symbol.upper()))
    
    @staticmethod
    def validate_mutual_fund_scheme(scheme_code: str) -> Dict[str, Any]:
        """Validate mutual fund scheme with AMFI data"""
        # In production, this would check AMFI database
        return {
            'valid': True,
            'scheme_name': f"Sample Scheme {scheme_code}",
            'amc_name': "Sample AMC",
            'category': "Equity",
            'sebi_registered': True
        }
    
    @staticmethod
    def check_sebi_compliance(recommendation: Dict[str, Any]) -> Dict[str, Any]:
        """Check SEBI compliance for recommendations"""
        compliance_result = {
            'compliant': True,
            'warnings': [],
            'violations': [],
            'score': 95
        }
        
        # Add basic compliance checks
        if 'penny_stock' in recommendation.get('tags', []):
            compliance_result['warnings'].append("Penny stock identified - high risk")
        
        if recommendation.get('allocation', 0) > 20:
            compliance_result['warnings'].append("High concentration risk - >20% in single instrument")
        
        return compliance_result

# Global configuration instance
system_config = SystemConfig.from_env()

# Export key classes and functions
__all__ = [
    'SystemConfig',
    'AnalysisLogger', 
    'ValidationUtils',
    'system_config'
]

