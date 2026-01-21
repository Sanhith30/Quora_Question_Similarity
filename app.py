from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pickle
import pandas as pd
import numpy as np
import re
from bs4 import BeautifulSoup
from fuzzywuzzy import fuzz
import logging
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Load model and vectorizer
try:
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)
    logger.info("Model loaded successfully")
except Exception as e:
    logger.error(f"Error loading model: {e}")
    model = None

# Preprocessing function
def preprocess(q):
    q = str(q).lower().strip()
    q = q.replace('%', ' percent')
    q = q.replace('$', ' dollar ')
    q = q.replace('₹', ' rupee ')
    q = q.replace('€', ' euro ')
    q = q.replace('@', ' at ')
    q = q.replace('[math]', '')
    
    contractions = {
        "ain't": "am not", "aren't": "are not", "can't": "can not",
        "won't": "will not", "don't": "do not", "doesn't": "does not"
    }
    
    q_decontracted = []
    for word in q.split():
        if word in contractions:
            word = contractions[word]
        q_decontracted.append(word)
    
    q = ' '.join(q_decontracted)
    q = BeautifulSoup(q, 'html.parser').get_text()
    pattern = re.compile('\\W')
    q = re.sub(pattern, ' ', q).strip()
    
    return q

# Feature extraction
def extract_features(q1, q2):
    features = {}
    
    # Preprocess
    q1 = preprocess(q1)
    q2 = preprocess(q2)
    
    # Basic features
    features['q1_len'] = len(q1)
    features['q2_len'] = len(q2)
    features['q1_num_words'] = len(q1.split())
    features['q2_num_words'] = len(q2.split())
    
    # Common words
    w1 = set(q1.split())
    w2 = set(q2.split())
    features['word_common'] = len(w1 & w2)
    features['word_total'] = len(w1) + len(w2)
    features['word_share'] = round(features['word_common'] / features['word_total'], 2) if features['word_total'] > 0 else 0
    
    # Fuzzy features
    features['fuzz_ratio'] = fuzz.ratio(q1, q2)
    features['fuzz_partial_ratio'] = fuzz.partial_ratio(q1, q2)
    features['token_sort_ratio'] = fuzz.token_sort_ratio(q1, q2)
    features['token_set_ratio'] = fuzz.token_set_ratio(q1, q2)
    
    return features, q1, q2

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/predict', methods=['POST'])
def predict():
    """Single prediction endpoint"""
    try:
        data = request.get_json()
        
        # Validation
        if not data or 'question1' not in data or 'question2' not in data:
            return jsonify({'error': 'Missing required fields: question1, question2'}), 400
        
        q1 = data['question1']
        q2 = data['question2']
        
        if not q1 or not q2:
            return jsonify({'error': 'Questions cannot be empty'}), 400
        
        # Extract features
        features, processed_q1, processed_q2 = extract_features(q1, q2)
        
        # Create feature vector (simplified - you'll need to match your actual features)
        feature_vector = pd.DataFrame([features])
        
        # Predict
        prediction = model.predict(feature_vector)[0]
        probability = model.predict_proba(feature_vector)[0]
        
        logger.info(f"Prediction made: {prediction}, Confidence: {max(probability):.2f}")
        
        return jsonify({
            'is_duplicate': int(prediction),
            'confidence': float(max(probability)),
            'probability_duplicate': float(probability[1]),
            'probability_not_duplicate': float(probability[0]),
            'processed_question1': processed_q1,
            'processed_question2': processed_q2,
            'features': features
        })
        
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/batch_predict', methods=['POST'])
def batch_predict():
    """Batch prediction endpoint"""
    try:
        data = request.get_json()
        
        if not data or 'pairs' not in data:
            return jsonify({'error': 'Missing required field: pairs'}), 400
        
        pairs = data['pairs']
        
        if not isinstance(pairs, list):
            return jsonify({'error': 'pairs must be a list'}), 400
        
        results = []
        for idx, pair in enumerate(pairs):
            if 'question1' not in pair or 'question2' not in pair:
                results.append({'error': 'Missing questions', 'index': idx})
                continue
            
            features, _, _ = extract_features(pair['question1'], pair['question2'])
            feature_vector = pd.DataFrame([features])
            
            prediction = model.predict(feature_vector)[0]
            probability = model.predict_proba(feature_vector)[0]
            
            results.append({
                'index': idx,
                'is_duplicate': int(prediction),
                'confidence': float(max(probability)),
                'probability_duplicate': float(probability[1])
            })
        
        logger.info(f"Batch prediction completed: {len(results)} pairs")
        
        return jsonify({'results': results, 'total': len(results)})
        
    except Exception as e:
        logger.error(f"Batch prediction error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/metrics', methods=['GET'])
def metrics():
    """Model performance metrics endpoint"""
    # You can load pre-computed metrics from training
    return jsonify({
        'model_type': 'XGBoost',
        'accuracy': 0.85,  # Replace with actual metrics
        'f1_score': 0.82,
        'log_loss': 0.35,
        'training_samples': 90000,
        'features_count': 242
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
