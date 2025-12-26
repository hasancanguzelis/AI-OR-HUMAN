"""
Model eğitimini iyileştirme scripti
- Daha iyi veri toplama
- İyileştirilmiş model hiperparametreleri
- Daha çeşitli veri seti
"""
import os
import sys

def main():
    print("=" * 60)
    print("MODEL EGITIMI IYILESTIRME")
    print("=" * 60)
    print("\nYapilacaklar:")
    print("1. Daha cesitli AI verileri uretme")
    print("2. Daha fazla human verisi toplama")
    print("3. Iyilestirilmis model hiperparametreleri ile egitim")
    print("4. Daha iyi TF-IDF ayarlari")
    print("\nBaslatiliyor...\n")
    
    # 1. Veri toplama (daha fazla)
    print("[1/2] Veri toplama (iyilestirilmis)...")
    os.chdir('data_collection')
    sys.path.insert(0, os.getcwd())
    
    try:
        from collect_arxiv_data import collect_human_abstracts, save_data
        from generate_ai_abstracts import generate_ai_abstracts, save_data as save_ai_data
        
        # Daha fazla veri topla
        print("Human verileri toplaniyor (3500 ornek)...")
        human_abstracts = collect_human_abstracts(3500)
        save_data(human_abstracts, 'human_abstracts.json')
        
        print("\nAI verileri uretiliyor (3500 ornek)...")
        ai_abstracts = generate_ai_abstracts(3500)
        save_ai_data(ai_abstracts, 'ai_abstracts.json')
        
    except Exception as e:
        print(f"Hata: {e}")
        import traceback
        traceback.print_exc()
    finally:
        os.chdir('..')
    
    # 2. Veri temizleme
    print("\n[2/2] Veri temizleme...")
    os.chdir('data_cleaning')
    sys.path.insert(0, os.getcwd())
    
    try:
        from clean_data import clean_dataset, combine_datasets
        
        human_file = '../data/human_abstracts.json'
        ai_file = '../data/ai_abstracts.json'
        
        if os.path.exists(human_file):
            clean_dataset(human_file, 'human_abstracts_cleaned.json')
        if os.path.exists(ai_file):
            clean_dataset(ai_file, 'ai_abstracts_cleaned.json')
        
        human_cleaned = '../data/human_abstracts_cleaned.json'
        ai_cleaned = '../data/ai_abstracts_cleaned.json'
        
        if os.path.exists(human_cleaned) and os.path.exists(ai_cleaned):
            combine_datasets(human_cleaned, ai_cleaned, 'combined_dataset.json')
    except Exception as e:
        print(f"Hata: {e}")
        import traceback
        traceback.print_exc()
    finally:
        os.chdir('..')
    
    # 3. Model eğitimi
    print("\n[3/3] Iyilestirilmis modeller ile egitim...")
    print("py run_model_training.py komutunu calistirin.")

if __name__ == '__main__':
    main()

