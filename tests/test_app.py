"""
Unit tests for the Flask application
"""

import pytest
import json
from app import app, preprocess, extract_features

@pytest.fixture
def client():
    """Create test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestPreprocessing:
    """Test preprocessing functions"""
    
    def test_preprocess_basic(self):
        """Test basic preprocessing"""
        text = "What is Machine Learning?"
        result = preprocess(text)
        assert result == "what is machine learning"
    
    def test_preprocess_special_chars(self):
        """Test special character handling"""
        text = "Cost is $100"
        result = preprocess(text)
        assert "dollar" in result
    
    def test_preprocess_contractions(self):
        """Test contraction expansion"""
        text = "I can't do this"
        result = preprocess(text)
        assert "can not" in result or "cannot" in result


class TestFeatureExtraction:
    """Test feature extraction"""
    
    def test_extract_features_basic(self):
        """Test basic feature extraction"""
        q1 = "What is Python?"
        q2 = "What is Java?"
        features, _, _ = extract_features(q1, q2)
        
        assert 'q1_len' in features
        assert 'q2_len' in features
        assert 'word_common' in features
        assert features['word_common'] >= 1  # "what" and "is" are common
    
    def test_extract_features_identical(self):
        """Test identical questions"""
        q1 = "What is AI?"
        q2 = "What is AI?"
        features, _, _ = extract_features(q1, q2)
        
        assert features['word_common'] == features['q1_num_words']
        assert features['fuzz_ratio'] == 100


class TestAPIEndpoints:
    """Test API endpoints"""
    
    def test_health_endpoint(self, client):
        """Test health check endpoint"""
        response = client.get('/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'status' in data
        assert data['status'] == 'healthy'
    
    def test_predict_endpoint_valid(self, client):
        """Test predict endpoint with valid data"""
        payload = {
            'question1': 'What is machine learning?',
            'question2': 'Can you explain machine learning?'
        }
        response = client.post('/predict',
                              data=json.dumps(payload),
                              content_type='application/json')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'is_duplicate' in data
        assert 'confidence' in data
        assert 'features' in data
    
    def test_predict_endpoint_missing_fields(self, client):
        """Test predict endpoint with missing fields"""
        payload = {'question1': 'What is AI?'}
        response = client.post('/predict',
                              data=json.dumps(payload),
                              content_type='application/json')
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_predict_endpoint_empty_questions(self, client):
        """Test predict endpoint with empty questions"""
        payload = {'question1': '', 'question2': ''}
        response = client.post('/predict',
                              data=json.dumps(payload),
                              content_type='application/json')
        
        assert response.status_code == 400
    
    def test_batch_predict_endpoint(self, client):
        """Test batch predict endpoint"""
        payload = {
            'pairs': [
                {'question1': 'Q1', 'question2': 'Q2'},
                {'question1': 'Q3', 'question2': 'Q4'}
            ]
        }
        response = client.post('/batch_predict',
                              data=json.dumps(payload),
                              content_type='application/json')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'results' in data
        assert len(data['results']) == 2
    
    def test_metrics_endpoint(self, client):
        """Test metrics endpoint"""
        response = client.get('/metrics')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'model_type' in data
        assert 'accuracy' in data


class TestEdgeCases:
    """Test edge cases"""
    
    def test_very_long_questions(self, client):
        """Test with very long questions"""
        long_q = "What is " + "machine learning " * 100
        payload = {'question1': long_q, 'question2': long_q}
        response = client.post('/predict',
                              data=json.dumps(payload),
                              content_type='application/json')
        
        assert response.status_code == 200
    
    def test_special_characters(self, client):
        """Test with special characters"""
        payload = {
            'question1': 'What is @#$%?',
            'question2': 'Explain &*()!'
        }
        response = client.post('/predict',
                              data=json.dumps(payload),
                              content_type='application/json')
        
        assert response.status_code == 200
    
    def test_unicode_characters(self, client):
        """Test with unicode characters"""
        payload = {
            'question1': 'What is 机器学习?',
            'question2': 'Explain 人工智能'
        }
        response = client.post('/predict',
                              data=json.dumps(payload),
                              content_type='application/json')
        
        assert response.status_code == 200


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
