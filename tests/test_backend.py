"""
Backend API White Box Testleri
pytest ile çalıştırılabilir
"""
import pytest
import sys
import os

# Backend dizinini path'e ekle
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app import app

@pytest.fixture
def client():
    """Test client oluştur"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

class TestHealthCheck:
    """Health check endpoint testleri"""
    
    def test_health_endpoint(self, client):
        """Health check endpoint çalışıyor mu?"""
        response = client.get('/api/health')
        assert response.status_code == 200
        
        data = response.get_json()
        assert data['status'] == 'healthy'
        assert 'models_loaded' in data

class TestPredictEndpoint:
    """Predict endpoint testleri"""
    
    def test_predict_with_text(self, client):
        """Metin ile tahmin yapma testi"""
        test_text = "This is a sample abstract about machine learning and artificial intelligence."
        
        response = client.post('/api/predict', 
                              json={'text': test_text, 'model': 'naive_bayes'})
        
        assert response.status_code == 200
        
        data = response.get_json()
        assert 'prediction' in data
        assert 'human_probability' in data
        assert 'ai_probability' in data
        assert data['prediction'] in ['Human', 'AI']
        assert 0 <= data['human_probability'] <= 100
        assert 0 <= data['ai_probability'] <= 100
        assert abs(data['human_probability'] + data['ai_probability'] - 100) < 1
    
    def test_predict_empty_text(self, client):
        """Boş metin ile tahmin yapma testi"""
        response = client.post('/api/predict', 
                              json={'text': '', 'model': 'naive_bayes'})
        
        assert response.status_code == 400
        data = response.get_json()
        assert 'error' in data
    
    def test_predict_invalid_model(self, client):
        """Geçersiz model ile tahmin yapma testi"""
        test_text = "This is a test."
        
        response = client.post('/api/predict', 
                              json={'text': test_text, 'model': 'invalid_model'})
        
        assert response.status_code == 404
        data = response.get_json()
        assert 'error' in data

class TestPredictAllEndpoint:
    """Predict-all endpoint testleri"""
    
    def test_predict_all_models(self, client):
        """Tüm modeller ile tahmin yapma testi"""
        test_text = "This is a comprehensive study on natural language processing techniques."
        
        response = client.post('/api/predict-all', 
                              json={'text': test_text})
        
        assert response.status_code == 200
        
        data = response.get_json()
        assert 'predictions' in data
        assert isinstance(data['predictions'], list)
        
        # Her tahmin için kontrol
        for prediction in data['predictions']:
            assert 'model' in prediction
            assert 'prediction' in prediction
            assert 'human_probability' in prediction
            assert 'ai_probability' in prediction
            assert prediction['prediction'] in ['Human', 'AI']
    
    def test_predict_all_empty_text(self, client):
        """Boş metin ile tüm modeller tahmin yapma testi"""
        response = client.post('/api/predict-all', 
                              json={'text': ''})
        
        assert response.status_code == 400
        data = response.get_json()
        assert 'error' in data

class TestModelsEndpoint:
    """Models endpoint testleri"""
    
    def test_get_models(self, client):
        """Yüklenen modelleri listeleme testi"""
        response = client.get('/api/models')
        
        assert response.status_code == 200
        
        data = response.get_json()
        assert 'models' in data
        assert 'count' in data
        assert isinstance(data['models'], list)
        assert data['count'] == len(data['models'])

if __name__ == '__main__':
    pytest.main([__file__, '-v'])

