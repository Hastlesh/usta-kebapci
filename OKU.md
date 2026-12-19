# Usta Kebapçı — mağaza uygulaması (Celik Games)

**Paket:** com.celikgames.ustakebapci · **Sürüm:** 1.0 · Kotlin Multiplatform (Android + iPhone)

## Yapı
- Oyunun asıl kaynağı: `..\Kebapci` (index.html, dil_en.js, gorseller\, fonts\). Blender çizimleri `..\Kebapci\blender`.
- `yap.ps1` oyunu `paylasilan\oyun`a kopyalar ve Android derler. **iPhone derlemesinden önce de yap.ps1 çalıştır** (depoya giden oyun dosyaları güncellensin).
- Kotlin:
  - `composeApp/src/commonMain/.../Oyun.kt`: ortak ayarlar (klasör, mola JS, başlangıç JS).
  - `androidMain/MainActivity.kt`: tam ekran WebView + WebViewAssetLoader. İnternet izni yok.
  - `iosMain/OyunEkrani.kt`: `OyunViewController()`, WKWebView, paketteki `oyun/` klasörü, arka plana geçince mola.
- iOS: `iosApp/project.yml` (xcodegen). Oyun klasörü pakete "folder" olarak kopyalanır. Yalnız yatay, durum çubuğu gizli, iPhone.
- Uygulamada `window.KEBAP_UYGULAMA` tanımlı: tarayıcı denemesindeki sahte "Reklam izle" düğmesi gizlenir.
- Yazı tipleri yerel (fonts/, SIL OFL). Dışarıya hiçbir istek gitmez → App Privacy: Data Not Collected.

## Derleme
- Android deneme: `powershell -ExecutionPolicy Bypass -File yap.ps1 -deneme`
- Android yayın (AAB): `yap.ps1`. `imza\imza.jks` + `imza\imza_sifre.txt` gerekir (henüz YOK).
- iPhone: GitHub Actions `ios.yml` (simülatör derlemesi + açılış görüntüsü), `testflight.yml` (elle; ASC_* ve IOS_DIST_* gizlileri gerekir).

## Mağaza
- Metinler, yaş, kategori, inceleme notu: `magaza\metinler.md`
- Ekran görüntüleri (iPhone 6,9" yatay 2796×1290): `magaza\ekran_tr\`
- İkon: `iosApp\Sources\Assets.xcassets\AppIcon.appiconset\ikon-1024.png` (opak, köşesiz)
- Gizlilik sayfası: `docs\gizlilik.html` (GitHub Pages)

## Bekleyen (kullanıcı onayı gerekir)
1. GitHub deposu Hastlesh/usta-kebapci (herkese açık; bulut Mac ücretsiz) + Pages (gizlilik).
2. Apple: Bundle ID com.celikgames.ustakebapci + App Store Connect kaydı (asc.py ile).
3. Depo gizlileri: ASC_KEY_ID/ASC_ISSUER_ID/ASC_KEY_P8 (apple_anahtar_ekle.ps1) + IOS_DIST_P12/_SIFRE/_CERT_ID (apple_sertifika_kur.py; 3 sertifika sınırı dolu).
4. TestFlight → metinler/ekran görüntüleri → magaza-on-kontrol → incelemeye gönder.
5. Sonra: AdMob ödüllü reklam ("kasayı 2 katına çıkar") + ATT; Play Console.
