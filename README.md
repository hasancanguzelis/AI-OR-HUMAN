# Human or AI Text Detection Project
## Makale Özetleri Üzerinden Metin Tespiti

Bu proje, makale özetlerinin AI veya insan tarafından yazılıp yazılmadığını tespit etmek için geliştirilmiştir. 3 farklı Machine Learning modeli kullanarak yüzdelik olasılık skorları ile tahmin yapar.

## 🎯 Özellikler

- ✅ **3 Farklı ML Modeli:** Naive Bayes, Random Forest, SVM
- ✅ **Çoklu Model Desteği:** Tüm modeller aynı anda çalıştırılabilir
- ✅ **Yüzdelik Olasılık Skorları:** Her model için Human/AI yüzdelik skorları
- ✅ **Model Karşılaştırma:** Tüm modellerin sonuçlarını karşılaştırma
- ✅ **Modern UI/UX:** Material-UI ile tasarlanmış kullanıcı dostu arayüz
- ✅ **RESTful API:** Flask ile geliştirilmiş backend API
- ✅ **Veri Toplama:** arXiv API ile otomatik veri toplama
- ✅ **AI Özet Üretimi:** Gemini API ile AI yazımı özet üretimi

## 📁 Proje Yapısı

```
sınama-proje/
├── backend/              # Flask API backend
│   ├── app.py           # Ana Flask uygulaması
│   ├── models/          # Eğitilmiş modeller (joblib)
│   └── requirements.txt # Python bağımlılıkları
├── frontend/            # React frontend
│   ├── src/
│   │   ├── App.js       # Ana uygulama component'i
│   │   └── components/  # React component'leri
│   └── package.json     # Node.js bağımlılıkları
├── data_collection/     # Veri toplama scriptleri
│   ├── collect_arxiv_data.py      # arXiv veri toplama
│   └── generate_ai_abstracts.py  # AI özet üretimi
├── data_cleaning/       # Veri temizleme scriptleri
│   └── clean_data.py    # Veri temizleme ve birleştirme
├── model_training/      # Model eğitimi scriptleri
│   └── train_models.py  # 3 ML modeli eğitimi
├── tests/               # Test dosyaları
│   └── test_backend.py  # Backend unit testleri
└── docs/                # Dokümantasyon
    ├── SOFTWARE_SPECIFICATION.md  # Yazılım şartnamesi
    ├── TEST_CASES.md              # Test case'ler
    ├── TASK_BOARD.md              # Task board
    └── API_DOCUMENTATION.md       # API dokümantasyonu
```

## 🚀 Hızlı Başlangıç

Detaylı kurulum için [INSTALLATION.md](INSTALLATION.md) dosyasına bakın.

### 1. Backend Kurulumu

```bash
cd backend
pip install -r requirements.txt
python app.py
```

Backend `http://localhost:5000` adresinde çalışacaktır.

### 2. Frontend Kurulumu

Yeni bir terminal penceresinde:

```bash
cd frontend
npm install
npm start
```

Frontend `http://localhost:3000` adresinde çalışacaktır.

### 3. Model Eğitimi (İlk Kullanım)

```bash
# Veri toplama
cd data_collection
python collect_arxiv_data.py
python generate_ai_abstracts.py

# Veri temizleme
cd ../data_cleaning
python clean_data.py

# Model eğitimi
cd ../model_training
python train_models.py
```

## 📊 User Stories

- ✅ **User Story-1:** Veri Seti Toplama (6000+ örnek)
- ✅ **User Story-2:** Veri Temizleme
- ✅ **User Story-3:** 3 Farklı ML Modeli Eğitimi
- ✅ **User Story-4:** Model Entegrasyonu (Çoklu model desteği)
- ✅ **User Story-5:** Yüzdelik Olasılık Skorları ile Tahmin
- ✅ **User Story-6:** Model Karşılaştırma Arayüzü

## 🧪 Test

### Backend Testleri

```bash
cd tests
pip install -r requirements.txt
pytest test_backend.py -v
```

Test case'ler için [docs/TEST_CASES.md](docs/TEST_CASES.md) dosyasına bakın.

## 📚 Dokümantasyon

- [Kurulum Kılavuzu](INSTALLATION.md)
- [Yazılım Şartnamesi](docs/SOFTWARE_SPECIFICATION.md)
- [Test Case'ler](docs/TEST_CASES.md)
- [API Dokümantasyonu](docs/API_DOCUMENTATION.md)
- [Task Board](docs/TASK_BOARD.md)

## 🛠️ Teknolojiler

### Backend
- Python 3.8+
- Flask
- scikit-learn
- pandas, numpy
- joblib

### Frontend
- React 18
- Material-UI (MUI)
- Axios

### ML Models
- Naive Bayes (MultinomialNB)
- Random Forest
- SVM (Support Vector Machine)
- TF-IDF Vectorizer

## 📝 Lisans

MIT License

## 👥 Ekip

Bu proje Proje-2 kapsamında geliştirilmiştir.

## 📞 İletişim

Sorularınız için issue açabilirsiniz.

