"""Basit model kontrol scripti"""
import os

print("=" * 60)
print("MODEL DURUMU KONTROLU")
print("=" * 60)

models_dir = 'backend/models'
models = ['naive_bayes_model.joblib', 'random_forest_model.joblib', 'svm_model.joblib', 'tfidf_vectorizer.joblib']

print(f"\nDizin: {models_dir}")
print(f"\nModel Dosyalari:")

found = 0
for model in models:
    path = os.path.join(models_dir, model)
    if os.path.exists(path):
        size = os.path.getsize(path) / (1024 * 1024)
        print(f"  [OK] {model} ({size:.2f} MB)")
        found += 1
    else:
        print(f"  [YOK] {model}")

print(f"\nSonuc: {found}/{len(models)} model dosyasi bulundu")

if found == 0:
    print("\nUYARI: Hic model egitilmemis!")
    print("Cozum: py run_model_training.py")
elif found < len(models):
    print(f"\nUYARI: Eksik modeller var ({len(models) - found} adet)")
    print("Cozum: py run_model_training.py")
else:
    print("\nOK: Tum modeller mevcut!")

print("=" * 60)

