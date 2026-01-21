# 📖 API Documentation

## Base URL
```
Production: https://your-app.vercel.app
Local: http://localhost:5000
```

## Authentication
Currently, the API is open. For production, consider adding API keys.

---

## Endpoints

### 1. Health Check

**GET** `/health`

Check if the API is running and model is loaded.

**Response:**
```json
{
    "status": "healthy",
    "model_loaded": true,
    "timestamp": "2024-01-21T10:30:00"
}
```

**Status Codes:**
- `200 OK` - Service is healthy
- `503 Service Unavailable` - Service is down

---

### 2. Single Prediction

**POST** `/predict`

Predict if two questions are duplicates.

**Request Body:**
```json
{
    "question1": "What is machine learning?",
    "question2": "Can you explain machine learning?"
}
```

**Response:**
```json
{
    "is_duplicate": 1,
    "confidence": 0.89,
    "probability_duplicate": 0.89,
    "probability_not_duplicate": 0.11,
    "processed_question1": "what is machine learning",
    "processed_question2": "can you explain machine learning",
    "features": {
        "q1_len": 24,
        "q2_len": 32,
        "q1_num_words": 4,
        "q2_num_words": 5,
        "word_common": 3,
        "word_total": 9,
        "word_share": 0.33,
        "fuzz_ratio": 75,
        "fuzz_partial_ratio": 80,
        "token_sort_ratio": 82,
        "token_set_ratio": 85
    }
}
```

**Status Codes:**
- `200 OK` - Prediction successful
- `400 Bad Request` - Invalid input
- `500 Internal Server Error` - Server error

**Error Response:**
```json
{
    "error": "Missing required fields: question1, question2"
}
```

**cURL Example:**
```bash
curl -X POST https://your-app.vercel.app/predict \
  -H "Content-Type: application/json" \
  -d '{
    "question1": "What is Python?",
    "question2": "Can you explain Python programming?"
  }'
```

**Python Example:**
```python
import requests

url = "https://your-app.vercel.app/predict"
data = {
    "question1": "What is Python?",
    "question2": "Can you explain Python programming?"
}

response = requests.post(url, json=data)
result = response.json()
print(f"Duplicate: {result['is_duplicate']}")
print(f"Confidence: {result['confidence']:.2%}")
```

**JavaScript Example:**
```javascript
const url = 'https://your-app.vercel.app/predict';
const data = {
    question1: 'What is Python?',
    question2: 'Can you explain Python programming?'
};

fetch(url, {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json'
    },
    body: JSON.stringify(data)
})
.then(response => response.json())
.then(result => {
    console.log('Duplicate:', result.is_duplicate);
    console.log('Confidence:', result.confidence);
});
```

---

### 3. Batch Prediction

**POST** `/batch_predict`

Process multiple question pairs in a single request.

**Request Body:**
```json
{
    "pairs": [
        {
            "question1": "What is AI?",
            "question2": "Explain artificial intelligence"
        },
        {
            "question1": "How to learn Python?",
            "question2": "Best way to study Java?"
        }
    ]
}
```

**Response:**
```json
{
    "results": [
        {
            "index": 0,
            "is_duplicate": 1,
            "confidence": 0.92,
            "probability_duplicate": 0.92
        },
        {
            "index": 1,
            "is_duplicate": 0,
            "confidence": 0.78,
            "probability_duplicate": 0.22
        }
    ],
    "total": 2
}
```

**Limits:**
- Maximum 100 pairs per request
- Request timeout: 30 seconds

**cURL Example:**
```bash
curl -X POST https://your-app.vercel.app/batch_predict \
  -H "Content-Type: application/json" \
  -d '{
    "pairs": [
      {"question1": "Q1", "question2": "Q2"},
      {"question1": "Q3", "question2": "Q4"}
    ]
  }'
```

---

### 4. Model Metrics

**GET** `/metrics`

Get model performance metrics.

**Response:**
```json
{
    "model_type": "XGBoost",
    "accuracy": 0.85,
    "f1_score": 0.82,
    "log_loss": 0.35,
    "training_samples": 90000,
    "features_count": 242
}
```

---

## Response Fields

### Prediction Response

| Field | Type | Description |
|-------|------|-------------|
| `is_duplicate` | integer | 1 if duplicate, 0 if not |
| `confidence` | float | Confidence score (0-1) |
| `probability_duplicate` | float | Probability of being duplicate |
| `probability_not_duplicate` | float | Probability of not being duplicate |
| `processed_question1` | string | Preprocessed question 1 |
| `processed_question2` | string | Preprocessed question 2 |
| `features` | object | Extracted features |

### Features Object

| Field | Type | Description |
|-------|------|-------------|
| `q1_len` | integer | Length of question 1 |
| `q2_len` | integer | Length of question 2 |
| `q1_num_words` | integer | Word count in question 1 |
| `q2_num_words` | integer | Word count in question 2 |
| `word_common` | integer | Number of common words |
| `word_total` | integer | Total unique words |
| `word_share` | float | Ratio of common words |
| `fuzz_ratio` | integer | Fuzzy string matching score |
| `fuzz_partial_ratio` | integer | Partial fuzzy matching score |
| `token_sort_ratio` | integer | Token sort matching score |
| `token_set_ratio` | integer | Token set matching score |

---

## Error Codes

| Status Code | Description |
|-------------|-------------|
| 200 | Success |
| 400 | Bad Request - Invalid input |
| 404 | Not Found - Endpoint doesn't exist |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

---

## Rate Limiting

- **Free Tier**: 100 requests/hour
- **Production**: 1000 requests/hour
- **Enterprise**: Unlimited

---

## Best Practices

1. **Batch Processing**: Use `/batch_predict` for multiple pairs
2. **Error Handling**: Always check response status codes
3. **Timeouts**: Set appropriate timeout values (30s recommended)
4. **Retry Logic**: Implement exponential backoff for retries
5. **Caching**: Cache results for identical question pairs

---

## SDK Examples

### Python SDK

```python
class QuoraDuplicateDetector:
    def __init__(self, base_url):
        self.base_url = base_url
    
    def predict(self, q1, q2):
        response = requests.post(
            f"{self.base_url}/predict",
            json={"question1": q1, "question2": q2}
        )
        return response.json()
    
    def batch_predict(self, pairs):
        response = requests.post(
            f"{self.base_url}/batch_predict",
            json={"pairs": pairs}
        )
        return response.json()

# Usage
detector = QuoraDuplicateDetector("https://your-app.vercel.app")
result = detector.predict("What is AI?", "Explain AI")
print(result)
```

### Node.js SDK

```javascript
class QuoraDuplicateDetector {
    constructor(baseUrl) {
        this.baseUrl = baseUrl;
    }
    
    async predict(q1, q2) {
        const response = await fetch(`${this.baseUrl}/predict`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({question1: q1, question2: q2})
        });
        return await response.json();
    }
}

// Usage
const detector = new QuoraDuplicateDetector('https://your-app.vercel.app');
detector.predict('What is AI?', 'Explain AI')
    .then(result => console.log(result));
```

---

## Webhooks (Coming Soon)

Subscribe to prediction events:

```json
{
    "webhook_url": "https://your-app.com/webhook",
    "events": ["prediction.completed", "batch.completed"]
}
```

---

## Support

- **Email**: support@yourapp.com
- **Documentation**: https://docs.yourapp.com
- **GitHub Issues**: https://github.com/yourusername/quora-detector/issues

---

**Last Updated**: January 2024
