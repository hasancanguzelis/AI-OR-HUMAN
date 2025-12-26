"""
Wikipedia'dan çeşitli konularda makale özetleri toplama
https://www.wikipedia.org
"""
import requests
import time
import json
import os
import re
from urllib.parse import quote

WIKIPEDIA_API_URL = "https://en.wikipedia.org/api/rest_v1/page/summary/"

def get_wikipedia_topics():
    """Wikipedia'dan çeşitli konu başlıkları"""
    # Çeşitli kategorilerden konular
    topics = [
        # Bilim ve Teknoloji
        "Machine learning", "Artificial intelligence", "Quantum computing",
        "Neural networks", "Data science", "Computer vision",
        "Natural language processing", "Robotics", "Cybersecurity",
        
        # Tarih ve Kültür
        "World War II", "Renaissance", "Industrial Revolution",
        "Ancient Greece", "Roman Empire", "Middle Ages",
        "Enlightenment", "French Revolution", "American Revolution",
        
        # Edebiyat
        "Shakespeare", "Charles Dickens", "Jane Austen",
        "Mark Twain", "Ernest Hemingway", "George Orwell",
        "Science fiction", "Poetry", "Novel",
        
        # Felsefe ve Düşünce
        "Philosophy", "Ethics", "Logic", "Metaphysics",
        "Existentialism", "Stoicism", "Buddhism", "Confucianism",
        
        # Sanat
        "Painting", "Sculpture", "Music", "Theater",
        "Cinema", "Photography", "Architecture",
        
        # Coğrafya ve Doğa
        "Geography", "Climate", "Ecosystem", "Biodiversity",
        "Ocean", "Mountain", "Forest", "Desert",
        
        # Sosyal Bilimler
        "Psychology", "Sociology", "Anthropology", "Economics",
        "Political science", "Linguistics", "Education",
        
        # Sağlık ve Tıp
        "Medicine", "Biology", "Chemistry", "Physics",
        "Anatomy", "Physiology", "Genetics", "Evolution"
    ]
    return topics

def get_wikipedia_summary(topic):
    """Wikipedia'dan bir konu hakkında özet al"""
    try:
        # URL encoding - boşlukları alt çizgi ile değiştir
        topic_encoded = topic.replace(' ', '_')
        url = f"{WIKIPEDIA_API_URL}{quote(topic_encoded)}"
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=15)
        
        if response.status_code == 200:
            data = response.json()
            extract = data.get('extract', '')
            
            if extract and len(extract) > 100:
                # HTML etiketlerini temizle
                extract = re.sub(r'<[^>]+>', '', extract)
                # Fazla boşlukları temizle
                extract = re.sub(r'\s+', ' ', extract).strip()
                
                return extract
        elif response.status_code == 404:
            # Sayfa bulunamadı - sessizce devam et
            return None
        else:
            # Diğer hatalar
            return None
    except requests.exceptions.Timeout:
        return None
    except requests.exceptions.RequestException as e:
        return None
    except Exception as e:
        return None

def collect_wikipedia_abstracts(num_samples=1000):
    """Wikipedia'dan çeşitli konularda özetler topla"""
    print(f"Wikipedia'dan {num_samples} ozet toplaniyor...")
    print(f"Kaynak: https://www.wikipedia.org")
    
    topics = get_wikipedia_topics()
    all_abstracts = []
    seen_texts = set()
    
    # Her konudan birden fazla örnek almak için döngü
    topic_index = 0
    attempts = 0
    max_attempts = num_samples * 3
    
    while len(all_abstracts) < num_samples and attempts < max_attempts:
        attempts += 1
        
        # Konuları döngüsel olarak kullan
        topic = topics[topic_index % len(topics)]
        topic_index += 1
        
        # Daha sık progress güncellemesi
        if attempts % 10 == 0:
            print(f"  Ilerleme: {len(all_abstracts)}/{num_samples} (deneme: {attempts})")
        
        summary = get_wikipedia_summary(topic)
        
        # Rate limiting - her istekten sonra bekle
        time.sleep(0.3)  # Wikipedia için uygun rate limiting
        
        if summary:
            # Özeti parçalara böl (200-500 karakter arası)
            if len(summary) > 500:
                # Cümlelere böl
                sentences = re.split(r'[.!?]+', summary)
                current_chunk = ""
                
                for sentence in sentences:
                    sentence = sentence.strip()
                    if not sentence:
                        continue
                    
                    if len(current_chunk) + len(sentence) < 500:
                        current_chunk += sentence + ". "
                    else:
                        if len(current_chunk) >= 200:
                            chunk = current_chunk.strip()
                            if chunk not in seen_texts and len(chunk) <= 1000:
                                seen_texts.add(chunk)
                                all_abstracts.append({
                                    'text': chunk,
                                    'label': 'human',
                                    'source': 'wikipedia',
                                    'topic': topic
                                })
                                if len(all_abstracts) >= num_samples:
                                    break
                        current_chunk = sentence + ". "
                
                # Son parçayı ekle
                if len(current_chunk) >= 200 and len(all_abstracts) < num_samples:
                    chunk = current_chunk.strip()
                    if chunk not in seen_texts and len(chunk) <= 1000:
                        seen_texts.add(chunk)
                        all_abstracts.append({
                            'text': chunk,
                            'label': 'human',
                            'source': 'wikipedia',
                            'topic': topic
                        })
            elif len(summary) >= 200:
                # Uygun uzunlukta, direkt ekle
                if summary not in seen_texts and len(summary) <= 1000:
                    seen_texts.add(summary)
                    all_abstracts.append({
                        'text': summary,
                        'label': 'human',
                        'source': 'wikipedia',
                        'topic': topic
                    })
        
    print(f"\nToplam {len(all_abstracts)} Wikipedia ozeti toplandi.")
    
    # Eğer yeterli örnek toplanamadıysa uyarı ver
    if len(all_abstracts) < num_samples:
        print(f"UYARI: Hedef {num_samples} idi, {len(all_abstracts)} toplandi.")
        print("Bazi konular icin sayfa bulunamadi veya rate limiting nedeniyle durduruldu.")
    
    return all_abstracts[:num_samples]

def save_data(data, filename):
    """Veriyi JSON dosyasına kaydet"""
    os.makedirs('../data', exist_ok=True)
    filepath = os.path.join('../data', filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"Veri kaydedildi: {filepath} ({len(data)} ornek)")

if __name__ == '__main__':
    print("Wikipedia veri toplama baslatiliyor...")
    wikipedia_abstracts = collect_wikipedia_abstracts(1000)
    save_data(wikipedia_abstracts, 'wikipedia_human_abstracts.json')
    print(f"Toplam {len(wikipedia_abstracts)} Wikipedia ozeti toplandi.")

