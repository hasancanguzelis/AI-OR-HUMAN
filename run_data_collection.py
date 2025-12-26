"""
Veri toplama scriptlerini çalıştırma
User Story-1: Veri Seti Toplama
"""
import os
import sys

def main():
    print("=" * 60)
    print("User Story-1: Veri Seti Toplama")
    print("=" * 60)
    
    # 1. arXiv verilerini topla (bilimsel makale özetleri)
    print("\n[1/4] arXiv'den insan yazımı özetler toplanıyor...")
    print("Kaynak: https://arxiv.org/search/")
    
    os.chdir('data_collection')
    sys.path.insert(0, os.getcwd())
    
    try:
        from collect_arxiv_data import collect_human_abstracts, save_data
        arxiv_abstracts = collect_human_abstracts(2000)  # 2000 bilimsel özet
        save_data(arxiv_abstracts, 'arxiv_human_abstracts.json')
        print(f"OK: {len(arxiv_abstracts)} arXiv ozeti toplandi.")
    except Exception as e:
        print(f"HATA: {e}")
        import traceback
        traceback.print_exc()
        arxiv_abstracts = []
    finally:
        os.chdir('..')
    
    # 2. Project Gutenberg verilerini topla (edebi metinler)
    print("\n[2/7] Project Gutenberg'den insan yazımı özetler toplanıyor...")
    print("Kaynak: https://www.gutenberg.org")
    
    os.chdir('data_collection')
    sys.path.insert(0, os.getcwd())
    
    try:
        from collect_gutenberg_data import collect_gutenberg_abstracts, save_data as save_gutenberg_data
        gutenberg_abstracts = collect_gutenberg_abstracts(1000)  # 1000 edebi özet
        save_gutenberg_data(gutenberg_abstracts, 'gutenberg_human_abstracts.json')
        print(f"OK: {len(gutenberg_abstracts)} Gutenberg ozeti toplandi.")
    except Exception as e:
        print(f"HATA: {e}")
        import traceback
        traceback.print_exc()
        gutenberg_abstracts = []
    finally:
        os.chdir('..')
    
    # 3. Wikipedia verilerini topla (ansiklopedik metinler)
    print("\n[3/7] Wikipedia'dan insan yazımı özetler toplanıyor...")
    print("Kaynak: https://www.wikipedia.org")
    
    os.chdir('data_collection')
    sys.path.insert(0, os.getcwd())
    
    try:
        from collect_wikipedia_data import collect_wikipedia_abstracts, save_data as save_wikipedia_data
        wikipedia_abstracts = collect_wikipedia_abstracts(1000)  # 1000 ansiklopedik özet
        save_wikipedia_data(wikipedia_abstracts, 'wikipedia_human_abstracts.json')
        print(f"OK: {len(wikipedia_abstracts)} Wikipedia ozeti toplandi.")
    except Exception as e:
        print(f"HATA: {e}")
        import traceback
        traceback.print_exc()
        wikipedia_abstracts = []
    finally:
        os.chdir('..')
    
    # 4. Reddit verilerini topla (doğal konuşma metinleri)
    print("\n[4/7] Reddit'ten insan yazımı metinler toplanıyor...")
    print("Kaynak: https://www.reddit.com")
    
    os.chdir('data_collection')
    sys.path.insert(0, os.getcwd())
    
    try:
        from collect_reddit_data import collect_reddit_abstracts, save_data as save_reddit_data
        reddit_texts = collect_reddit_abstracts(1000)  # 1000 Reddit metni
        save_reddit_data(reddit_texts, 'reddit_human_texts.json')
        print(f"OK: {len(reddit_texts)} Reddit metni toplandi.")
    except Exception as e:
        print(f"HATA: {e}")
        import traceback
        traceback.print_exc()
        reddit_texts = []
    finally:
        os.chdir('..')
    
    # 5. Human verilerini birleştir
    print("\n[5/7] Human verileri birleştiriliyor...")
    
    os.chdir('data_collection')
    sys.path.insert(0, os.getcwd())
    
    try:
        import json
        from collect_arxiv_data import save_data
        all_human_abstracts = arxiv_abstracts + gutenberg_abstracts + wikipedia_abstracts + reddit_texts
        save_data(all_human_abstracts, 'human_abstracts.json')
        print(f"OK: Toplam {len(all_human_abstracts)} human yazimi ozet birlesitirildi.")
        print(f"  - arXiv: {len(arxiv_abstracts)}")
        print(f"  - Gutenberg: {len(gutenberg_abstracts)}")
        print(f"  - Wikipedia: {len(wikipedia_abstracts)}")
        print(f"  - Reddit: {len(reddit_texts)}")
    except Exception as e:
        print(f"HATA: {e}")
        import traceback
        traceback.print_exc()
        return
    finally:
        os.chdir('..')
    
    # 6. AI özetlerini üret (çeşitlendirilmiş)
    print("\n[6/7] AI yazımı özetler üretiliyor (cesitlendirilmis)...")
    
    os.chdir('data_collection')
    sys.path.insert(0, os.getcwd())
    
    try:
        from generate_ai_abstracts import generate_ai_abstracts, save_data as save_ai_data
        ai_abstracts = generate_ai_abstracts(3000)
        save_ai_data(ai_abstracts, 'ai_abstracts.json')
        print(f"OK: {len(ai_abstracts)} AI yazimi ozet uretildi.")
    except Exception as e:
        print(f"HATA: {e}")
        import traceback
        traceback.print_exc()
        return
    finally:
        os.chdir('..')
    
    # 7. Veri temizleme
    print("\n[7/7] Veriler temizleniyor...")
    
    os.chdir('data_cleaning')
    sys.path.insert(0, os.getcwd())
    
    try:
        from clean_data import clean_dataset, combine_datasets
        
        # Dosya yolları (clean_data.py'deki fonksiyonlar ../data/ kullanıyor)
        human_file = '../data/human_abstracts.json'
        ai_file = '../data/ai_abstracts.json'
        
        if os.path.exists(human_file):
            clean_dataset(human_file, 'human_abstracts_cleaned.json')
        else:
            print(f"⚠ Dosya bulunamadı: {human_file}")
        
        if os.path.exists(ai_file):
            clean_dataset(ai_file, 'ai_abstracts_cleaned.json')
        else:
            print(f"⚠ Dosya bulunamadı: {ai_file}")
        
        human_cleaned = '../data/human_abstracts_cleaned.json'
        ai_cleaned = '../data/ai_abstracts_cleaned.json'
        
        if os.path.exists(human_cleaned) and os.path.exists(ai_cleaned):
            combine_datasets(human_cleaned, ai_cleaned, 'combined_dataset.json')
            print("OK: Veriler temizlendi ve birlestirildi.")
        else:
            print("UYARI: Temizlenmis veri dosyalari bulunamadi.")
    except Exception as e:
        print(f"HATA: {e}")
        import traceback
        traceback.print_exc()
    finally:
        os.chdir('..')
    
    print("\n" + "=" * 60)
    print("Veri toplama tamamlandı!")
    print("=" * 60)
    print("\nSonraki adım: Model eğitimi için 'run_model_training.py' çalıştırın.")

if __name__ == '__main__':
    main()

