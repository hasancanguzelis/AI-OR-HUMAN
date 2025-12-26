"""
arXiv API kullanarak makale özetleri toplama scripti
MIT License uyumlu veriler toplanır
"""
import requests
import time
import json
import os
from datetime import datetime

ARXIV_API_URL = "http://export.arxiv.org/api/query"

def search_arxiv(query, max_results=100, start=0):
    """arXiv'den makale özetleri ara"""
    params = {
        'search_query': query,
        'start': start,
        'max_results': max_results,
        'sortBy': 'submittedDate',
        'sortOrder': 'descending'
    }
    
    try:
        response = requests.get(ARXIV_API_URL, params=params)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print(f"Hata: {e}")
        return None

def parse_arxiv_xml(xml_content):
    """arXiv XML içeriğini parse et"""
    import xml.etree.ElementTree as ET
    
    try:
        root = ET.fromstring(xml_content)
        ns = {'atom': 'http://www.w3.org/2005/Atom'}
        
        entries = []
        for entry in root.findall('atom:entry', ns):
            title = entry.find('atom:title', ns)
            summary = entry.find('atom:summary', ns)
            published = entry.find('atom:published', ns)
            
            if title is not None and summary is not None:
                abstract_text = summary.text.strip() if summary.text else ''
                # Minimum uzunluk kontrolü
                if len(abstract_text) > 100:
                    entries.append({
                        'title': title.text.strip() if title.text else '',
                        'abstract': abstract_text,
                        'published': published.text if published is not None else '',
                        'source': 'arxiv'
                    })
        
        return entries
    except Exception as e:
        print(f"Parse hatası: {e}")
        return []

def collect_human_abstracts(num_samples=3000):
    """İnsan yazımı özetler topla - arXiv API kullanarak"""
    print(f"İnsan yazımı {num_samples} özet toplanıyor...")
    print("Kaynak: https://arxiv.org/search/")
    
    # Daha fazla kategori ekleyerek çeşitliliği artır
    # Farklı alanlardan özetler topla
    categories = [
        'cat:cs.AI',      # Artificial Intelligence
        'cat:cs.CL',      # Computation and Language
        'cat:cs.LG',      # Machine Learning
        'cat:cs.CV',      # Computer Vision
        'cat:stat.ML',    # Machine Learning (Statistics)
        'cat:cs.NE',      # Neural and Evolutionary Computing
        'cat:cs.IR',      # Information Retrieval
        'cat:cs.CY',      # Computers and Society
        'cat:cs.SI',      # Social and Information Networks
        'cat:math.OC',    # Optimization and Control
        'cat:cs.SY',      # Systems and Control
        'cat:cs.DS',      # Data Structures and Algorithms
        'cat:cs.DB',      # Databases
        'cat:cs.SE',      # Software Engineering
        'cat:cs.PL',      # Programming Languages
        'cat:physics.soc-ph',  # Physics and Society
        'cat:econ.GN',    # General Economics
        'cat:q-bio.BM'    # Biomolecules
    ]
    
    all_abstracts = []
    samples_per_category = max(300, num_samples // len(categories))
    
    for category in categories:
        print(f"\nKategori: {category}")
        collected = 0
        start = 0
        max_attempts = 50  # Maksimum sayfa sayısı
        
        while collected < samples_per_category and start < max_attempts * 100:
            xml_content = search_arxiv(category, max_results=100, start=start)
            
            if xml_content:
                entries = parse_arxiv_xml(xml_content)
                
                if not entries:
                    print(f"  {category} için daha fazla sonuç bulunamadı.")
                    break
                
                for entry in entries:
                    abstract_text = entry.get('abstract', '')
                    if abstract_text and len(abstract_text) > 100:
                        all_abstracts.append({
                            'text': abstract_text,
                            'label': 'human',
                            'title': entry.get('title', ''),
                            'source': entry.get('source', 'arxiv')
                        })
                        collected += 1
                        
                        if collected >= samples_per_category:
                            break
                
                print(f"  Toplanan: {collected}/{samples_per_category}")
                
                if len(entries) < 100:
                    break
                
                start += 100
                time.sleep(2)  # Rate limiting - arXiv için önerilen
            else:
                print(f"  {category} için API hatası")
                break
            
            # Yeterli örnek toplandıysa dur
            if len(all_abstracts) >= num_samples:
                break
        
        if len(all_abstracts) >= num_samples:
            break
    
    print(f"\nToplam toplanan: {len(all_abstracts)} özet")
    
    # Minimum sayı kontrolü
    if len(all_abstracts) < num_samples:
        print(f"UYARI: Hedef {num_samples} ornek, ancak sadece {len(all_abstracts)} ornek toplandi.")
        print("Daha fazla kategori veya farklı tarih aralıkları deneniyor...")
        
        # Ek kategoriler deneyelim
        additional_categories = [
            'cat:cs.SY',      # Systems and Control
            'cat:cs.DS',      # Data Structures and Algorithms
            'cat:cs.DB',      # Databases
            'cat:cs.SE',      # Software Engineering
            'cat:cs.PL',      # Programming Languages
            'cat:cs.RO',      # Robotics
            'cat:cs.MA',      # Multiagent Systems
            'cat:cs.GR',      # Graphics
        ]
        
        remaining = num_samples - len(all_abstracts)
        for category in additional_categories:
            if len(all_abstracts) >= num_samples:
                break
            
            print(f"\nEk kategori: {category}")
            collected = 0
            start = 0
            
            while len(all_abstracts) < num_samples and start < 20 * 100:
                xml_content = search_arxiv(category, max_results=100, start=start)
                
                if xml_content:
                    entries = parse_arxiv_xml(xml_content)
                    
                    if not entries:
                        break
                    
                    for entry in entries:
                        if len(all_abstracts) >= num_samples:
                            break
                        
                        abstract_text = entry.get('abstract', '')
                        if abstract_text and len(abstract_text) > 100:
                            all_abstracts.append({
                                'text': abstract_text,
                                'label': 'human',
                                'title': entry.get('title', ''),
                                'source': entry.get('source', 'arxiv')
                            })
                            collected += 1
                    
                    if len(entries) < 100:
                        break
                    
                    start += 100
                    time.sleep(2)
                else:
                    break
            
            print(f"  Ek toplanan: {collected} özet")
    
    final_count = len(all_abstracts)
    if final_count < num_samples:
        print(f"\nUYARI: Toplam {final_count} ornek toplandi, hedef {num_samples} idi.")
        print("Mevcut verilerle devam ediliyor. Daha fazla veri için scripti tekrar çalıştırabilirsiniz.")
    else:
        print(f"\nBasarili: {final_count} ornek toplandi (hedef: {num_samples})")
    
    return all_abstracts[:num_samples] if len(all_abstracts) >= num_samples else all_abstracts

def save_data(data, filename):
    """Veriyi JSON dosyasına kaydet"""
    os.makedirs('../data', exist_ok=True)
    filepath = os.path.join('../data', filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"Veri kaydedildi: {filepath} ({len(data)} örnek)")

if __name__ == '__main__':
    print("arXiv veri toplama başlatılıyor...")
    human_abstracts = collect_human_abstracts(3000)
    save_data(human_abstracts, 'human_abstracts.json')
    print(f"Toplam {len(human_abstracts)} insan yazımı özet toplandı.")

