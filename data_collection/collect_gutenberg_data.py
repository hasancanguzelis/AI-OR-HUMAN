"""
Project Gutenberg'den edebi metinler toplama
https://www.gutenberg.org
Telif hakkı süresi dolmuş eserler - ücretsiz kullanım
"""
import requests
import time
import json
import os
import re

GUTENBERG_BASE_URL = "https://www.gutenberg.org"
GUTENBERG_API_URL = "https://gutendex.com/api/books/"

def get_gutenberg_books(num_books=1000):
    """Project Gutenberg'den kitap listesi al"""
    print(f"Project Gutenberg'den {num_books} kitap listesi aliniyor...")
    print(f"Kaynak: https://www.gutenberg.org")
    
    books = []
    page = 1
    per_page = 32  # API default
    
    while len(books) < num_books:
        try:
            url = f"{GUTENBERG_API_URL}?page={page}"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if not data.get('results'):
                break
            
            for book in data['results']:
                if len(books) >= num_books:
                    break
                
                # Sadece İngilizce kitaplar
                if 'en' in book.get('languages', []):
                    books.append({
                        'id': book.get('id'),
                        'title': book.get('title', ''),
                        'authors': [author.get('name', '') for author in book.get('authors', [])],
                        'subjects': book.get('subjects', []),
                        'download_count': book.get('download_count', 0)
                    })
            
            if not data.get('next'):
                break
            
            page += 1
            time.sleep(1)  # Rate limiting
            
        except Exception as e:
            print(f"API hatasi: {e}")
            break
    
    print(f"Toplam {len(books)} kitap bulundu")
    return books[:num_books]

def extract_text_from_gutenberg(book_id):
    """Gutenberg kitabından metin çıkar"""
    try:
        # Gutenberg'den plain text URL'i
        text_url = f"https://www.gutenberg.org/files/{book_id}/{book_id}-0.txt"
        
        response = requests.get(text_url, timeout=30)
        if response.status_code == 404:
            # Alternatif URL formatı
            text_url = f"https://www.gutenberg.org/files/{book_id}/{book_id}.txt"
            response = requests.get(text_url, timeout=30)
        
        if response.status_code != 200:
            return None
        
        text = response.text
        
        # Gutenberg header/footer'ı temizle
        # Genellikle "*** START OF" ve "*** END OF" arasındaki kısım
        start_markers = [
            "*** START OF THE PROJECT GUTENBERG",
            "*** START OF THIS PROJECT GUTENBERG",
            "***START OF THE PROJECT GUTENBERG"
        ]
        end_markers = [
            "*** END OF THE PROJECT GUTENBERG",
            "*** END OF THIS PROJECT GUTENBERG",
            "***END OF THE PROJECT GUTENBERG"
        ]
        
        start_idx = len(text)
        for marker in start_markers:
            idx = text.find(marker)
            if idx != -1:
                start_idx = min(start_idx, idx)
        
        end_idx = 0
        for marker in end_markers:
            idx = text.find(marker)
            if idx != -1:
                end_idx = max(end_idx, idx)
        
        if start_idx < len(text) and end_idx > start_idx:
            text = text[start_idx:end_idx]
        
        # İlk ve son birkaç satırı temizle (genellikle metadata)
        lines = text.split('\n')
        # İlk 50 satırı atla (genellikle header)
        if len(lines) > 100:
            text = '\n'.join(lines[50:])
        
        return text.strip()
    
    except Exception as e:
        print(f"  Metin cikarma hatasi (kitap {book_id}): {e}")
        return None

def extract_abstracts_from_text(text, num_abstracts=10):
    """Metinden özet benzeri paragraflar çıkar"""
    if not text or len(text) < 500:
        return []
    
    # Paragrafları ayır
    paragraphs = re.split(r'\n\s*\n', text)
    paragraphs = [p.strip() for p in paragraphs if len(p.strip()) > 100]
    
    abstracts = []
    for para in paragraphs:
        # 200-500 karakter arası paragrafları seç
        if 200 <= len(para) <= 500:
            abstracts.append(para)
        elif len(para) > 500:
            # Uzun paragrafları böl
            sentences = re.split(r'[.!?]+', para)
            current_abstract = ""
            for sentence in sentences:
                if len(current_abstract) + len(sentence) < 500:
                    current_abstract += sentence + ". "
                else:
                    if len(current_abstract) >= 200:
                        abstracts.append(current_abstract.strip())
                    current_abstract = sentence + ". "
            if len(current_abstract) >= 200:
                abstracts.append(current_abstract.strip())
        
        if len(abstracts) >= num_abstracts:
            break
    
    return abstracts[:num_abstracts]

def collect_gutenberg_abstracts(num_samples=1500):
    """Project Gutenberg'den human yazımı özetler topla"""
    print(f"Project Gutenberg'den {num_samples} human yazimi ozet toplaniyor...")
    print(f"Kaynak: https://www.gutenberg.org")
    
    # Popüler kitapları al
    books = get_gutenberg_books(num_books=200)
    
    all_abstracts = []
    books_processed = 0
    
    for book in books:
        if len(all_abstracts) >= num_samples:
            break
        
        book_id = book.get('id')
        title = book.get('title', 'Unknown')
        
        print(f"\nKitap isleniyor: {title} (ID: {book_id})")
        
        # Metni çıkar
        text = extract_text_from_gutenberg(book_id)
        
        if text:
            # Özet benzeri paragraflar çıkar
            abstracts = extract_abstracts_from_text(text, num_abstracts=20)
            
            for abstract in abstracts:
                if len(all_abstracts) >= num_samples:
                    break
                
                all_abstracts.append({
                    'text': abstract,
                    'label': 'human',
                    'title': title,
                    'source': 'gutenberg',
                    'author': ', '.join(book.get('authors', []))
                })
            
            books_processed += 1
            print(f"  {len(abstracts)} ozet cikarildi. Toplam: {len(all_abstracts)}")
        else:
            print(f"  Metin cikarilamadi")
        
        time.sleep(2)  # Rate limiting
    
    print(f"\nToplam {len(all_abstracts)} ozet toplandi ({books_processed} kitaptan)")
    return all_abstracts[:num_samples]

def save_data(data, filename):
    """Veriyi JSON dosyasına kaydet"""
    os.makedirs('../data', exist_ok=True)
    filepath = os.path.join('../data', filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"Veri kaydedildi: {filepath} ({len(data)} ornek)")

if __name__ == '__main__':
    print("Project Gutenberg veri toplama baslatiliyor...")
    gutenberg_abstracts = collect_gutenberg_abstracts(1500)
    save_data(gutenberg_abstracts, 'gutenberg_human_abstracts.json')
    print(f"Toplam {len(gutenberg_abstracts)} Project Gutenberg ozeti toplandi.")

