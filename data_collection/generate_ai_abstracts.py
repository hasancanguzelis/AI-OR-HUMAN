"""
AI (Gemini) kullanarak makale özetleri üretme scripti
Google Gemini API kullanılır
"""
import json
import os
import time
try:
    from google import generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False
    print("UYARI: google-generativeai paketi yüklü değil. Fallback yöntem kullanılacak.")

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("UYARI: python-dotenv paketi yüklü değil.")

def setup_gemini():
    """Gemini API'yi yapılandır"""
    if not GEMINI_AVAILABLE:
        return None
    
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        print("UYARI: GEMINI_API_KEY bulunamadı. .env dosyasına ekleyin.")
        return None
    
    try:
        genai.configure(api_key=api_key)
        return genai.GenerativeModel('gemini-pro')
    except Exception as e:
        print(f"Gemini API hatası: {e}")
        return None

def generate_abstract(model, topic=None):
    """AI ile makale özeti üret"""
    if model is None:
        return None
    
    # Çok daha çeşitli promptlar - farklı stiller ve konular
    prompts = [
        # Bilimsel makale stilleri
        "Write a scientific abstract about machine learning applications in healthcare, approximately 200-300 words.",
        "Write a scientific abstract about natural language processing techniques, approximately 200-300 words.",
        "Write a scientific abstract about computer vision algorithms, approximately 200-300 words.",
        "Write a scientific abstract about deep learning architectures, approximately 200-300 words.",
        "Write a scientific abstract about reinforcement learning methods, approximately 200-300 words.",
        "Write a scientific abstract about neural network optimization, approximately 200-300 words.",
        "Write a scientific abstract about data mining techniques, approximately 200-300 words.",
        "Write a scientific abstract about pattern recognition systems, approximately 200-300 words.",
        
        # Blog yazısı stili
        "Write a blog post introduction about the future of artificial intelligence, approximately 200-300 words, in a conversational and engaging style.",
        "Write a blog post about recent developments in quantum computing, approximately 200-300 words, in an accessible and informative style.",
        "Write a blog post explaining machine learning concepts to beginners, approximately 200-300 words, in a friendly and clear style.",
        
        # Haber makalesi stili
        "Write a news article introduction about a breakthrough in medical research, approximately 200-300 words, in a journalistic style.",
        "Write a news article about technological innovations in renewable energy, approximately 200-300 words, in a professional news style.",
        
        # Açıklayıcı metin stili
        "Explain the concept of blockchain technology in detail, approximately 200-300 words, in a clear and educational style.",
        "Describe the process of photosynthesis in plants, approximately 200-300 words, in an informative and detailed style.",
        
        # Analitik metin stili
        "Analyze the impact of social media on modern communication, approximately 200-300 words, in an analytical and thoughtful style.",
        "Discuss the pros and cons of remote work, approximately 200-300 words, in a balanced and objective style.",
        
        # Yaratıcı metin stili
        "Write a creative description of a futuristic city, approximately 200-300 words, in a vivid and imaginative style.",
        "Describe a day in the life of an AI researcher, approximately 200-300 words, in a narrative and engaging style.",
    ]
    
    import random
    prompt = random.choice(prompts)
    
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Üretim hatası: {e}")
        return None

def generate_ai_abstracts(num_samples=3000):
    """AI yazımı özetler üret - Minimum num_samples garantisi"""
    print(f"AI yazımı {num_samples} özet üretiliyor...")
    
    model = setup_gemini()
    if model is None:
        print("Gemini API kullanılamıyor. Alternatif yöntem kullanılacak.")
        return generate_fallback_abstracts(num_samples)
    
    ai_abstracts = []
    max_attempts = num_samples * 2  # Maksimum deneme sayısı
    attempts = 0
    
    while len(ai_abstracts) < num_samples and attempts < max_attempts:
        attempts += 1
        
        if attempts % 100 == 0:
            print(f"İlerleme: {len(ai_abstracts)}/{num_samples} (deneme: {attempts})")
        
        abstract = generate_abstract(model)
        
        if abstract and len(abstract) > 100:
            ai_abstracts.append({
                'text': abstract,
                'label': 'ai',
                'source': 'gemini'
            })
        
        time.sleep(0.5)  # Rate limiting
    
    # Eğer yeterli örnek toplanamadıysa fallback kullan
    if len(ai_abstracts) < num_samples:
        print(f"\nUYARI: Gemini ile {len(ai_abstracts)} ornek uretildi, hedef {num_samples}.")
        print("Eksik kısım için fallback yöntem kullanılıyor...")
        remaining = num_samples - len(ai_abstracts)
        fallback_abstracts = generate_fallback_abstracts(remaining)
        ai_abstracts.extend(fallback_abstracts[:remaining])
    
    final_count = len(ai_abstracts)
    if final_count >= num_samples:
        print(f"\nBasarili: {final_count} AI ozet uretildi (hedef: {num_samples})")
    else:
        print(f"\nUYARI: Toplam {final_count} ornek uretildi, hedef {num_samples} idi.")
    
    return ai_abstracts[:num_samples] if len(ai_abstracts) >= num_samples else ai_abstracts

def generate_fallback_abstracts(num_samples=3000):
    """Gemini kullanılamazsa çok daha gerçekçi AI metinleri üret"""
    print("Fallback yöntem kullanılıyor...")
    print("Cok daha gercekci ve cesitli AI metinleri uretiliyor...")
    
    import random
    
    # Çok daha çeşitli ve doğal başlangıç cümleleri
    starters = [
        "This paper presents", "In this study, we", "We investigate", 
        "This work addresses", "We propose", "This research explores",
        "The present study examines", "We analyze", "This article discusses",
        "Our research focuses on", "We demonstrate", "This investigation",
        "In this paper, we", "This study introduces", "We present",
        "The objective of this research", "This work develops", "We explore"
    ]
    
    # Çok daha geniş konu yelpazesi
    topics = [
        "machine learning applications in healthcare", "natural language processing techniques",
        "computer vision algorithms", "deep learning architectures",
        "neural network optimization", "data mining methods",
        "pattern recognition systems", "artificial intelligence frameworks",
        "reinforcement learning strategies", "transfer learning approaches",
        "statistical analysis methods", "information retrieval systems",
        "quantum computing applications", "bioinformatics algorithms",
        "robotics and automation", "cybersecurity solutions",
        "human-computer interaction", "computational linguistics",
        "distributed systems", "cloud computing architectures"
    ]
    
    # Daha doğal metodoloji ifadeleri
    methodologies = [
        "using deep neural networks", "through ensemble methods",
        "via gradient descent optimization", "employing Bayesian inference",
        "with clustering algorithms", "using support vector machines",
        "through convolutional networks", "via recurrent architectures",
        "by leveraging transformer models", "using attention mechanisms",
        "through adversarial training", "via meta-learning approaches"
    ]
    
    # Daha doğal sonuç ifadeleri
    results = [
        "Our experiments demonstrate significant improvements",
        "The results show promising performance metrics",
        "We achieve state-of-the-art results",
        "Our approach outperforms existing methods",
        "The evaluation confirms the effectiveness",
        "Experimental validation shows superior performance",
        "The findings indicate substantial gains",
        "Our method shows consistent improvements",
        "The analysis reveals important insights"
    ]
    
    # Ek cümle yapıları (daha doğal akış için)
    connectors = [
        "Furthermore,", "Additionally,", "Moreover,", "In addition,",
        "Specifically,", "Notably,", "Importantly,", "Significantly,"
    ]
    
    # Sonuç cümleleri
    conclusions = [
        "This work contributes to the advancement of the field.",
        "The implications of these findings are significant.",
        "Future research directions are also discussed.",
        "These results have important practical applications.",
        "The proposed method opens new avenues for research.",
        "This study provides valuable insights for practitioners."
    ]
    
    ai_abstracts = []
    seen_texts = set()
    
    while len(ai_abstracts) < num_samples:
        starter = random.choice(starters)
        topic = random.choice(topics)
        method1 = random.choice(methodologies)
        method2 = random.choice(methodologies)
        result = random.choice(results)
        connector = random.choice(connectors) if random.random() > 0.3 else ""
        conclusion = random.choice(conclusions)
        
        # Çok daha doğal ve çeşitli özet yapıları
        abstract_templates = [
            # Yapı 1: Klasik akademik
            f"{starter} a novel approach to {topic}. {connector} Our methodology {method1} enables us to achieve significant results. {result} across multiple datasets. {conclusion}",
            
            # Yapı 2: Problem-çözüm odaklı
            f"{starter} a comprehensive solution to challenges in {topic}. We develop a framework that {method1} and {method2}. {result} in various experimental settings. The findings have important implications for future research.",
            
            # Yapı 3: Metodoloji odaklı
            f"{starter} an extensive investigation of {topic}. The proposed framework {method1} provides a robust solution. {connector} We employ {method2} to enhance performance. {result}. {conclusion}",
            
            # Yapı 4: Sonuç odaklı
            f"{starter} research on {topic} that demonstrates the effectiveness of {method1}. {connector} Our approach {method2} shows promising results. {result}. The contributions advance the current state of knowledge.",
            
            # Yapı 5: Karmaşık yapı
            f"{starter} a detailed analysis of {topic}. We propose a method that {method1} and incorporates {method2}. {connector} {result} in comprehensive evaluations. We conduct thorough analysis and validation. {conclusion}",
            
            # Yapı 6: Uzun ve detaylı
            f"{starter} an in-depth study of {topic}. The research addresses key challenges through {method1}. {connector} Our framework {method2} enables novel capabilities. {result} across diverse experimental conditions. The methodology involves careful design and rigorous evaluation. {conclusion}",
        ]
        
        # Rastgele bir template seç
        abstract = random.choice(abstract_templates)
        
        # Ek varyasyonlar ekle (daha doğal görünmesi için)
        if random.random() > 0.6:
            extra_sentences = [
                f" We evaluate our approach on standard benchmarks.",
                f" The experimental setup includes multiple datasets.",
                f" Our analysis covers various performance metrics.",
                f" The results are validated through extensive testing.",
            ]
            abstract += random.choice(extra_sentences)
        
        # Uzunluk kontrolü ve duplicate kontrolü
        abstract = abstract.strip()
        if 150 <= len(abstract) <= 1000 and abstract not in seen_texts:
            seen_texts.add(abstract)
            ai_abstracts.append({
                'text': abstract,
                'label': 'ai',
                'source': 'enhanced_template'
            })
        
        # Çok fazla deneme olursa break
        if len(seen_texts) > num_samples * 3:
            break
    
    print(f"Gelistirilmis fallback ile {len(ai_abstracts)} ornek uretildi.")
    return ai_abstracts

def save_data(data, filename):
    """Veriyi JSON dosyasına kaydet"""
    os.makedirs('../data', exist_ok=True)
    filepath = os.path.join('../data', filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"Veri kaydedildi: {filepath} ({len(data)} örnek)")

if __name__ == '__main__':
    print("AI özet üretimi başlatılıyor...")
    ai_abstracts = generate_ai_abstracts(3000)
    save_data(ai_abstracts, 'ai_abstracts.json')
    print(f"Toplam {len(ai_abstracts)} AI yazımı özet üretildi.")

