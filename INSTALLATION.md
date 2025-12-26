# Kurulum Kılavuzu

## Gereksinimler

- Python 3.8 veya üzeri
- Node.js 16 veya üzeri
- npm veya yarn

## Adım 1: Backend Kurulumu

1. Backend dizinine gidin:
```bash
cd backend
```

2. Virtual environment oluşturun (önerilir):
```bash
py -m venv venv
```

3. Virtual environment'ı aktifleştirin:
- Windows:
```bash
venv\Scripts\activate
```
- Linux/Mac:
```bash
source venv/bin/activate
```

4. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

5. NLTK verilerini indirin (ilk çalıştırmada otomatik indirilebilir):
```python
import nltk
nltk.download('stopwords')
```

## Adım 2: Frontend Kurulumu

1. Frontend dizinine gidin:
```bash
cd frontend
```

2. Gerekli paketleri yükleyin:
```bash
npm install
```

## Adım 3: Veri Toplama ve Model Eğitimi

### 3.1 Veri Toplama

1. arXiv verilerini toplayın:
```bash
cd data_collection
py collect_arxiv_data.py
```

2. AI özetlerini üretin (Gemini API key gerekli):
```bash
# .env dosyasına GEMINI_API_KEY ekleyin
py generate_ai_abstracts.py
```

**Not:** Gemini API key yoksa, script otomatik olarak template-based özetler üretecektir.

### 3.2 Veri Temizleme

```bash
cd data_cleaning
py clean_data.py
```

### 3.3 Model Eğitimi

```bash
cd model_training
py train_models.py
```

Eğitilmiş modeller `backend/models/` dizinine kaydedilecektir.

## Adım 4: Uygulamayı Çalıştırma

### Backend'i Başlatma

```bash
cd backend
py app.py
```

Backend `http://localhost:5000` adresinde çalışacaktır.

### Frontend'i Başlatma

Yeni bir terminal penceresinde:

```bash
cd frontend
npm start
```

Frontend `http://localhost:3000` adresinde çalışacaktır.

## Adım 5: Test Etme

### Backend Testleri

```bash
cd tests
pip install -r requirements.txt
pytest test_backend.py -v
```

## Sorun Giderme

### Modeller yüklenmiyor
- `backend/models/` dizininde model dosyalarının olduğundan emin olun
- Model eğitimini tekrar çalıştırın

### CORS hatası
- Backend'de `flask-cors` yüklü olduğundan emin olun
- Frontend proxy ayarlarını kontrol edin

### Port zaten kullanılıyor
- Backend için farklı bir port kullanın: `app.run(port=5001)`
- Frontend için: `PORT=3001 npm start`

## Hızlı Başlangıç (Test Modelleri ile)

Eğer model eğitmek istemiyorsanız, örnek modelleri kullanabilirsiniz. Ancak gerçek kullanım için kendi veri setinizle model eğitmeniz önerilir.

