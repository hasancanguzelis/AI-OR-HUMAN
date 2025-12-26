# Yazılım Şartnamesi (Software Specification)

## 1. Proje Genel Bilgileri

**Proje Adı:** Human or AI Text Detection (Makale Özetleri Üzerinden Metin Tespiti)

**Proje Tipi:** Web Uygulaması

**Geliştirme Dili:** Python (Backend), JavaScript/React (Frontend)

**Veritabanı:** Dosya tabanlı (JSON)

## 2. Fonksiyonel Gereksinimler

### 2.1 User Story-1: Veri Seti Toplama
- **Amaç:** En az 6000 örnek toplama (3000 insan, 3000 AI)
- **Kaynak:** arXiv API (insan yazımı), Gemini API (AI yazımı)
- **Lisans:** MIT, Apache 2.0, BSD, CC-BY, CC0 uyumlu

### 2.2 User Story-2: Veri Temizleme
- HTML etiketlerini kaldırma
- Gereksiz karakterleri temizleme
- Duplicate kontrolü
- Uzunluk filtresi (100-5000 karakter)

### 2.3 User Story-3: Model Eğitimi
- 3 farklı ML algoritması:
  1. Naive Bayes
  2. Random Forest
  3. SVM (Support Vector Machine)
- TF-IDF özellik çıkarımı
- Train-test split (80-20)

### 2.4 User Story-4: Model Entegrasyonu
- Çoklu model desteği
- RESTful API
- Model yükleme ve tahmin yapma

### 2.5 User Story-5: Tek Model Tahmin
- Kullanıcı metin girer
- Seçilen model ile tahmin yapılır
- Yüzdelik olasılık skorları gösterilir (Human % / AI %)

### 2.6 User Story-6: Model Karşılaştırma
- Tüm modeller aynı metin üzerinde çalışır
- Karşılaştırmalı sonuçlar gösterilir
- Her model için ayrı tahmin ve olasılık skorları

## 3. Teknik Gereksinimler

### 3.1 Backend
- **Framework:** Flask
- **ML Kütüphaneleri:** scikit-learn
- **Veri İşleme:** pandas, numpy
- **API:** RESTful endpoints

### 3.2 Frontend
- **Framework:** React
- **UI Kütüphanesi:** Material-UI (MUI)
- **HTTP İstemcisi:** Axios

### 3.3 Model Eğitimi
- **Özellik Çıkarımı:** TF-IDF Vectorizer
- **Metrikler:** Accuracy, Precision, Recall, F1-Score
- **Model Kaydetme:** joblib

## 4. Kullanıcı Arayüzü Gereksinimleri

### 4.1 Genel Tasarım
- Modern ve kullanıcı dostu arayüz
- Responsive tasarım
- Material Design prensipleri

### 4.2 Sayfalar
1. **Text Classification:** Tek model tahmin sayfası
2. **Model Comparison:** Çoklu model karşılaştırma sayfası

### 4.3 Özellikler
- Metin girişi (textarea)
- Model seçimi (dropdown)
- Sonuç gösterimi (yüzdelik skorlar)
- Örnek metin yükleme
- Temizleme butonu

## 5. Test Gereksinimleri

### 5.1 Test Case'ler
- En az 5 test case
- STD Test Dokümanı formatında

### 5.2 White Box Testler
- En az 3 adet unit test
- Backend API testleri
- Frontend component testleri

## 6. Dokümantasyon Gereksinimleri

- README.md
- Kurulum kılavuzu
- API dokümantasyonu
- Test dokümantasyonu

## 7. Performans Gereksinimleri

- API yanıt süresi: < 2 saniye
- Model yükleme: Uygulama başlangıcında
- Eşzamanlı kullanıcı: En az 10

## 8. Güvenlik Gereksinimleri

- CORS yapılandırması
- Input validasyonu
- Hata yönetimi
- API key güvenliği (.env dosyası)

## 8. Deploy Gereksinimleri

- Backend: Python 3.8+
- Frontend: Node.js 16+
- Port: Backend 5000, Frontend 3000

## 9. Lisans

MIT License

