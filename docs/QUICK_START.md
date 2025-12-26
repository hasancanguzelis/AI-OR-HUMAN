# Hızlı Başlangıç Kılavuzu

## ⚡ 5 Dakikada Başlayın

### 1. Backend Kurulumu (2 dakika)

```bash
# Backend dizinine git
cd backend

# Virtual environment oluştur (opsiyonel ama önerilir)
py -m venv venv

# Virtual environment'ı aktifleştir
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Paketleri yükle
pip install -r requirements.txt

# Backend'i başlat
py app.py
```

Backend `http://localhost:5000` adresinde çalışacaktır.

### 2. Frontend Kurulumu (2 dakika)

**Yeni bir terminal penceresi açın:**

```bash
# Frontend dizinine git
cd frontend

# Paketleri yükle
npm install

# Frontend'i başlat
npm start
```

Frontend otomatik olarak `http://localhost:3000` adresinde açılacaktır.

### 3. İlk Kullanım (1 dakika)

1. Tarayıcıda `http://localhost:3000` adresini açın
2. "Text Classification" sekmesinde örnek metin yükleyin
3. Bir model seçin ve "Submit" butonuna tıklayın

**Not:** İlk kullanımda modeller eğitilmemiş olabilir. Model eğitimi için aşağıdaki adımları takip edin.

## 🔧 Model Eğitimi (İlk Kullanım)

### Adım 1: Veri Toplama

```bash
# arXiv verilerini topla (3000 örnek)
cd data_collection
py collect_arxiv_data.py

# AI özetlerini üret (3000 örnek)
# Not: Gemini API key gerekli, yoksa template-based özetler üretilir
py generate_ai_abstracts.py
```

**Gemini API Key (Opsiyonel):**
1. Google AI Studio'dan API key alın: https://makersuite.google.com/app/apikey
2. `backend/.env` dosyası oluşturun:
```
GEMINI_API_KEY=your_api_key_here
```

### Adım 2: Veri Temizleme

```bash
cd data_cleaning
py clean_data.py
```

### Adım 3: Model Eğitimi

```bash
cd model_training
py train_models.py
```

Eğitilmiş modeller `backend/models/` dizinine kaydedilecektir.

## 🧪 Test Etme

### Backend Testleri

```bash
cd tests
pip install -r requirements.txt
pytest test_backend.py -v
```

## ❓ Sorun Giderme

### "ModuleNotFoundError: No module named 'flask'"
```bash
cd backend
pip install -r requirements.txt
```

### "Modeller yüklenmiyor"
- `backend/models/` dizininde model dosyalarının olduğundan emin olun
- Model eğitimini tekrar çalıştırın: `cd model_training && python train_models.py`

### "CORS hatası"
- Backend'in çalıştığından emin olun
- Frontend proxy ayarlarını kontrol edin (`package.json` içinde "proxy": "http://localhost:5000"")

### "Port zaten kullanılıyor"
- Backend için: `app.py` dosyasında portu değiştirin: `app.run(port=5001)`
- Frontend için: `PORT=3001 npm start`

## 📚 Daha Fazla Bilgi

- Detaylı kurulum: [INSTALLATION.md](INSTALLATION.md)
- API dokümantasyonu: [docs/API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md)
- Test case'ler: [docs/TEST_CASES.md](docs/TEST_CASES.md)

