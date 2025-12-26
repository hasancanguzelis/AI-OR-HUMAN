# GitHub'a Yükleme Talimatları

## 1. Git Kullanıcı Bilgilerini Ayarlayın

```bash
git config --global user.name "GitHub Kullanıcı Adınız"
git config --global user.email "github-email@example.com"
```

## 2. Dosyaları Commit Edin

```bash
git add .
git commit -m "Initial commit: Human or AI Text Detection Project"
```

## 3. GitHub'da Yeni Repository Oluşturun

1. GitHub.com'a giriş yapın
2. Sağ üst köşedeki "+" butonuna tıklayın
3. "New repository" seçin
4. Repository adını girin (örn: `human-or-ai-text-detection`)
5. Public veya Private seçin
6. **"Initialize this repository with a README" seçeneğini işaretlemeyin** (zaten README var)
7. "Create repository" butonuna tıklayın

## 4. Local Repository'yi GitHub'a Bağlayın

GitHub'da oluşturduğunuz repository'nin URL'sini kullanın:

```bash
git remote add origin https://github.com/KULLANICI_ADINIZ/REPO_ADI.git
```

Örnek:
```bash
git remote add origin https://github.com/hasan/human-or-ai-text-detection.git
```

## 5. Dosyaları GitHub'a Yükleyin

```bash
git branch -M main
git push -u origin main
```

## Notlar

- Eğer GitHub'da iki faktörlü kimlik doğrulama (2FA) aktifse, Personal Access Token kullanmanız gerekebilir
- Token oluşturmak için: GitHub Settings > Developer settings > Personal access tokens > Tokens (classic)
- Token ile push yaparken şifre yerine token'ı kullanın

## Silinen Dosyalar

SonarQube ile ilgili aşağıdaki dosyalar silindi:
- `generate_sonarqube_report.py`
- `docs/code_quality_reports/sonarqube_dashboard.html`

Bu dosyalar `.gitignore` dosyasına da eklendi, böylece gelecekte yanlışlıkla commit edilmeyecek.

