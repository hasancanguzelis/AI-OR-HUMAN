from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np
import re
from sklearn.feature_extraction.text import TfidfVectorizer
import os

app = Flask(__name__)
CORS(app)

# Model ve vectorizer yolları
# Backend'in çalışma dizininden models dizinini bul
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(BASE_DIR, 'models')
VECTORIZER_PATH = os.path.join(MODELS_DIR, 'tfidf_vectorizer.joblib')

# Modelleri yükle
models = {}
model_names = ['naive_bayes', 'random_forest', 'svm']

print(f"Models dizini: {MODELS_DIR}")
print(f"Models dizini mevcut mu: {os.path.exists(MODELS_DIR)}")

for model_name in model_names:
    model_path = os.path.join(MODELS_DIR, f'{model_name}_model.joblib')
    if os.path.exists(model_path):
        try:
            models[model_name] = joblib.load(model_path)
            print(f"Model yuklendi: {model_name}")
        except Exception as e:
            print(f"Model yukleme hatasi ({model_name}): {e}")
    else:
        print(f"Model dosyasi bulunamadi: {model_path}")

# Vectorizer'ı yükle
vectorizer = None
if os.path.exists(VECTORIZER_PATH):
    vectorizer = joblib.load(VECTORIZER_PATH)
    print("Vectorizer yüklendi")

def preprocess_text(text):
    """Metni temizle ve hazırla"""
    if not text:
        return ""
    # Basit temizleme
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    return text

@app.route('/api/health', methods=['GET'])
def health_check():
    """Sağlık kontrolü"""
    return jsonify({
        'status': 'healthy',
        'models_loaded': list(models.keys())
    })

@app.route('/api/predict', methods=['POST'])
def predict():
    """Tek bir model ile tahmin yap"""
    try:
        data = request.json
        text = data.get('text', '')
        model_name = data.get('model', 'naive_bayes')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        if model_name not in models:
            return jsonify({'error': f'Model {model_name} not found'}), 404
        
        # Metni temizle
        cleaned_text = preprocess_text(text)
        
        # Vectorize
        if vectorizer is None:
            return jsonify({'error': 'Vectorizer not loaded'}), 500
        
        text_vector = vectorizer.transform([cleaned_text])
        
        # Naive Bayes için: TF-IDF değerlerini pozitif yap
        # MultinomialNB sadece pozitif değerler bekler
        if model_name == 'naive_bayes':
            # Negatif değerleri 0 yap
            if hasattr(text_vector, 'data'):
                text_vector.data = np.maximum(text_vector.data, 0)
        
        # Tahmin yap
        model = models[model_name]
        prediction = model.predict(text_vector)[0]
        
        # Olasılık skorları
        if hasattr(model, 'predict_proba'):
            probabilities = model.predict_proba(text_vector)[0]
            human_prob = float(probabilities[0]) * 100
            ai_prob = float(probabilities[1]) * 100
        else:
            # Eğer predict_proba yoksa, decision_function kullan
            if hasattr(model, 'decision_function'):
                score = model.decision_function(text_vector)[0]
                # Sigmoid benzeri dönüşüm
                ai_prob = float(1 / (1 + np.exp(-score))) * 100
                human_prob = 100 - ai_prob
            else:
                human_prob = 50.0
                ai_prob = 50.0
        
        result = {
            'prediction': 'Human' if prediction == 0 else 'AI',
            'human_probability': round(human_prob, 2),
            'ai_probability': round(ai_prob, 2),
            'model': model_name
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/predict-all', methods=['POST'])
def predict_all():
    """Tüm modeller ile tahmin yap"""
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        if not models:
            return jsonify({'error': 'No models loaded'}), 500
        
        # Metni temizle
        cleaned_text = preprocess_text(text)
        
        # Vectorize
        if vectorizer is None:
            return jsonify({'error': 'Vectorizer not loaded'}), 500
        
        text_vector = vectorizer.transform([cleaned_text])
        
        # Tüm modeller ile tahmin yap
        predictions = []
        
        for model_name, model in models.items():
            # Naive Bayes için: TF-IDF değerlerini pozitif yap
            if model_name == 'naive_bayes':
                text_vector_nb = text_vector.copy()
                if hasattr(text_vector_nb, 'data'):
                    text_vector_nb.data = np.maximum(text_vector_nb.data, 0)
                prediction = model.predict(text_vector_nb)[0]
                text_vector_for_proba = text_vector_nb
            else:
                prediction = model.predict(text_vector)[0]
                text_vector_for_proba = text_vector
            
            # Olasılık skorları
            if hasattr(model, 'predict_proba'):
                probabilities = model.predict_proba(text_vector_for_proba)[0]
                human_prob = float(probabilities[0]) * 100
                ai_prob = float(probabilities[1]) * 100
            else:
                if hasattr(model, 'decision_function'):
                    score = model.decision_function(text_vector)[0]
                    ai_prob = float(1 / (1 + np.exp(-score))) * 100
                    human_prob = 100 - ai_prob
                else:
                    human_prob = 50.0
                    ai_prob = 50.0
            
            predictions.append({
                'model': model_name.replace('_', ' ').title(),
                'prediction': 'Human' if prediction == 0 else 'AI',
                'human_probability': round(human_prob, 2),
                'ai_probability': round(ai_prob, 2)
            })
        
        return jsonify({
            'predictions': predictions,
            'text_length': len(text)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/models', methods=['GET'])
def get_models():
    """Yüklenen modelleri listele"""
    return jsonify({
        'models': list(models.keys()),
        'count': len(models)
    })

if __name__ == '__main__':
    # Models dizinini oluştur
    os.makedirs(MODELS_DIR, exist_ok=True)
    app.run(debug=True, port=5000)

