# Test Case Dokümantasyonu

## Test Case 1: Tek Model Tahmin Testi

**Test ID:** TC-001

**Test Adı:** Naive Bayes Modeli ile Metin Tahmini

**Önkoşullar:**
- Backend servisi çalışıyor
- Model eğitilmiş ve yüklenmiş
- Frontend uygulaması çalışıyor

**Test Adımları:**
1. Frontend uygulamasını aç
2. "Text Classification" sekmesine git
3. Metin alanına örnek bir makale özeti yapıştır
4. Model dropdown'dan "Naive Bayes" seç
5. "Submit" butonuna tıkla

**Beklenen Sonuç:**
- Tahmin sonucu gösterilmeli (Human veya AI)
- Human ve AI için yüzdelik skorlar gösterilmeli
- Toplam yüzde 100 olmalı
- Model adı gösterilmeli

**Gerçek Sonuç:** [Test sırasında doldurulacak]

**Durum:** [Pass/Fail]

---

## Test Case 2: Çoklu Model Karşılaştırma Testi

**Test ID:** TC-002

**Test Adı:** Tüm Modeller ile Aynı Metin Tahmini

**Önkoşullar:**
- Backend servisi çalışıyor
- Tüm modeller eğitilmiş ve yüklenmiş
- Frontend uygulaması çalışıyor

**Test Adımları:**
1. Frontend uygulamasını aç
2. "Model Comparison" sekmesine git
3. Metin alanına örnek bir makale özeti yapıştır
4. "Submit" butonuna tıkla

**Beklenen Sonuç:**
- Naive Bayes, Random Forest, SVM modellerinin tahminleri gösterilmeli
- Her model için Human ve AI yüzdelik skorları gösterilmeli
- Sonuçlar tablo formatında gösterilmeli

**Gerçek Sonuç:** [Test sırasında doldurulacak]

**Durum:** [Pass/Fail]

---

## Test Case 3: Boş Metin Validasyonu

**Test ID:** TC-003

**Test Adı:** Boş Metin ile Tahmin Yapma Denemesi

**Önkoşullar:**
- Frontend uygulaması çalışıyor

**Test Adımları:**
1. Frontend uygulamasını aç
2. "Text Classification" sekmesine git
3. Metin alanını boş bırak
4. "Submit" butonuna tıkla

**Beklenen Sonuç:**
- Hata mesajı gösterilmeli: "Lütfen metin giriniz"
- Tahmin yapılmamalı

**Gerçek Sonuç:** [Test sırasında doldurulacak]

**Durum:** [Pass/Fail]

---

## Test Case 4: API Health Check Testi

**Test ID:** TC-004

**Test Adı:** Backend API Sağlık Kontrolü

**Önkoşullar:**
- Backend servisi çalışıyor

**Test Adımları:**
1. API endpoint'ine GET isteği gönder: `http://localhost:5000/api/health`

**Beklenen Sonuç:**
- HTTP 200 status code
- Response body'de status: "healthy"
- Yüklenen modeller listelenmeli

**Gerçek Sonuç:** [Test sırasında doldurulacak]

**Durum:** [Pass/Fail]

---

## Test Case 5: Model Listesi Testi

**Test ID:** TC-005

**Test Adı:** Yüklenen Modelleri Listeleme

**Önkoşullar:**
- Backend servisi çalışıyor
- Modeller eğitilmiş ve yüklenmiş

**Test Adımları:**
1. API endpoint'ine GET isteği gönder: `http://localhost:5000/api/models`

**Beklenen Sonuç:**
- HTTP 200 status code
- Response body'de models array'i
- En az 3 model listelenmeli (naive_bayes, random_forest, svm)

**Gerçek Sonuç:** [Test sırasında doldurulacak]

**Durum:** [Pass/Fail]

---

## Test Case 6: Clear Butonu Testi

**Test ID:** TC-006

**Test Adı:** Metin Temizleme Butonu

**Önkoşullar:**
- Frontend uygulaması çalışıyor

**Test Adımları:**
1. Frontend uygulamasını aç
2. Metin alanına bir metin yaz
3. "Clear" butonuna tıkla

**Beklenen Sonuç:**
- Metin alanı temizlenmeli
- Önceki sonuçlar temizlenmeli

**Gerçek Sonuç:** [Test sırasında doldurulacak]

**Durum:** [Pass/Fail]

---

## Test Case 7: Örnek Metin Yükleme Testi

**Test ID:** TC-007

**Test Adı:** Örnek Metin Yükleme Butonu

**Önkoşullar:**
- Frontend uygulaması çalışıyor

**Test Adımları:**
1. Frontend uygulamasını aç
2. "Load Sample Text" butonuna tıkla

**Beklenen Sonuç:**
- Metin alanına örnek bir makale özeti yüklenmeli

**Gerçek Sonuç:** [Test sırasında doldurulacak]

**Durum:** [Pass/Fail]

---

## Test Case 8: Uzun Metin İşleme Testi

**Test ID:** TC-008

**Test Adı:** Uzun Metin ile Tahmin Yapma

**Önkoşullar:**
- Backend servisi çalışıyor
- Model eğitilmiş ve yüklenmiş

**Test Adımları:**
1. Frontend uygulamasını aç
2. Metin alanına 2000+ karakterlik bir metin yapıştır
3. "Submit" butonuna tıkla

**Beklenen Sonuç:**
- Metin başarıyla işlenmeli
- Tahmin sonucu gösterilmeli
- Hata oluşmamalı

**Gerçek Sonuç:** [Test sırasında doldurulacak]

**Durum:** [Pass/Fail]

---

## Test Case 9: Model Değiştirme Testi

**Test ID:** TC-009

**Test Adı:** Farklı Modeller Arasında Geçiş

**Önkoşullar:**
- Frontend uygulaması çalışıyor
- Tüm modeller yüklenmiş

**Test Adımları:**
1. Frontend uygulamasını aç
2. Metin alanına bir metin yaz
3. Model dropdown'dan "Naive Bayes" seç ve Submit yap
4. Sonucu kaydet
5. Model dropdown'dan "Random Forest" seç ve Submit yap
6. Sonucu kaydet
7. Model dropdown'dan "SVM" seç ve Submit yap
8. Sonucu kaydet

**Beklenen Sonuç:**
- Her model farklı sonuçlar verebilir
- Her model için tahmin başarıyla yapılmalı
- Yüzdelik skorlar gösterilmeli

**Gerçek Sonuç:** [Test sırasında doldurulacak]

**Durum:** [Pass/Fail]

---

## Test Case 10: Hata Yönetimi Testi

**Test ID:** TC-010

**Test Adı:** Backend Hata Durumları

**Önkoşullar:**
- Backend servisi çalışmıyor veya model yüklenmemiş

**Test Adımları:**
1. Backend servisini durdur
2. Frontend'den tahmin yapmayı dene

**Beklenen Sonuç:**
- Uygun hata mesajı gösterilmeli
- Uygulama çökmemeli

**Gerçek Sonuç:** [Test sırasında doldurulacak]

**Durum:** [Pass/Fail]

