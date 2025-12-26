"""
3 farklı ML modeli eğitimi
- Naive Bayes
- Random Forest
- SVM
"""
import json
import os
import joblib
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report
from sklearn.model_selection import cross_val_score
import pandas as pd

def load_data(data_file):
    """Veri setini yükle"""
    print(f"Veri yükleniyor: {data_file}")
    
    with open(data_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    texts = [item['text'] for item in data]
    labels = [item['label_numeric'] for item in data]
    
    print(f"Yüklenen örnek sayısı: {len(texts)}")
    print(f"  Human (0): {labels.count(0)}")
    print(f"  AI (1): {labels.count(1)}")
    
    return texts, labels

def prepare_features(texts, vectorizer=None, fit=True):
    """TF-IDF özellik çıkarımı - İyileştirilmiş parametreler"""
    if vectorizer is None:
        vectorizer = TfidfVectorizer(
            max_features=15000,  # Daha fazla özellik - daha iyi pattern yakalama
            ngram_range=(1, 3),  # 3-gram'a kadar
            stop_words='english',
            min_df=2,  # Çok nadir kelimeleri filtrele
            max_df=0.85,  # Çok yaygın kelimeleri filtrele
            sublinear_tf=True,  # Log scaling
            norm='l2',  # L2 normalizasyonu
            smooth_idf=True,  # Smooth IDF
            use_idf=True  # IDF kullan
        )
    
    if fit:
        X = vectorizer.fit_transform(texts)
    else:
        X = vectorizer.transform(texts)
    
    return X, vectorizer

def train_naive_bayes(X_train_vec, y_train, X_test_vec, y_test):
    """Naive Bayes modeli eğit - İyileştirilmiş hiperparametreler"""
    print("\n=== Naive Bayes Eğitimi ===")
    
    # TF-IDF değerlerini pozitif yap (MultinomialNB için gerekli)
    # TF-IDF negatif olabilir, ama MultinomialNB pozitif bekler
    from scipy.sparse import csr_matrix
    import numpy as np
    
    # Negatif değerleri 0 yap veya absolute value al
    X_train_nb = X_train_vec.copy()
    X_test_nb = X_test_vec.copy()
    
    # Sparse matrix için: negatif değerleri 0 yap
    if hasattr(X_train_nb, 'data'):
        X_train_nb.data = np.maximum(X_train_nb.data, 0)
    if hasattr(X_test_nb, 'data'):
        X_test_nb.data = np.maximum(X_test_nb.data, 0)
    
    # İyileştirilmiş hiperparametreler
    model = MultinomialNB(
        alpha=1.0,  # Laplace smoothing - daha yüksek değer
        fit_prior=True,  # Class prior'ları veriden öğren
        class_prior=None  # Otomatik hesapla
    )
    model.fit(X_train_nb, y_train)
    
    # Cross-validation ile genelleme kontrolü
    cv_scores = cross_val_score(model, X_train_nb, y_train, cv=5, scoring='accuracy')
    print(f"Cross-validation Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
    
    # Tahminler
    y_pred = model.predict(X_test_nb)
    y_pred_proba = model.predict_proba(X_test_nb)
    
    # Test metrikleri
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average='weighted')
    recall = recall_score(y_test, y_pred, average='weighted')
    f1 = f1_score(y_test, y_pred, average='weighted')
    cm = confusion_matrix(y_test, y_pred)
    
    print(f"\nTest Set Metrikleri:")
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1-Score: {f1:.4f}")
    print(f"\nConfusion Matrix:\n{cm}")
    
    # Overfitting uyarısı
    if accuracy == 1.0 and cv_scores.mean() < 0.95:
        print(f"\nUYARI: Test accuracy 100% ama CV accuracy dusuk!")
        print(f"  Bu overfitting isareti olabilir. Daha fazla veri gerekebilir.")
    
    return model, {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1,
        'confusion_matrix': cm.tolist()
    }

def train_random_forest(X_train_vec, y_train, X_test_vec, y_test):
    """Random Forest modeli eğit - İyileştirilmiş hiperparametreler"""
    print("\n=== Random Forest Eğitimi ===")
    
    model = RandomForestClassifier(
        n_estimators=300,  # Daha fazla ağaç - daha iyi genelleme
        max_depth=25,  # Overfitting'i önlemek için biraz azalt
        min_samples_split=10,  # Overfitting'i önle
        min_samples_leaf=4,  # Daha fazla genelleme
        max_features='sqrt',  # Feature sampling
        random_state=42,
        n_jobs=-1,
        class_weight='balanced',  # Dengesiz veri için
        bootstrap=True,  # Bootstrap sampling
        oob_score=True  # Out-of-bag scoring
    )
    model.fit(X_train_vec, y_train)
    
    # Cross-validation
    cv_scores = cross_val_score(model, X_train_vec, y_train, cv=5, scoring='accuracy')
    print(f"Cross-validation Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
    
    # Tahminler
    y_pred = model.predict(X_test_vec)
    y_pred_proba = model.predict_proba(X_test_vec)
    
    # Test metrikleri
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average='weighted')
    recall = recall_score(y_test, y_pred, average='weighted')
    f1 = f1_score(y_test, y_pred, average='weighted')
    cm = confusion_matrix(y_test, y_pred)
    
    print(f"\nTest Set Metrikleri:")
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1-Score: {f1:.4f}")
    print(f"\nConfusion Matrix:\n{cm}")
    
    if accuracy == 1.0 and cv_scores.mean() < 0.95:
        print(f"\nUYARI: Test accuracy 100% ama CV accuracy dusuk! Overfitting olabilir.")
    
    return model, {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1,
        'confusion_matrix': cm.tolist()
    }

def train_svm(X_train_vec, y_train, X_test_vec, y_test):
    """SVM modeli eğit - İyileştirilmiş hiperparametreler"""
    print("\n=== SVM Eğitimi ===")
    
    model = SVC(
        kernel='rbf',  # RBF kernel - daha iyi non-linear pattern yakalama
        C=10.0,  # Daha yüksek C - daha az regularization
        gamma='scale',  # Otomatik gamma hesaplama
        probability=True,
        random_state=42,
        class_weight='balanced',  # Dengesiz veri için
        max_iter=1000  # Daha fazla iterasyon
    )
    model.fit(X_train_vec, y_train)
    
    # Cross-validation
    cv_scores = cross_val_score(model, X_train_vec, y_train, cv=5, scoring='accuracy')
    print(f"Cross-validation Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
    
    # Tahminler
    y_pred = model.predict(X_test_vec)
    y_pred_proba = model.predict_proba(X_test_vec)
    
    # Test metrikleri
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average='weighted')
    recall = recall_score(y_test, y_pred, average='weighted')
    f1 = f1_score(y_test, y_pred, average='weighted')
    cm = confusion_matrix(y_test, y_pred)
    
    print(f"\nTest Set Metrikleri:")
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1-Score: {f1:.4f}")
    print(f"\nConfusion Matrix:\n{cm}")
    
    if accuracy == 1.0 and cv_scores.mean() < 0.95:
        print(f"\nUYARI: Test accuracy 100% ama CV accuracy dusuk! Overfitting olabilir.")
    
    return model, {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1,
        'confusion_matrix': cm.tolist()
    }

def save_model(model, vectorizer, model_name, metrics):
    """Modeli ve vectorizer'ı kaydet"""
    os.makedirs('../backend/models', exist_ok=True)
    
    # Model kaydet
    model_path = os.path.join('../backend/models', f'{model_name}_model.joblib')
    joblib.dump(model, model_path)
    print(f"Model kaydedildi: {model_path}")
    
    # Vectorizer kaydet (sadece ilk model için)
    if model_name == 'naive_bayes':
        vectorizer_path = os.path.join('../backend/models', 'tfidf_vectorizer.joblib')
        joblib.dump(vectorizer, vectorizer_path)
        print(f"Vectorizer kaydedildi: {vectorizer_path}")
    
    # Metrikleri kaydet
    metrics_path = os.path.join('../backend/models', f'{model_name}_metrics.json')
    with open(metrics_path, 'w') as f:
        json.dump(metrics, f, indent=2)
    print(f"Metrikler kaydedildi: {metrics_path}")

def check_data_requirements(texts, labels):
    """Veri gereksinimlerini kontrol et"""
    min_samples = 1000  # Minimum eğitim için gerekli örnek sayısı
    
    if len(texts) < min_samples:
        raise ValueError(
            f"Yetersiz veri! En az {min_samples} örnek gerekli, "
            f"ancak {len(texts)} örnek bulundu. "
            f"Veri toplama scriptini çalıştırın: python run_data_collection.py"
        )
    
    # Label dağılımı kontrolü
    human_count = labels.count(0)
    ai_count = labels.count(1)
    
    if human_count == 0 or ai_count == 0:
        raise ValueError(
            f"Dengesiz veri! Human: {human_count}, AI: {ai_count}. "
            f"Her iki sınıf için de veri gerekli."
        )
    
    print(f"\nOK: Veri gereksinimleri karsilandi:")
    print(f"  Toplam ornek: {len(texts)}")
    print(f"  Human: {human_count} ({human_count/len(labels)*100:.1f}%)")
    print(f"  AI: {ai_count} ({ai_count/len(labels)*100:.1f}%)")

def clear_old_models():
    """Eski modelleri temizle"""
    models_dir = '../backend/models'
    if not os.path.exists(models_dir):
        return
    
    model_files = [
        'naive_bayes_model.joblib',
        'random_forest_model.joblib',
        'svm_model.joblib',
        'tfidf_vectorizer.joblib',
        'naive_bayes_metrics.json',
        'random_forest_metrics.json',
        'svm_metrics.json'
    ]
    
    removed = 0
    for filename in model_files:
        filepath = os.path.join(models_dir, filename)
        if os.path.exists(filepath):
            try:
                os.remove(filepath)
                removed += 1
            except Exception as e:
                print(f"  ⚠ Eski model silinemedi: {filename} - {e}")
    
    if removed > 0:
        print(f"\nOK: {removed} eski model dosyasi temizlendi")

def main():
    """Ana eğitim fonksiyonu"""
    print("=" * 60)
    print("User Story-3: 3 Farklı ML Modeli Eğitimi")
    print("=" * 60)
    
    # Veri dosyası kontrolü
    data_file = '../data/combined_dataset.json'
    
    if not os.path.exists(data_file):
        print(f"\n✗ HATA: Veri dosyası bulunamadı: {data_file}")
        print("\nÇözüm:")
        print("  1. Veri toplama: python run_data_collection.py")
        print("  2. Veri temizleme: cd data_cleaning && python clean_data.py")
        return
    
    print(f"\nVeri dosyası bulundu: {data_file}")
    
    # Eski modelleri temizle
    print("\nEski modeller kontrol ediliyor...")
    clear_old_models()
    
    # Veri yükle
    try:
        texts, labels = load_data(data_file)
    except Exception as e:
        print(f"\n✗ Veri yükleme hatası: {e}")
        return
    
    # Veri gereksinimlerini kontrol et
    try:
        check_data_requirements(texts, labels)
    except ValueError as e:
        print(f"\n✗ {e}")
        return
    
    # Train-test split - %80 eğitim, %20 test
    try:
        X_train, X_test, y_train, y_test = train_test_split(
            texts, labels, test_size=0.2, random_state=42, stratify=labels
        )
    except ValueError as e:
        # Stratify başarısız olursa (çok az örnek varsa) stratify olmadan dene
        print(f"  UYARI: Stratify uyarisi: {e}")
        print("  Stratify olmadan train-test split yapiliyor...")
        X_train, X_test, y_train, y_test = train_test_split(
            texts, labels, test_size=0.2, random_state=42
        )
    
    print(f"\nVeri seti ayrilimi:")
    print(f"  Egitim: {len(X_train)} ornek (%{len(X_train)/len(texts)*100:.1f})")
    print(f"  Test: {len(X_test)} ornek (%{len(X_test)/len(texts)*100:.1f})")
    
    print(f"\nTrain set: {len(X_train)} örnek")
    print(f"Test set: {len(X_test)} örnek")
    
    # Özellik çıkarımı
    print("\nTF-IDF özellik çıkarımı yapılıyor...")
    X_train_vec, vectorizer = prepare_features(X_train, fit=True)
    X_test_vec, _ = prepare_features(X_test, vectorizer=vectorizer, fit=False)
    print(f"  Özellik sayısı: {X_train_vec.shape[1]}")
    
    # Modelleri eğit
    print("\n" + "=" * 60)
    print("MODEL EĞİTİMİ BAŞLIYOR")
    print("=" * 60)
    
    models_trained = []
    
    try:
        # 1. Naive Bayes
        print("\n[1/3] Naive Bayes modeli eğitiliyor...")
        nb_model, nb_metrics = train_naive_bayes(X_train_vec, y_train, X_test_vec, y_test)
        save_model(nb_model, vectorizer, 'naive_bayes', nb_metrics)
        models_trained.append(('Naive Bayes', nb_metrics['accuracy']))
        print("OK: Naive Bayes egitimi tamamlandi")
    except Exception as e:
        print(f"✗ Naive Bayes eğitim hatası: {e}")
        import traceback
        traceback.print_exc()
    
    try:
        # 2. Random Forest
        print("\n[2/3] Random Forest modeli eğitiliyor...")
        rf_model, rf_metrics = train_random_forest(X_train_vec, y_train, X_test_vec, y_test)
        save_model(rf_model, vectorizer, 'random_forest', rf_metrics)
        models_trained.append(('Random Forest', rf_metrics['accuracy']))
        print("OK: Random Forest egitimi tamamlandi")
    except Exception as e:
        print(f"✗ Random Forest eğitim hatası: {e}")
        import traceback
        traceback.print_exc()
    
    try:
        # 3. SVM
        print("\n[3/3] SVM modeli eğitiliyor...")
        svm_model, svm_metrics = train_svm(X_train_vec, y_train, X_test_vec, y_test)
        save_model(svm_model, vectorizer, 'svm', svm_metrics)
        models_trained.append(('SVM', svm_metrics['accuracy']))
        print("OK: SVM egitimi tamamlandi")
    except Exception as e:
        print(f"✗ SVM eğitim hatası: {e}")
        import traceback
        traceback.print_exc()
    
    # Özet
    print("\n" + "=" * 60)
    print("EĞİTİM ÖZETİ")
    print("=" * 60)
    
    if models_trained:
        print(f"\nOK: Basariyla egitilen modeller: {len(models_trained)}/3")
        for model_name, accuracy in models_trained:
            print(f"  {model_name}: {accuracy:.4f} accuracy")
        
        print(f"\nOK: Modeller 'backend/models/' dizinine kaydedildi")
        print("OK: Backend'i baslatmak icin: cd backend && py app.py")
    else:
        print("\nHATA: Hicbir model egitilemedi. Lutfen hatalari kontrol edin.")
    
    print("=" * 60)

if __name__ == '__main__':
    main()

