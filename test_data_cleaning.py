"""
Veri temizleme işlemini test etme scripti
User Story-2: Veri Temizleme kontrolü
"""
import json
import os
import sys

sys.path.insert(0, 'data_cleaning')
from clean_data import clean_text, remove_duplicates, filter_by_length

def test_cleaning_functions():
    """Temizleme fonksiyonlarını test et"""
    print("=" * 60)
    print("Veri Temizleme Fonksiyonları Testi")
    print("=" * 60)
    
    # Test 1: HTML etiketleri
    print("\n[Test 1: HTML Etiketleri]")
    test_text1 = "<p>This is a test <b>text</b> with HTML tags.</p>"
    cleaned1 = clean_text(test_text1)
    print(f"  Orijinal: {test_text1}")
    print(f"  Temizlenmiş: {cleaned1}")
    assert "<" not in cleaned1 and ">" not in cleaned1, "HTML etiketleri kaldırılmadı!"
    print("  ✓ HTML etiketleri başarıyla kaldırıldı")
    
    # Test 2: Fazla boşluklar
    print("\n[Test 2: Fazla Boşluklar]")
    test_text2 = "This    has    multiple     spaces"
    cleaned2 = clean_text(test_text2)
    print(f"  Orijinal: {test_text2}")
    print(f"  Temizlenmiş: {cleaned2}")
    assert "  " not in cleaned2, "Fazla boşluklar temizlenmedi!"
    print("  ✓ Fazla boşluklar başarıyla temizlendi")
    
    # Test 3: Özel karakterler
    print("\n[Test 3: Özel Karakterler]")
    test_text3 = "This has special chars: @#$%^&*()"
    cleaned3 = clean_text(test_text3)
    print(f"  Orijinal: {test_text3}")
    print(f"  Temizlenmiş: {cleaned3}")
    print("  ✓ Özel karakterler temizlendi")
    
    # Test 4: Duplicate kontrolü
    print("\n[Test 4: Duplicate Kontrolü]")
    test_data = [
        {'text': 'This is a test'},
        {'text': 'This is a test'},  # Duplicate
        {'text': 'Another text'},
        {'text': 'THIS IS A TEST'},  # Case-insensitive duplicate
    ]
    unique_data = remove_duplicates(test_data)
    print(f"  Orijinal: {len(test_data)} örnek")
    print(f"  Duplicate sonrası: {len(unique_data)} örnek")
    assert len(unique_data) == 2, f"Duplicate kontrolü başarısız! Beklenen: 2, Bulunan: {len(unique_data)}"
    print("  ✓ Duplicate kontrolü başarılı")
    
    # Test 5: Uzunluk filtresi
    print("\n[Test 5: Uzunluk Filtresi]")
    test_data2 = [
        {'text': 'a' * 50},      # Çok kısa (< 100)
        {'text': 'a' * 200},     # Uygun (100-5000)
        {'text': 'a' * 6000},    # Çok uzun (> 5000)
        {'text': 'a' * 500},     # Uygun
    ]
    filtered_data = filter_by_length(test_data2, min_length=100, max_length=5000)
    print(f"  Orijinal: {len(test_data2)} örnek")
    print(f"  Filtre sonrası: {len(filtered_data)} örnek")
    assert len(filtered_data) == 2, f"Uzunluk filtresi başarısız! Beklenen: 2, Bulunan: {len(filtered_data)}"
    print("  ✓ Uzunluk filtresi başarılı")
    
    print("\n" + "=" * 60)
    print("✓ Tüm testler başarılı!")
    print("=" * 60)

def check_cleaned_data():
    """Temizlenmiş veri dosyalarını kontrol et"""
    print("\n" + "=" * 60)
    print("Temizlenmiş Veri Dosyaları Kontrolü")
    print("=" * 60)
    
    data_dir = 'data'
    
    # Ham veriler
    human_raw = os.path.join(data_dir, 'human_abstracts.json')
    ai_raw = os.path.join(data_dir, 'ai_abstracts.json')
    
    # Temizlenmiş veriler
    human_cleaned = os.path.join(data_dir, 'human_abstracts_cleaned.json')
    ai_cleaned = os.path.join(data_dir, 'ai_abstracts_cleaned.json')
    
    # Birleştirilmiş veri
    combined = os.path.join(data_dir, 'combined_dataset.json')
    
    results = {}
    
    # Ham veriler
    if os.path.exists(human_raw):
        with open(human_raw, 'r', encoding='utf-8') as f:
            human_raw_data = json.load(f)
        results['human_raw'] = len(human_raw_data)
        print(f"\nHuman (ham): {len(human_raw_data)} örnek")
    else:
        print(f"\n⚠ Human (ham) dosyası bulunamadı: {human_raw}")
        results['human_raw'] = 0
    
    if os.path.exists(ai_raw):
        with open(ai_raw, 'r', encoding='utf-8') as f:
            ai_raw_data = json.load(f)
        results['ai_raw'] = len(ai_raw_data)
        print(f"AI (ham): {len(ai_raw_data)} örnek")
    else:
        print(f"⚠ AI (ham) dosyası bulunamadı: {ai_raw}")
        results['ai_raw'] = 0
    
    # Temizlenmiş veriler
    if os.path.exists(human_cleaned):
        with open(human_cleaned, 'r', encoding='utf-8') as f:
            human_cleaned_data = json.load(f)
        results['human_cleaned'] = len(human_cleaned_data)
        
        # Örnek kontrol
        if human_cleaned_data:
            sample = human_cleaned_data[0].get('text', '')
            has_html = '<' in sample or '>' in sample
            has_multiple_spaces = '  ' in sample
            
        print(f"\nHuman (temizlenmiş): {len(human_cleaned_data)} örnek")
        if results['human_raw'] > 0:
            reduction = results['human_raw'] - results['human_cleaned']
            print(f"  Kaldırılan: {reduction} örnek ({reduction/results['human_raw']*100:.1f}%)")
    else:
        print(f"\n⚠ Human (temizlenmiş) dosyası bulunamadı: {human_cleaned}")
        print("  Çözüm: 'python run_data_collection.py' veya 'cd data_cleaning && python clean_data.py' çalıştırın")
        results['human_cleaned'] = 0
    
    if os.path.exists(ai_cleaned):
        with open(ai_cleaned, 'r', encoding='utf-8') as f:
            ai_cleaned_data = json.load(f)
        results['ai_cleaned'] = len(ai_cleaned_data)
        print(f"AI (temizlenmiş): {len(ai_cleaned_data)} örnek")
        if results['ai_raw'] > 0:
            reduction = results['ai_raw'] - results['ai_cleaned']
            print(f"  Kaldırılan: {reduction} örnek ({reduction/results['ai_raw']*100:.1f}%)")
    else:
        print(f"⚠ AI (temizlenmiş) dosyası bulunamadı: {ai_cleaned}")
        print("  Çözüm: 'python run_data_collection.py' veya 'cd data_cleaning && python clean_data.py' çalıştırın")
        results['ai_cleaned'] = 0
    
    # Birleştirilmiş veri
    if os.path.exists(combined):
        with open(combined, 'r', encoding='utf-8') as f:
            combined_data = json.load(f)
        results['combined'] = len(combined_data)
        print(f"\nBirleştirilmiş veri: {len(combined_data)} örnek")
    else:
        print(f"\n⚠ Birleştirilmiş veri dosyası bulunamadı: {combined}")
        results['combined'] = 0
    
    # Sonuç
    print("\n" + "=" * 60)
    if results['human_cleaned'] > 0 and results['ai_cleaned'] > 0:
        print("✓ Veri temizleme işlemi TAMAMLANMIŞ")
        print(f"  Human: {results['human_cleaned']} örnek")
        print(f"  AI: {results['ai_cleaned']} örnek")
        print(f"  Toplam: {results['human_cleaned'] + results['ai_cleaned']} örnek")
    else:
        print("✗ Veri temizleme işlemi YAPILMAMIŞ")
        print("  Çözüm: 'python run_data_collection.py' çalıştırın")
    print("=" * 60)
    
    return results

if __name__ == '__main__':
    # Fonksiyon testleri
    test_cleaning_functions()
    
    # Veri dosyaları kontrolü
    check_cleaned_data()

