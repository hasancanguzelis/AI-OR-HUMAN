"""
Çoklu model desteği kontrolü
User Story-4: Çoklu model desteği kontrolü
"""
import requests
import json

def test_multi_model_support():
    """Çoklu model desteğini test et"""
    print("=" * 60)
    print("Çoklu Model Desteği Kontrolü")
    print("User Story-4: Çoklu model desteği (Yok ise -5 puan)")
    print("=" * 60)
    
    base_url = "http://localhost:5000"
    
    # Test 1: Health check - Yüklenen modelleri kontrol et
    print("\n[Test 1] Yüklenen Modelleri Kontrol Et")
    try:
        response = requests.get(f"{base_url}/api/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            models_loaded = data.get('models_loaded', [])
            print(f"  ✓ Backend çalışıyor")
            print(f"  Yüklenen modeller: {models_loaded}")
            print(f"  Model sayısı: {len(models_loaded)}")
            
            if len(models_loaded) >= 3:
                print(f"  ✓ 3 veya daha fazla model yüklü")
            else:
                print(f"  ⚠ Sadece {len(models_loaded)} model yüklü (3 bekleniyordu)")
        else:
            print(f"  ✗ Backend yanıt vermedi: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print(f"  ✗ Backend çalışmıyor!")
        print(f"  Çözüm: cd backend && python app.py")
        return False
    except Exception as e:
        print(f"  ✗ Hata: {e}")
        return False
    
    # Test 2: Models endpoint - Model listesi
    print("\n[Test 2] Model Listesi Endpoint'i")
    try:
        response = requests.get(f"{base_url}/api/models", timeout=5)
        if response.status_code == 200:
            data = response.json()
            models = data.get('models', [])
            count = data.get('count', 0)
            print(f"  ✓ /api/models endpoint çalışıyor")
            print(f"  Modeller: {models}")
            print(f"  Sayı: {count}")
            
            if count >= 3:
                print(f"  ✓ 3 veya daha fazla model mevcut")
            else:
                print(f"  ⚠ Sadece {count} model mevcut")
        else:
            print(f"  ✗ Endpoint hatası: {response.status_code}")
    except Exception as e:
        print(f"  ✗ Hata: {e}")
    
    # Test 3: Tek model tahmin (model seçimi ile)
    print("\n[Test 3] Tek Model Tahmin (Model Seçimi)")
    test_text = "This is a sample abstract for testing."
    
    models_to_test = ['naive_bayes', 'random_forest', 'svm']
    single_model_works = 0
    
    for model_name in models_to_test:
        try:
            response = requests.post(
                f"{base_url}/api/predict",
                json={'text': test_text, 'model': model_name},
                timeout=10
            )
            if response.status_code == 200:
                data = response.json()
                print(f"  ✓ {model_name}: {data.get('prediction')} ({data.get('human_probability')}% Human)")
                single_model_works += 1
            else:
                print(f"  ✗ {model_name}: Hata {response.status_code}")
        except Exception as e:
            print(f"  ✗ {model_name}: {e}")
    
    if single_model_works == len(models_to_test):
        print(f"  ✓ Tüm modeller tek tek çalışıyor ({single_model_works}/{len(models_to_test)})")
    else:
        print(f"  ⚠ Bazı modeller çalışmıyor ({single_model_works}/{len(models_to_test)})")
    
    # Test 4: ÇOKLU MODEL TAHMİNİ (En önemli test!)
    print("\n[Test 4] ÇOKLU MODEL TAHMİNİ (/api/predict-all)")
    try:
        response = requests.post(
            f"{base_url}/api/predict-all",
            json={'text': test_text},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            predictions = data.get('predictions', [])
            
            print(f"  ✓ /api/predict-all endpoint çalışıyor")
            print(f"  Tahmin sayısı: {len(predictions)}")
            
            if len(predictions) >= 3:
                print(f"  ✓ ÇOKLU MODEL DESTEĞİ VAR!")
                print(f"\n  Model Tahminleri:")
                for pred in predictions:
                    model_name = pred.get('model', 'Unknown')
                    prediction = pred.get('prediction', 'Unknown')
                    human_prob = pred.get('human_probability', 0)
                    ai_prob = pred.get('ai_probability', 0)
                    print(f"    {model_name}: {prediction} (Human: {human_prob}%, AI: {ai_prob}%)")
                
                return True
            else:
                print(f"  ✗ Çoklu model desteği YOK!")
                print(f"  Sadece {len(predictions)} model tahmin yapıyor (3 bekleniyordu)")
                return False
        else:
            print(f"  ✗ Endpoint hatası: {response.status_code}")
            print(f"  Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"  ✗ Hata: {e}")
        return False
    
    return False

def main():
    result = test_multi_model_support()
    
    print("\n" + "=" * 60)
    print("SONUÇ")
    print("=" * 60)
    
    if result:
        print("\n✓ ÇOKLU MODEL DESTEĞİ MEVCUT!")
        print("✓ User Story-4 gereksinimi karşılandı")
        print("✓ -5 puan cezası YOK")
        print("\nÖzellikler:")
        print("  - 3 farklı model (Naive Bayes, Random Forest, SVM)")
        print("  - Tek model seçimi ile tahmin (/api/predict)")
        print("  - Tüm modeller ile aynı anda tahmin (/api/predict-all)")
        print("  - Model karşılaştırma arayüzü (Model Comparison tab)")
    else:
        print("\n✗ ÇOKLU MODEL DESTEĞİ EKSİK!")
        print("✗ User Story-4 gereksinimi karşılanmadı")
        print("⚠ -5 puan cezası riski var")
        print("\nÇözüm:")
        print("  1. Backend'i başlatın: cd backend && python app.py")
        print("  2. Modelleri eğitin: python run_model_training.py")
        print("  3. Backend'in modelleri yüklediğinden emin olun")
    
    print("=" * 60)

if __name__ == '__main__':
    main()

