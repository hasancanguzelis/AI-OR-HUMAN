"""
Veri temizleme scripti
- Gereksiz karakterleri temizle
- Minimum/maksimum uzunluk kontrolü
- Duplicate kontrolü
- Encoding sorunlarını düzelt
"""
import json
import os
import re
from collections import Counter

def clean_text(text):
    """Metni temizle"""
    if not text or not isinstance(text, str):
        return ""
    
    # HTML etiketlerini kaldır
    text = re.sub(r'<[^>]+>', '', text)
    
    # Fazla boşlukları temizle
    text = re.sub(r'\s+', ' ', text)
    
    # Özel karakterleri temizle (bazılarını koru)
    text = re.sub(r'[^\w\s\.\,\;\:\!\?\-\(\)\[\]\{\}\'\"]+', '', text)
    
    # Başlangıç ve bitiş boşluklarını kaldır
    text = text.strip()
    
    return text

def remove_duplicates(data):
    """Duplicate örnekleri kaldır"""
    seen_texts = set()
    unique_data = []
    
    for item in data:
        text = item.get('text', '').lower().strip()
        if text and text not in seen_texts:
            seen_texts.add(text)
            unique_data.append(item)
    
    return unique_data

def filter_by_length(data, min_length=100, max_length=5000):
    """Uzunluk filtresi"""
    filtered = []
    
    for item in data:
        text = item.get('text', '')
        length = len(text)
        
        if min_length <= length <= max_length:
            filtered.append(item)
    
    return filtered

def clean_dataset(input_file, output_file):
    """Veri setini temizle"""
    print(f"Veri seti temizleniyor: {input_file}")
    
    # Veriyi yükle
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"Orijinal örnek sayısı: {len(data)}")
    
    # Temizleme adımları
    cleaned_data = []
    
    for item in data:
        original_text = item.get('text', '')
        cleaned_text = clean_text(original_text)
        
        if cleaned_text:
            item['text'] = cleaned_text
            cleaned_data.append(item)
    
    print(f"Temizleme sonrası: {len(cleaned_data)}")
    
    # Duplicate kontrolü
    cleaned_data = remove_duplicates(cleaned_data)
    print(f"Duplicate kaldırma sonrası: {len(cleaned_data)}")
    
    # Uzunluk filtresi
    cleaned_data = filter_by_length(cleaned_data, min_length=100, max_length=5000)
    print(f"Uzunluk filtresi sonrası: {len(cleaned_data)}")
    
    # İstatistikler
    lengths = [len(item['text']) for item in cleaned_data]
    print(f"\nİstatistikler:")
    print(f"  Ortalama uzunluk: {sum(lengths) / len(lengths):.2f}")
    print(f"  Min uzunluk: {min(lengths)}")
    print(f"  Max uzunluk: {max(lengths)}")
    
    # Kaydet
    os.makedirs('../data', exist_ok=True)
    output_path = os.path.join('../data', output_file)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(cleaned_data, f, ensure_ascii=False, indent=2)
    
    print(f"\nTemizlenmiş veri kaydedildi: {output_path}")
    return cleaned_data

def combine_datasets(human_file, ai_file, output_file):
    """İnsan ve AI verilerini birleştir - Minimum sayı kontrolü"""
    print("Veri setleri birleştiriliyor...")
    
    # Human verilerini yükle (tek dosya veya liste)
    if isinstance(human_file, list):
        # Birden fazla human veri dosyası
        human_data = []
        for file in human_file:
            if os.path.exists(file):
                with open(file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    human_data.extend(data)
            else:
                print(f"UYARI: Dosya bulunamadi: {file}")
    else:
        # Tek dosya
        with open(human_file, 'r', encoding='utf-8') as f:
            human_data = json.load(f)
    
    with open(ai_file, 'r', encoding='utf-8') as f:
        ai_data = json.load(f)
    
    # Label'ları sayısal yap
    for item in human_data:
        item['label_numeric'] = 0  # Human = 0
    
    for item in ai_data:
        item['label_numeric'] = 1  # AI = 1
    
    combined = human_data + ai_data
    
    print(f"\nBirleştirilmiş veri: {len(combined)} örnek")
    print(f"  Human: {len(human_data)}")
    print(f"  AI: {len(ai_data)}")
    
    # Minimum sayı kontrolü (User Story-1 gereksinimi: 3000 + 3000 = 6000)
    min_human = 3000
    min_ai = 3000
    min_total = 6000
    
    if len(human_data) < min_human:
        print(f"\nUYARI: Human verisi {len(human_data)} ornek, hedef {min_human} idi.")
    else:
        print(f"\nOK: Human verisi: {len(human_data)} ornek (hedef: {min_human})")
    
    if len(ai_data) < min_ai:
        print(f"UYARI: AI verisi {len(ai_data)} ornek, hedef {min_ai} idi.")
    else:
        print(f"OK: AI verisi: {len(ai_data)} ornek (hedef: {min_ai})")
    
    if len(combined) < min_total:
        print(f"\nUYARI: Toplam veri {len(combined)} ornek, hedef {min_total} idi.")
        print("Model egitimi icin yeterli veri olmayabilir. Veri toplama scriptini tekrar calistirin.")
    else:
        print(f"\nOK: Toplam veri: {len(combined)} ornek (hedef: {min_total})")
        print("User Story-1 gereksinimi karsilandi!")
    
    # Kaydet
    os.makedirs('../data', exist_ok=True)
    output_path = os.path.join('../data', output_file)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(combined, f, ensure_ascii=False, indent=2)
    
    print(f"\nBirleştirilmiş veri kaydedildi: {output_path}")
    return combined

if __name__ == '__main__':
    # Temizleme
    clean_dataset('../data/human_abstracts.json', 'human_abstracts_cleaned.json')
    clean_dataset('../data/ai_abstracts.json', 'ai_abstracts_cleaned.json')
    
    # Birleştirme
    combine_datasets(
        '../data/human_abstracts_cleaned.json',
        '../data/ai_abstracts_cleaned.json',
        'combined_dataset.json'
    )

