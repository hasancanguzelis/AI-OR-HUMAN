# API Dokümantasyonu

## Base URL
```
http://localhost:5000
```

## Endpoints

### 1. Health Check

**GET** `/api/health`

Backend servisinin durumunu kontrol eder.

**Response:**
```json
{
  "status": "healthy",
  "models_loaded": ["naive_bayes", "random_forest", "svm"]
}
```

---

### 2. Get Models

**GET** `/api/models`

Yüklenen modelleri listeler.

**Response:**
```json
{
  "models": ["naive_bayes", "random_forest", "svm"],
  "count": 3
}
```

---

### 3. Single Model Prediction

**POST** `/api/predict`

Tek bir model ile tahmin yapar.

**Request Body:**
```json
{
  "text": "Your text here...",
  "model": "naive_bayes"
}
```

**Model Seçenekleri:**
- `naive_bayes`
- `random_forest`
- `svm`

**Response:**
```json
{
  "prediction": "Human",
  "human_probability": 75.5,
  "ai_probability": 24.5,
  "model": "naive_bayes"
}
```

**Hata Durumları:**
- `400`: Text boş veya eksik
- `404`: Model bulunamadı
- `500`: Sunucu hatası

---

### 4. All Models Prediction

**POST** `/api/predict-all`

Tüm modeller ile tahmin yapar.

**Request Body:**
```json
{
  "text": "Your text here..."
}
```

**Response:**
```json
{
  "predictions": [
    {
      "model": "Naive Bayes",
      "prediction": "Human",
      "human_probability": 75.5,
      "ai_probability": 24.5
    },
    {
      "model": "Random Forest",
      "prediction": "Human",
      "human_probability": 68.2,
      "ai_probability": 31.8
    },
    {
      "model": "Svm",
      "prediction": "AI",
      "human_probability": 45.3,
      "ai_probability": 54.7
    }
  ],
  "text_length": 250
}
```

**Hata Durumları:**
- `400`: Text boş veya eksik
- `500`: Sunucu hatası veya modeller yüklenmemiş

---

## Örnek Kullanım

### cURL Örnekleri

**Health Check:**
```bash
curl http://localhost:5000/api/health
```

**Single Prediction:**
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "This is a sample abstract.", "model": "naive_bayes"}'
```

**All Models Prediction:**
```bash
curl -X POST http://localhost:5000/api/predict-all \
  -H "Content-Type: application/json" \
  -d '{"text": "This is a sample abstract."}'
```

### Python Örnekleri

```python
import requests

# Health check
response = requests.get('http://localhost:5000/api/health')
print(response.json())

# Single prediction
response = requests.post('http://localhost:5000/api/predict', 
                        json={'text': 'Your text here', 'model': 'naive_bayes'})
print(response.json())

# All models prediction
response = requests.post('http://localhost:5000/api/predict-all',
                        json={'text': 'Your text here'})
print(response.json())
```

### JavaScript Örnekleri

```javascript
// Health check
fetch('http://localhost:5000/api/health')
  .then(res => res.json())
  .then(data => console.log(data));

// Single prediction
fetch('http://localhost:5000/api/predict', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ text: 'Your text here', model: 'naive_bayes' })
})
  .then(res => res.json())
  .then(data => console.log(data));

// All models prediction
fetch('http://localhost:5000/api/predict-all', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ text: 'Your text here' })
})
  .then(res => res.json())
  .then(data => console.log(data));
```

---

## Hata Kodları

| Kod | Açıklama |
|-----|----------|
| 200 | Başarılı |
| 400 | Geçersiz istek (boş text, eksik parametreler) |
| 404 | Model bulunamadı |
| 500 | Sunucu hatası |

---

## Rate Limiting

Şu anda rate limiting yoktur. Production ortamında eklenmesi önerilir.

---

## CORS

CORS tüm origin'ler için açıktır. Production ortamında sadece güvenilir origin'ler için açılmalıdır.

