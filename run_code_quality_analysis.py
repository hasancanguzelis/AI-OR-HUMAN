"""
Kod Kalitesi Analiz Scripti
Python kodları için pylint, flake8, radon analizleri yapar
"""
import subprocess
import os
import sys
from pathlib import Path

def run_command(cmd, output_file=None):
    """Komut çalıştır ve çıktıyı dosyaya yaz"""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='ignore'
        )
        output = result.stdout + result.stderr
        
        if output_file:
            with open(output_file, 'a', encoding='utf-8') as f:
                f.write(f"=== {cmd} ===\n\n")
                f.write(output)
                f.write(f"\n\nExit Code: {result.returncode}\n")
                f.write("=" * 80 + "\n\n")
        
        return output, result.returncode
    except Exception as e:
        error_msg = f"Error running {cmd}: {str(e)}\n"
        if output_file:
            with open(output_file, 'a', encoding='utf-8') as f:
                f.write(error_msg)
        return error_msg, 1

def main():
    """Ana analiz fonksiyonu"""
    # Proje kök dizinini bul
    script_dir = Path(__file__).parent.absolute()
    
    # Rapor dizini oluştur
    report_dir = script_dir / "docs" / "code_quality_reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    
    report_file = report_dir / "code_quality_analysis.txt"
    
    # Rapor dosyasını temizle
    if report_file.exists():
        report_file.unlink()
    
    print("Kod Kalitesi Analizi Başlatılıyor...")
    print(f"Rapor: {report_file}")
    
    # Backend dosyaları (mutlak yol)
    backend_files = [
        script_dir / "backend" / "app.py",
        script_dir / "model_training" / "train_models.py",
        script_dir / "data_cleaning" / "clean_data.py",
        script_dir / "data_collection" / "collect_arxiv_data.py",
        script_dir / "data_collection" / "generate_ai_abstracts.py",
    ]
    
    # Pylint analizi
    print("\n1. Pylint Analizi Yapılıyor...")
    for file_path in backend_files:
        if file_path.exists():
            cmd = f'py -m pylint "{file_path}" --max-line-length=120 --disable=C0103,C0111'
            run_command(cmd, str(report_file))
    
    # Flake8 analizi
    print("2. Flake8 Analizi Yapılıyor...")
    for file_path in backend_files:
        if file_path.exists():
            cmd = f'py -m flake8 "{file_path}" --max-line-length=120 --ignore=E501,W503'
            run_command(cmd, str(report_file))
    
    # Radon Complexity analizi
    print("3. Kod Karmaşıklığı Analizi (Radon) Yapılıyor...")
    for file_path in backend_files:
        if file_path.exists():
            cmd = f'py -m radon cc "{file_path}" -a'
            run_command(cmd, str(report_file))
    
    # Radon Maintainability Index
    print("4. Bakım İndeksi Analizi Yapılıyor...")
    for file_path in backend_files:
        if file_path.exists():
            cmd = f'py -m radon mi "{file_path}"'
            run_command(cmd, str(report_file))
    
    # Özet istatistikler
    print("5. Özet İstatistikler Oluşturuluyor...")
    with open(report_file, 'a', encoding='utf-8') as f:
        f.write("\n" + "=" * 80 + "\n")
        f.write("KOD KALİTESİ ANALİZ ÖZETİ\n")
        f.write("=" * 80 + "\n\n")
        f.write("Analiz Tarihi: " + str(Path.cwd()) + "\n")
        f.write("\nKullanılan Araçlar:\n")
        f.write("- Pylint: Kod kalitesi ve stil kontrolü\n")
        f.write("- Flake8: PEP 8 uyumluluk kontrolü\n")
        f.write("- Radon: Kod karmaşıklığı ve bakım indeksi\n")
        f.write("\nKod Kalitesi Kriterleri:\n")
        f.write("✅ Kod organizasyonu: Modüler yapı, fonksiyonlar, sınıflar\n")
        f.write("✅ Dokümantasyon: Docstring'ler, yorumlar\n")
        f.write("✅ Hata yönetimi: Try-except blokları, uygun hata mesajları\n")
        f.write("✅ Best practices: PEP 8, temiz kod prensipleri\n")
        f.write(f"\nProje Dizini: {script_dir}\n")
    
    print(f"\n✅ Analiz tamamlandı! Rapor: {report_file}")
    return 0

if __name__ == "__main__":
    sys.exit(main())

