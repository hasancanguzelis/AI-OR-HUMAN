"""
Veri seti boyutunu kontrol etme scripti
User Story-1 gereksinimini kontrol eder: 3000 Human + 3000 AI = 6000 toplam
"""
import json
import os

def check_dataset_size():
    """Veri seti boyutlarını kontrol et"""
    print("=" * 60)
    print("Veri Seti Boyutu Kontrolü")
    print("User Story-1 Gereksinimi: 3000 Human + 3000 AI = 6000 Toplam")
    print("=" * 60)
    
    data_dir = 'data'
    
    # Ham veriler
    human_file = os.path.join(data_dir, 'human_abstracts.json')
    ai_file = os.path.join(data_dir, 'ai_abstracts.json')
    
    # Temizlenmiş veriler
    human_cleaned_file = os.path.join(data_dir, 'human_abstracts_cleaned.json')
    ai_cleaned_file = os.path.join(data_dir, 'ai_abstracts_cleaned.json')
    
    # Birleştirilmiş veri
    combined_file = os.path.join(data_dir, 'combined_dataset.json')
    
    results = {}
    
    # Ham verileri kontrol et
    print("\n[1] Ham Veriler:")
    if os.path.exists(human_file):
        with open(human_file, 'r', encoding='utf-8') as f:
            human_data = json.load(f)
        results['human_raw'] = len(human_data)
        print(f"  Human (ham): {len(human_data)} örnek")
    else:
        print(f"  ⚠ Human (ham) dosyası bulunamadı: {human_file}")
        results['human_raw'] = 0
    
    if os.path.exists(ai_file):
        with open(ai_file, 'r', encoding='utf-8') as f:
            ai_data = json.load(f)
        results['ai_raw'] = len(ai_data)
        print(f"  AI (ham): {len(ai_data)} örnek")
    else:
        print(f"  ⚠ AI (ham) dosyası bulunamadı: {ai_file}")
        results['ai_raw'] = 0
    
    # Temizlenmiş verileri kontrol et
    print("\n[2] Temizlenmiş Veriler:")
    if os.path.exists(human_cleaned_file):
        with open(human_cleaned_file, 'r', encoding='utf-8') as f:
            human_cleaned = json.load(f)
        results['human_cleaned'] = len(human_cleaned)
        print(f"  Human (temizlenmiş): {len(human_cleaned)} örnek")
    else:
        print(f"  ⚠ Human (temizlenmiş) dosyası bulunamadı: {human_cleaned_file}")
        results['human_cleaned'] = 0
    
    if os.path.exists(ai_cleaned_file):
        with open(ai_cleaned_file, 'r', encoding='utf-8') as f:
            ai_cleaned = json.load(f)
        results['ai_cleaned'] = len(ai_cleaned)
        print(f"  AI (temizlenmiş): {len(ai_cleaned)} örnek")
    else:
        print(f"  ⚠ AI (temizlenmiş) dosyası bulunamadı: {ai_cleaned_file}")
        results['ai_cleaned'] = 0
    
    # Birleştirilmiş veriyi kontrol et
    print("\n[3] Birleştirilmiş Veri:")
    if os.path.exists(combined_file):
        with open(combined_file, 'r', encoding='utf-8') as f:
            combined_data = json.load(f)
        
        human_count = sum(1 for item in combined_data if item.get('label_numeric') == 0)
        ai_count = sum(1 for item in combined_data if item.get('label_numeric') == 1)
        
        results['combined_total'] = len(combined_data)
        results['combined_human'] = human_count
        results['combined_ai'] = ai_count
        
        print(f"  Toplam: {len(combined_data)} örnek")
        print(f"  Human: {human_count} örnek")
        print(f"  AI: {ai_count} örnek")
    else:
        print(f"  ⚠ Birleştirilmiş veri dosyası bulunamadı: {combined_file}")
        results['combined_total'] = 0
        results['combined_human'] = 0
        results['combined_ai'] = 0
    
    # Gereksinim kontrolü
    print("\n" + "=" * 60)
    print("Gereksinim Kontrolü:")
    print("=" * 60)
    
    min_human = 3000
    min_ai = 3000
    min_total = 6000
    
    # Birleştirilmiş veri varsa onu kullan, yoksa temizlenmiş veriyi kullan
    if results['combined_total'] > 0:
        human_count = results['combined_human']
        ai_count = results['combined_ai']
        total_count = results['combined_total']
        data_type = "birleştirilmiş"
    elif results['human_cleaned'] > 0 or results['ai_cleaned'] > 0:
        human_count = results['human_cleaned']
        ai_count = results['ai_cleaned']
        total_count = human_count + ai_count
        data_type = "temizlenmiş"
    else:
        human_count = results['human_raw']
        ai_count = results['ai_raw']
        total_count = human_count + ai_count
        data_type = "ham"
    
    print(f"\nKullanılan veri tipi: {data_type}")
    print(f"\nHuman: {human_count} / {min_human} {'✓' if human_count >= min_human else '✗'}")
    print(f"AI: {ai_count} / {min_ai} {'✓' if ai_count >= min_ai else '✗'}")
    print(f"Toplam: {total_count} / {min_total} {'✓' if total_count >= min_total else '✗'}")
    
    # Sonuç
    print("\n" + "=" * 60)
    if human_count >= min_human and ai_count >= min_ai and total_count >= min_total:
        print("✓ User Story-1 gereksinimi KARŞILANDI!")
        print(f"  {human_count} Human + {ai_count} AI = {total_count} Toplam")
    else:
        print("✗ User Story-1 gereksinimi KARŞILANMADI!")
        if human_count < min_human:
            print(f"  Eksik Human: {min_human - human_count} örnek")
        if ai_count < min_ai:
            print(f"  Eksik AI: {min_ai - ai_count} örnek")
        print("\nÇözüm: 'python run_data_collection.py' scriptini tekrar çalıştırın.")
    print("=" * 60)
    
    return {
        'human': human_count,
        'ai': ai_count,
        'total': total_count,
        'meets_requirement': human_count >= min_human and ai_count >= min_ai and total_count >= min_total
    }

if __name__ == '__main__':
    check_dataset_size()

