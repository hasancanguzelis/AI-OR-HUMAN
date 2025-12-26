"""
Model eğitimi scriptini çalıştırma
User Story-3: Model Eğitimi
3 Farklı ML Modeli: Naive Bayes, Random Forest, SVM
"""
import os
import sys

def check_prerequisites():
    """Önkoşulları kontrol et"""
    data_file = 'data/combined_dataset.json'
    
    if not os.path.exists(data_file):
        print(f"\nHATA: Veri dosyasi bulunamadi: {data_file}")
        print("\nCozum:")
        print("  1. Veri toplama: py run_data_collection.py")
        print("  2. Veya manuel: cd data_cleaning && py clean_data.py")
        return False
    
    # Veri dosyası boyutunu kontrol et
    import json
    try:
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if len(data) < 1000:
            print(f"\nUYARI: Veri seti cok kucuk ({len(data)} ornek)")
            print("  En az 1000 ornek onerilir. Model performansi dusuk olabilir.")
            print("  Devam ediliyor...")
            # response = input("  Devam etmek istiyor musunuz? (e/h): ")
            # if response.lower() != 'e':
            #     return False
    except Exception as e:
        print(f"\n✗ Veri dosyası okunamadı: {e}")
        return False
    
    return True

def main():
    print("=" * 60)
    print("User Story-3: Model Eğitimi")
    print("=" * 60)
    print("\n3 farklı ML modeli eğitilecek:")
    print("  1. Naive Bayes (MultinomialNB)")
    print("  2. Random Forest (RandomForestClassifier)")
    print("  3. SVM (Support Vector Machine)")
    print("\nÖnkoşullar kontrol ediliyor...")
    
    # Önkoşul kontrolü
    if not check_prerequisites():
        print("\nOnkosullar karsilanmadi. Egitim iptal edildi.")
        return
    
    print("OK: Onkosullar karsilandi")
    print("\nBaşlatılıyor...\n")
    
    os.chdir('model_training')
    sys.path.insert(0, os.getcwd())
    
    try:
        from train_models import main as train_main
        train_main()
    except Exception as e:
        print(f"\nHATA: {e}")
        import traceback
        traceback.print_exc()
        print("\nCozum onerileri:")
        print("  1. Veri setini kontrol edin: py verify_dataset_size.py")
        print("  2. Veri toplama scriptini tekrar calistirin")
        print("  3. Gerekli paketlerin yuklu oldugundan emin olun: pip install -r requirements.txt")
    finally:
        os.chdir('..')

if __name__ == '__main__':
    main()

