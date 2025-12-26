"""
Eğitilmiş modelleri kontrol etme scripti
User Story-3: Model Eğitimi kontrolü
"""
import os
import json

def check_trained_models():
    """Eğitilmiş modelleri kontrol et"""
    print("=" * 60)
    print("Eğitilmiş Modeller Kontrolü")
    print("User Story-3: 3 Farklı ML Modeli")
    print("=" * 60)
    
    models_dir = 'backend/models'
    
    required_models = [
        'naive_bayes_model.joblib',
        'random_forest_model.joblib',
        'svm_model.joblib',
        'tfidf_vectorizer.joblib'
    ]
    
    required_metrics = [
        'naive_bayes_metrics.json',
        'random_forest_metrics.json',
        'svm_metrics.json'
    ]
    
    print(f"\nKontrol edilen dizin: {models_dir}")
    
    # Model dosyalarını kontrol et
    print("\n[1] Model Dosyaları:")
    models_found = []
    for model_file in required_models:
        model_path = os.path.join(models_dir, model_file)
        if os.path.exists(model_path):
            size = os.path.getsize(model_path) / (1024 * 1024)  # MB
            models_found.append(model_file)
            print(f"  ✓ {model_file} ({size:.2f} MB)")
        else:
            print(f"  ✗ {model_file} - BULUNAMADI")
    
    # Metrik dosyalarını kontrol et
    print("\n[2] Metrik Dosyaları:")
    metrics_found = []
    for metrics_file in required_metrics:
        metrics_path = os.path.join(models_dir, metrics_file)
        if os.path.exists(metrics_path):
            try:
                with open(metrics_path, 'r') as f:
                    metrics = json.load(f)
                metrics_found.append(metrics_file)
                model_name = metrics_file.replace('_metrics.json', '').replace('_', ' ').title()
                accuracy = metrics.get('accuracy', 0)
                print(f"  ✓ {metrics_file}")
                print(f"    {model_name} - Accuracy: {accuracy:.4f}")
            except Exception as e:
                print(f"  ⚠ {metrics_file} - Okunamadı: {e}")
        else:
            print(f"  ✗ {metrics_file} - BULUNAMADI")
    
    # Sonuç
    print("\n" + "=" * 60)
    print("SONUÇ")
    print("=" * 60)
    
    total_required = len(required_models) + len(required_metrics)
    total_found = len(models_found) + len(metrics_found)
    
    if total_found == total_required:
        print(f"\n✓ TÜM MODELLER EĞİTİLMİŞ!")
        print(f"  Model dosyaları: {len(models_found)}/{len(required_models)}")
        print(f"  Metrik dosyaları: {len(metrics_found)}/{len(required_metrics)}")
        print("\n✓ User Story-3 gereksinimi karşılandı!")
        print("✓ Backend kullanıma hazır: cd backend && python app.py")
    else:
        print(f"\n✗ EKSİK MODELLER VAR!")
        print(f"  Bulunan: {total_found}/{total_required}")
        print("\nÇözüm:")
        print("  Model eğitimi: python run_model_training.py")
        print("  Veya: cd model_training && python train_models.py")
    
    # Model detayları
    if metrics_found:
        print("\n" + "=" * 60)
        print("MODEL PERFORMANSLARI")
        print("=" * 60)
        
        for metrics_file in required_metrics:
            metrics_path = os.path.join(models_dir, metrics_file)
            if os.path.exists(metrics_path):
                try:
                    with open(metrics_path, 'r') as f:
                        metrics = json.load(f)
                    
                    model_name = metrics_file.replace('_metrics.json', '').replace('_', ' ').title()
                    print(f"\n{model_name}:")
                    print(f"  Accuracy:  {metrics.get('accuracy', 0):.4f}")
                    print(f"  Precision: {metrics.get('precision', 0):.4f}")
                    print(f"  Recall:    {metrics.get('recall', 0):.4f}")
                    print(f"  F1-Score:  {metrics.get('f1', 0):.4f}")
                except:
                    pass
    
    print("=" * 60)
    
    return {
        'models_found': len(models_found),
        'metrics_found': len(metrics_found),
        'total_required': total_required,
        'all_trained': total_found == total_required
    }

if __name__ == '__main__':
    check_trained_models()

