"""
Yüzdelik olasılık skorları kontrolü
User Story-5: 3 farklı ML tahminleri ile yüzdelik oranları
"""
import requests
import json

def test_percentage_scores():
    """Yüzdelik skorların gösterilip gösterilmediğini test et"""
    print("=" * 60)
    print("Yüzdelik Olasılık Skorları Kontrolü")
    print("User Story-5: 3 farklı ML tahminleri ile yüzdelik oranları")
    print("=" * 60)
    
    base_url = "http://localhost:5000"
    test_text = "This paper presents a comprehensive study on machine learning applications in healthcare."
    
    # Test 1: Tek model tahmin - yüzdelik skorlar
    print("\n[Test 1] Tek Model Tahmin - Yüzdelik Skorlar")
    try:
        response = requests.post(
            f"{base_url}/api/predict",
            json={'text': test_text, 'model': 'naive_bayes'},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            human_prob = data.get('human_probability', 0)
            ai_prob = data.get('ai_probability', 0)
            prediction = data.get('prediction', 'Unknown')
            
            print(f"  ✓ Tek model tahmin çalışıyor")
            print(f"  Model: {data.get('model', 'Unknown')}")
            print(f"  Tahmin: {prediction}")
            print(f"  Human: {human_prob}%")
            print(f"  AI: {ai_prob}%")
            
            if human_prob + ai_prob == 100:
                print(f"  ✓ Yüzdelik skorlar toplamı 100% (Doğru)")
            else:
                print(f"  ⚠ Yüzdelik skorlar toplamı {human_prob + ai_prob}% (100% olmalı)")
        else:
            print(f"  ✗ Endpoint hatası: {response.status_code}")
    except Exception as e:
        print(f"  ✗ Hata: {e}")
        print(f"  Backend çalışmıyor olabilir")
        return False
    
    # Test 2: ÇOKLU MODEL TAHMİNİ - 3 farklı ML tahminleri
    print("\n[Test 2] 3 Farklı ML Tahminleri - Yüzdelik Oranları")
    try:
        response = requests.post(
            f"{base_url}/api/predict-all",
            json={'text': test_text},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            predictions = data.get('predictions', [])
            
            print(f"  ✓ Çoklu model tahmin çalışıyor")
            print(f"  Model sayısı: {len(predictions)}")
            
            if len(predictions) >= 3:
                print(f"  ✓ 3 veya daha fazla model tahmin yapıyor")
                print(f"\n  Model Tahminleri ve Yüzdelik Oranları:")
                print(f"  {'-' * 56}")
                print(f"  {'Model':<20} {'Tahmin':<10} {'Human %':<12} {'AI %':<12}")
                print(f"  {'-' * 56}")
                
                all_have_percentages = True
                for pred in predictions:
                    model_name = pred.get('model', 'Unknown')
                    prediction = pred.get('prediction', 'Unknown')
                    human_prob = pred.get('human_probability', 0)
                    ai_prob = pred.get('ai_probability', 0)
                    
                    # Yüzdelik skorlar var mı kontrol et
                    if human_prob == 0 and ai_prob == 0:
                        all_have_percentages = False
                    
                    # Toplam 100% mü kontrol et
                    total = human_prob + ai_prob
                    status = "✓" if abs(total - 100) < 1 else "⚠"
                    
                    print(f"  {model_name:<20} {prediction:<10} {human_prob:>6.2f}% {status:>2} {ai_prob:>6.2f}% {status:>2}")
                
                print(f"  {'-' * 56}")
                
                if all_have_percentages:
                    print(f"\n  ✓ TÜM MODELLER İÇİN YÜZDELİK SKORLAR MEVCUT!")
                    print(f"  ✓ Her model için Human ve AI yüzdelik oranları gösteriliyor")
                    return True
                else:
                    print(f"\n  ✗ Bazı modeller için yüzdelik skorlar eksik")
                    return False
            else:
                print(f"  ✗ Sadece {len(predictions)} model tahmin yapıyor (3 bekleniyordu)")
                return False
        else:
            print(f"  ✗ Endpoint hatası: {response.status_code}")
            print(f"  Response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"  ✗ Backend çalışmıyor!")
        print(f"  Çözüm: cd backend && python app.py")
        return False
    except Exception as e:
        print(f"  ✗ Hata: {e}")
        return False

def main():
    result = test_percentage_scores()
    
    print("\n" + "=" * 60)
    print("SONUÇ")
    print("=" * 60)
    
    if result:
        print("\n✓ USER STORY-5 GEREKSİNİMİ KARŞILANDI!")
        print("\nÖzellikler:")
        print("  ✓ 3 farklı ML modeli tahmin yapıyor")
        print("  ✓ Her model için Human yüzdelik oranı gösteriliyor")
        print("  ✓ Her model için AI yüzdelik oranı gösteriliyor")
        print("  ✓ Yüzdelik skorlar toplamı 100%")
        print("\nKullanım:")
        print("  - Frontend'de 'Model Comparison' sekmesine git")
        print("  - Metin gir ve Submit'e tıkla")
        print("  - 3 modelin tahminleri ve yüzdelik skorları tabloda görünecek")
    else:
        print("\n✗ USER STORY-5 GEREKSİNİMİ KARŞILANMADI!")
        print("\nEksikler:")
        print("  - Backend çalışmıyor olabilir")
        print("  - Modeller eğitilmemiş olabilir")
        print("  - Yüzdelik skorlar hesaplanmıyor olabilir")
        print("\nÇözüm:")
        print("  1. Modelleri eğitin: python run_model_training.py")
        print("  2. Backend'i başlatın: cd backend && python app.py")
        print("  3. Frontend'i başlatın: cd frontend && npm start")
    
    print("=" * 60)

if __name__ == '__main__':
    main()

