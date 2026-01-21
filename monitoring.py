"""
Model Monitoring and A/B Testing Framework
"""

import json
import time
from datetime import datetime
from collections import defaultdict
import numpy as np

class ModelMonitor:
    """Monitor model predictions and performance"""
    
    def __init__(self):
        self.predictions = []
        self.start_time = time.time()
        self.metrics = defaultdict(list)
    
    def log_prediction(self, prediction_data):
        """Log a prediction for monitoring"""
        self.predictions.append({
            'timestamp': datetime.now().isoformat(),
            'is_duplicate': prediction_data.get('is_duplicate'),
            'confidence': prediction_data.get('confidence'),
            'features': prediction_data.get('features', {})
        })
        
        # Update metrics
        self.metrics['confidence_scores'].append(prediction_data.get('confidence', 0))
        self.metrics['predictions'].append(prediction_data.get('is_duplicate', 0))
    
    def get_statistics(self):
        """Get monitoring statistics"""
        if not self.predictions:
            return {
                'total_predictions': 0,
                'uptime_seconds': time.time() - self.start_time
            }
        
        confidences = self.metrics['confidence_scores']
        predictions = self.metrics['predictions']
        
        return {
            'total_predictions': len(self.predictions),
            'uptime_seconds': time.time() - self.start_time,
            'avg_confidence': np.mean(confidences) if confidences else 0,
            'min_confidence': np.min(confidences) if confidences else 0,
            'max_confidence': np.max(confidences) if confidences else 0,
            'duplicate_rate': np.mean(predictions) if predictions else 0,
            'predictions_per_minute': len(self.predictions) / ((time.time() - self.start_time) / 60),
            'last_prediction': self.predictions[-1]['timestamp'] if self.predictions else None
        }
    
    def check_drift(self, threshold=0.1):
        """Check for model drift"""
        if len(self.predictions) < 100:
            return {'drift_detected': False, 'message': 'Insufficient data'}
        
        recent = self.metrics['predictions'][-100:]
        historical = self.metrics['predictions'][:-100] if len(self.metrics['predictions']) > 100 else []
        
        if not historical:
            return {'drift_detected': False, 'message': 'No historical data'}
        
        recent_rate = np.mean(recent)
        historical_rate = np.mean(historical)
        
        drift = abs(recent_rate - historical_rate)
        
        return {
            'drift_detected': drift > threshold,
            'drift_magnitude': drift,
            'recent_duplicate_rate': recent_rate,
            'historical_duplicate_rate': historical_rate
        }


class ABTestFramework:
    """A/B Testing framework for model comparison"""
    
    def __init__(self):
        self.model_a_results = []
        self.model_b_results = []
        self.traffic_split = 0.5  # 50-50 split
    
    def assign_variant(self, user_id=None):
        """Assign user to variant A or B"""
        if user_id:
            # Consistent assignment based on user_id
            return 'A' if hash(user_id) % 2 == 0 else 'B'
        else:
            # Random assignment
            return 'A' if np.random.random() < self.traffic_split else 'B'
    
    def log_result(self, variant, prediction, actual=None):
        """Log A/B test result"""
        result = {
            'timestamp': datetime.now().isoformat(),
            'prediction': prediction,
            'actual': actual,
            'confidence': prediction.get('confidence')
        }
        
        if variant == 'A':
            self.model_a_results.append(result)
        else:
            self.model_b_results.append(result)
    
    def get_comparison(self):
        """Compare model A and B performance"""
        if not self.model_a_results or not self.model_b_results:
            return {'error': 'Insufficient data for comparison'}
        
        a_confidences = [r['confidence'] for r in self.model_a_results if r['confidence']]
        b_confidences = [r['confidence'] for r in self.model_b_results if r['confidence']]
        
        return {
            'model_a': {
                'total_predictions': len(self.model_a_results),
                'avg_confidence': np.mean(a_confidences) if a_confidences else 0,
                'std_confidence': np.std(a_confidences) if a_confidences else 0
            },
            'model_b': {
                'total_predictions': len(self.model_b_results),
                'avg_confidence': np.mean(b_confidences) if b_confidences else 0,
                'std_confidence': np.std(b_confidences) if b_confidences else 0
            },
            'winner': 'A' if np.mean(a_confidences) > np.mean(b_confidences) else 'B'
        }
    
    def statistical_significance(self):
        """Check if difference is statistically significant"""
        from scipy import stats
        
        a_confidences = [r['confidence'] for r in self.model_a_results if r['confidence']]
        b_confidences = [r['confidence'] for r in self.model_b_results if r['confidence']]
        
        if len(a_confidences) < 30 or len(b_confidences) < 30:
            return {'significant': False, 'message': 'Need at least 30 samples per variant'}
        
        t_stat, p_value = stats.ttest_ind(a_confidences, b_confidences)
        
        return {
            'significant': p_value < 0.05,
            'p_value': p_value,
            't_statistic': t_stat,
            'confidence_level': 0.95
        }


class PerformanceTracker:
    """Track API performance metrics"""
    
    def __init__(self):
        self.response_times = []
        self.error_count = 0
        self.success_count = 0
    
    def log_request(self, response_time, success=True):
        """Log API request"""
        self.response_times.append(response_time)
        if success:
            self.success_count += 1
        else:
            self.error_count += 1
    
    def get_metrics(self):
        """Get performance metrics"""
        if not self.response_times:
            return {'message': 'No data'}
        
        return {
            'avg_response_time': np.mean(self.response_times),
            'p50_response_time': np.percentile(self.response_times, 50),
            'p95_response_time': np.percentile(self.response_times, 95),
            'p99_response_time': np.percentile(self.response_times, 99),
            'total_requests': len(self.response_times),
            'success_rate': self.success_count / (self.success_count + self.error_count),
            'error_rate': self.error_count / (self.success_count + self.error_count)
        }


# Global instances
monitor = ModelMonitor()
ab_test = ABTestFramework()
performance = PerformanceTracker()
