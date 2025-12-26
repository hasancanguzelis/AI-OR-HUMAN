# GitHub'a Yükleme Talimatları

## ✅ Tamamlanan Adımlar
- ✅ Git repository oluşturuldu
- ✅ Git kullanıcı bilgileri ayarlandı
- ✅ İlk commit yapıldı

## 📋 Yapılacaklar

### 1. GitHub'da Repository Oluşturun

1. https://github.com/hasancanguzelis adresine gidin
2. Sağ üstteki **"+"** butonuna tıklayın
3. **"New repository"** seçin
4. Repository adını girin: `human-or-ai-text-detection` (veya istediğiniz ad)
5. **Public** veya **Private** seçin
6. ⚠️ **"Initialize this repository with a README"** seçeneğini **İŞARETLEMEYİN**
7. **"Create repository"** butonuna tıklayın

### 2. Remote Repository Ekleyin

GitHub'da repository oluşturduktan sonra, aşağıdaki komutu Cursor terminalinde çalıştırın:

```bash
git remote add origin https://github.com/hasancanguzelis/REPO_ADI.git
```

**Örnek:** Repository adınız `human-or-ai-text-detection` ise:
```bash
git remote add origin https://github.com/hasancanguzelis/human-or-ai-text-detection.git
```

### 3. Branch'i Main Yapın ve Push Edin

```bash
git branch -M main
git push -u origin main
```

## 🎯 Alternatif: Cursor Source Control Panel

1. `Ctrl+Shift+G` ile Source Control panelini açın
2. Commit yaptıktan sonra **"Publish Branch"** butonuna tıklayın
3. GitHub'ı seçin ve repository oluşturun
4. Cursor otomatik olarak push edecek

## ⚠️ Notlar

- Eğer GitHub'da 2FA (İki Faktörlü Kimlik Doğrulama) aktifse, Personal Access Token kullanmanız gerekebilir
- Token oluşturmak için: GitHub Settings > Developer settings > Personal access tokens > Tokens (classic)
- Push yaparken şifre yerine token'ı kullanın

