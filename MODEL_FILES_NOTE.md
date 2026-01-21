# 📦 Model Files Note

## Large Files Not Included in GitHub

Due to GitHub's 100MB file size limit, the following files are **NOT** included in this repository:

### Model Files
- `model.pkl` (297 MB) - Trained XGBoost model
- `cv.pkl` (84 KB) - CountVectorizer/TF-IDF vectorizer

### Data Files
- `train.csv` (63 MB) - Original training data
- `final_features.csv` (352 MB) - Processed features
- `final_features_with_mean_tfidf_w2c.csv` (35 MB) - Features with embeddings
- `preprocessed_data.csv` (28 MB) - Preprocessed data
- `preprocessed_data(Basic).csv` (15 MB) - Basic preprocessed data

## How to Get These Files

### Option 1: Train the Model Yourself
```bash
# Run the training notebooks in order:
1. Quora_Questions(Basic).ipynb
2. Quore_Que_preprocessing(advanced_FE).ipynb
3. Mean_tfidf_W2V.ipynb
4. Model_Training.ipynb
```

### Option 2: Download from External Storage

**Model files are available at:**
- Google Drive: [Add your link]
- Dropbox: [Add your link]
- AWS S3: [Add your link]

### Option 3: Use Git LFS (For Contributors)

If you want to include large files:

```bash
# Install Git LFS
git lfs install

# Track large files
git lfs track "*.pkl"
git lfs track "*.csv"

# Add and commit
git add .gitattributes
git commit -m "Add Git LFS tracking"
git push
```

## For Deployment

### Vercel Deployment

For Vercel deployment, you have two options:

**Option 1: Include Small Model**
- Train a smaller model (< 50MB)
- Use model compression techniques
- Deploy with the compressed model

**Option 2: External Model Storage**
```python
# In app.py, load model from external URL
import requests
import pickle

def load_model_from_url():
    url = "https://your-storage.com/model.pkl"
    response = requests.get(url)
    model = pickle.loads(response.content)
    return model

model = load_model_from_url()
```

## Dataset Source

Original dataset: [Quora Question Pairs on Kaggle](https://www.kaggle.com/c/quora-question-pairs)

## Questions?

If you need access to the trained model files, please:
- Open an issue on GitHub
- Contact: your.email@example.com
- LinkedIn: [Your Profile]

---

**Note**: The application code, documentation, and deployment configuration are all included in this repository. Only the large binary files are excluded.
