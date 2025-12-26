"""
Reddit'ten çeşitli subreddit'lerden metinler toplama
Reddit API kullanarak doğal insan yazımı metinler
"""
import requests
import time
import json
import os
import re

REDDIT_API_URL = "https://www.reddit.com/r/{}/hot.json"

def get_reddit_posts(subreddit, limit=25):
    """Reddit'ten post'ları al"""
    try:
        url = REDDIT_API_URL.format(subreddit)
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10, params={'limit': limit})
        
        if response.status_code == 200:
            data = response.json()
            posts = []
            
            for child in data.get('data', {}).get('children', []):
                post_data = child.get('data', {})
                title = post_data.get('title', '')
                selftext = post_data.get('selftext', '')
                
                # Title ve selftext'i birleştir
                text = f"{title}. {selftext}".strip()
                
                if text and len(text) > 100:
                    posts.append({
                        'text': text,
                        'subreddit': subreddit,
                        'score': post_data.get('score', 0)
                    })
            
            return posts
        return []
    except Exception as e:
        print(f"  Reddit hatasi (r/{subreddit}): {e}")
        return []

def collect_reddit_abstracts(num_samples=1000):
    """Reddit'ten çeşitli subreddit'lerden metinler topla"""
    print(f"Reddit'ten {num_samples} metin toplaniyor...")
    print(f"Kaynak: https://www.reddit.com")
    
    # Çeşitli subreddit'ler
    subreddits = [
        # Teknoloji
        'technology', 'programming', 'MachineLearning', 'computerscience',
        'artificial', 'webdev', 'gamedev', 'cybersecurity',
        
        # Bilim
        'science', 'askscience', 'explainlikeimfive', 'todayilearned',
        'space', 'biology', 'chemistry', 'physics',
        
        # Edebiyat ve Yazma
        'writing', 'books', 'literature', 'poetry',
        'WritingPrompts', 'shortstories', 'FanFiction',
        
        # Tarih ve Kültür
        'history', 'AskHistorians', 'worldnews', 'politics',
        'philosophy', 'religion', 'anthropology',
        
        # Sanat ve Yaratıcılık
        'art', 'music', 'movies', 'television',
        'photography', 'design', 'architecture',
        
        # Günlük Hayat
        'life', 'advice', 'relationships', 'personalfinance',
        'fitness', 'cooking', 'travel', 'food'
    ]
    
    all_texts = []
    seen_texts = set()
    
    for subreddit in subreddits:
        if len(all_texts) >= num_samples:
            break
        
        print(f"  r/{subreddit} isleniyor...")
        posts = get_reddit_posts(subreddit, limit=25)
        
        for post in posts:
            if len(all_texts) >= num_samples:
                break
            
            text = post['text']
            
            # Uzunluk kontrolü ve temizleme
            if 200 <= len(text) <= 1000:
                # HTML ve özel karakterleri temizle
                text = re.sub(r'<[^>]+>', '', text)
                text = re.sub(r'\[.*?\]\(.*?\)', '', text)  # Markdown linkler
                text = re.sub(r'\s+', ' ', text).strip()
                
                if text and text not in seen_texts:
                    seen_texts.add(text)
                    all_texts.append({
                        'text': text,
                        'label': 'human',
                        'source': 'reddit',
                        'subreddit': subreddit
                    })
        
        time.sleep(2)  # Rate limiting - Reddit API için dikkatli ol
        
        if len(all_texts) % 100 == 0:
            print(f"  Ilerleme: {len(all_texts)}/{num_samples}")
    
    print(f"\nToplam {len(all_texts)} Reddit metni toplandi.")
    return all_texts[:num_samples]

def save_data(data, filename):
    """Veriyi JSON dosyasına kaydet"""
    os.makedirs('../data', exist_ok=True)
    filepath = os.path.join('../data', filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"Veri kaydedildi: {filepath} ({len(data)} ornek)")

if __name__ == '__main__':
    print("Reddit veri toplama baslatiliyor...")
    reddit_texts = collect_reddit_abstracts(1000)
    save_data(reddit_texts, 'reddit_human_texts.json')
    print(f"Toplam {len(reddit_texts)} Reddit metni toplandi.")

