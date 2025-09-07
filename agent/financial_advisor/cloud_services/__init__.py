"""Google Cloud Services Integration for Financial Advisory System"""

import os
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import hashlib

try:
    from google.cloud import firestore
    from google.cloud import storage
    from google.cloud import bigquery
    from google.cloud import pubsub_v1
    from google.cloud import scheduler
    GOOGLE_CLOUD_AVAILABLE = True
except ImportError:
    GOOGLE_CLOUD_AVAILABLE = False

@dataclass
class SessionData:
    """Session data structure"""
    session_id: str
    user_id: str
    created_at: datetime
    updated_at: datetime
    goals: Dict[str, Any]
    portfolio_data: Dict[str, Any]
    risk_profile: Dict[str, Any]
    conversation_history: List[Dict[str, Any]]

@dataclass
class MarketData:
    """Market data structure"""
    symbol: str
    price: float
    change_percent: float
    volume: int
    timestamp: datetime
    source: str

class CloudStorageManager:
    """Manages Google Cloud Storage for document and data persistence"""
    
    def __init__(self):
        self.project_id = os.getenv('GOOGLE_CLOUD_PROJECT')
        self.bucket_name = os.getenv('GOOGLE_CLOUD_STORAGE_BUCKET')
        
        if GOOGLE_CLOUD_AVAILABLE and self.project_id:
            self.storage_client = storage.Client(project=self.project_id)
            self.bucket = self.storage_client.bucket(self.bucket_name)
        else:
            self.storage_client = None
            self.bucket = None

    def store_portfolio_snapshot(self, user_id: str, portfolio_data: Dict) -> str:
        """Store portfolio snapshot in Cloud Storage"""
        if not self.bucket:
            return "cloud_storage_not_available"
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        blob_name = f"portfolios/{user_id}/{timestamp}_portfolio.json"
        
        blob = self.bucket.blob(blob_name)
        blob.upload_from_string(json.dumps(portfolio_data, default=str))
        
        return blob_name

    def get_portfolio_history(self, user_id: str, days: int = 30) -> List[Dict]:
        """Retrieve portfolio history from Cloud Storage"""
        if not self.bucket:
            return []
        
        blobs = self.bucket.list_blobs(prefix=f"portfolios/{user_id}/")
        portfolio_history = []
        
        for blob in blobs:
            if blob.time_created > datetime.now() - timedelta(days=days):
                data = json.loads(blob.download_as_string())
                portfolio_history.append({
                    'timestamp': blob.time_created,
                    'data': data
                })
        
        return sorted(portfolio_history, key=lambda x: x['timestamp'], reverse=True)

class FirestoreSessionManager:
    """Manages user sessions and data persistence using Firestore"""
    
    def __init__(self):
        self.project_id = os.getenv('GOOGLE_CLOUD_PROJECT')
        self.database_id = os.getenv('GOOGLE_CLOUD_FIRESTORE_DATABASE', 'financial-advisor-db')
        
        if GOOGLE_CLOUD_AVAILABLE and self.project_id:
            self.db = firestore.Client(project=self.project_id, database=self.database_id)
        else:
            self.db = None

    def create_session(self, user_input: str) -> str:
        """Create a new session and return session ID"""
        if not self.db:
            return "offline_session"
        
        # Generate session ID from user input hash + timestamp
        session_id = hashlib.md5(f"{user_input}_{datetime.now()}".encode()).hexdigest()[:12]
        
        session_data = {
            'session_id': session_id,
            'created_at': datetime.now(),
            'updated_at': datetime.now(),
            'initial_query': user_input,
            'status': 'active',
            'goals': {},
            'analysis_results': {},
            'recommendations': {}
        }
        
        self.db.collection('sessions').document(session_id).set(session_data)
        return session_id

    def update_session(self, session_id: str, data: Dict[str, Any]) -> bool:
        """Update session with analysis results"""
        if not self.db:
            return False
        
        try:
            doc_ref = self.db.collection('sessions').document(session_id)
            doc_ref.update({
                **data,
                'updated_at': datetime.now()
            })
            return True
        except Exception as e:
            print(f"Error updating session: {e}")
            return False

    def get_session(self, session_id: str) -> Optional[Dict]:
        """Retrieve session data"""
        if not self.db:
            return None
        
        doc = self.db.collection('sessions').document(session_id).get()
        return doc.to_dict() if doc.exists else None

    def store_analysis_result(self, session_id: str, agent_name: str, result: Dict) -> bool:
        """Store individual agent analysis results"""
        if not self.db:
            return False
        
        analysis_data = {
            'session_id': session_id,
            'agent_name': agent_name,
            'result': result,
            'timestamp': datetime.now(),
            'confidence_score': result.get('confidence', 0.0)
        }
        
        self.db.collection('analysis_results').add(analysis_data)
        return True

class BigQueryDataManager:
    """Manages market data and analytics using BigQuery"""
    
    def __init__(self):
        self.project_id = os.getenv('GOOGLE_CLOUD_PROJECT')
        self.dataset_id = os.getenv('GOOGLE_CLOUD_BIGQUERY_DATASET', 'indian_market_data')
        
        if GOOGLE_CLOUD_AVAILABLE and self.project_id:
            self.client = bigquery.Client(project=self.project_id)
        else:
            self.client = None

    def store_market_data(self, market_data: List[MarketData]) -> bool:
        """Store market data in BigQuery"""
        if not self.client:
            return False
        
        table_id = f"{self.project_id}.{self.dataset_id}.market_data"
        
        rows_to_insert = []
        for data in market_data:
            rows_to_insert.append({
                'symbol': data.symbol,
                'price': data.price,
                'change_percent': data.change_percent,
                'volume': data.volume,
                'timestamp': data.timestamp,
                'source': data.source
            })
        
        errors = self.client.insert_rows_json(table_id, rows_to_insert)
        return len(errors) == 0

    def get_historical_data(self, symbol: str, days: int = 30) -> List[Dict]:
        """Retrieve historical market data"""
        if not self.client:
            return []
        
        query = f"""
        SELECT symbol, price, change_percent, volume, timestamp, source
        FROM `{self.project_id}.{self.dataset_id}.market_data`
        WHERE symbol = @symbol 
        AND timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL @days DAY)
        ORDER BY timestamp DESC
        """
        
        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("symbol", "STRING", symbol),
                bigquery.ScalarQueryParameter("days", "INT64", days)
            ]
        )
        
        results = self.client.query(query, job_config=job_config)
        return [dict(row) for row in results]

    def analyze_market_trends(self, sector: str = None) -> Dict[str, Any]:
        """Analyze market trends using BigQuery ML or statistical functions"""
        if not self.client:
            return {}
        
        query = f"""
        SELECT 
            symbol,
            AVG(price) as avg_price,
            STDDEV(price) as price_volatility,
            AVG(change_percent) as avg_change,
            COUNT(*) as data_points
        FROM `{self.project_id}.{self.dataset_id}.market_data`
        WHERE timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 30 DAY)
        GROUP BY symbol
        ORDER BY avg_change DESC
        """
        
        results = self.client.query(query)
        return {row['symbol']: dict(row) for row in results}

class PubSubNotificationManager:
    """Manages real-time notifications and updates using Pub/Sub"""
    
    def __init__(self):
        self.project_id = os.getenv('GOOGLE_CLOUD_PROJECT')
        self.topic_name = os.getenv('GOOGLE_CLOUD_PUBSUB_TOPIC', 'market-updates')
        
        if GOOGLE_CLOUD_AVAILABLE and self.project_id:
            self.publisher = pubsub_v1.PublisherClient()
            self.subscriber = pubsub_v1.SubscriberClient()
            self.topic_path = self.publisher.topic_path(self.project_id, self.topic_name)
        else:
            self.publisher = None
            self.subscriber = None

    def publish_market_update(self, update_data: Dict) -> bool:
        """Publish market update notification"""
        if not self.publisher:
            return False
        
        message_data = json.dumps(update_data).encode('utf-8')
        
        try:
            future = self.publisher.publish(self.topic_path, message_data)
            future.result()  # Wait for publish to complete
            return True
        except Exception as e:
            print(f"Error publishing message: {e}")
            return False

    def publish_portfolio_alert(self, user_id: str, alert_data: Dict) -> bool:
        """Publish portfolio-specific alerts"""
        if not self.publisher:
            return False
        
        message = {
            'user_id': user_id,
            'alert_type': alert_data.get('type', 'general'),
            'message': alert_data.get('message', ''),
            'priority': alert_data.get('priority', 'medium'),
            'timestamp': datetime.now().isoformat()
        }
        
        return self.publish_market_update(message)

# Singleton instances for easy access
storage_manager = CloudStorageManager()
session_manager = FirestoreSessionManager()
bigquery_manager = BigQueryDataManager()
pubsub_manager = PubSubNotificationManager()

