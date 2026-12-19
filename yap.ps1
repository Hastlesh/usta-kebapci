# Usta Kebapçı — oyun dosyalarını eşitler ve Android derler (APK + AAB)
# Kullanım: powershell -ExecutionPolicy Bypass -File yap.ps1 [-deneme] [-kur]
#   Oyunun asıl kaynağı: ..\Kebapci (index.html, dil_en.js, gorseller\). Her derlemede paylasilan\oyun'a kopyalanır.
#   -deneme: yalnız deneme sürümü (Usta Kebapçı K); -kur ile USB'deki telefona kurulur
# Araçlar (JDK, Gradle, Android SDK) Memur Ol'un klasöründen kullanılır. iOS derlemesi bulut Mac'te (GitHub Actions).
param([switch]$deneme, [switch]$kur)
$ErrorActionPreference = 'Stop'
$K = $PSScriptRoot
$O = "$K\..\Kebapci"
$A = "$K\..\SartimTamam\android\arac"

# 1) oyun dosyaları (yalnız oyunun kullandığı dosyalar)
$hedef = "$K\paylasilan\oyun"
if (Test-Path $hedef) { Remove-Item $hedef -Recurse -Force }
New-Item -ItemType Directory -Force "$hedef\gorseller" | Out-Null
Copy-Item "$O\index.html", "$O\dil_en.js" $hedef
Copy-Item "$O\gorseller\*.png", "$O\gorseller\meta.js" "$hedef\gorseller"
Copy-Item "$O\fonts" $hedef -Recurse
"oyun: $((Get-ChildItem $hedef -Recurse -File).Count) dosya, $([math]::Round(((Get-ChildItem $hedef -Recurse -File | Measure-Object Length -Sum).Sum)/1MB,1)) MB"

# 2) Android
$env:JAVA_HOME = (Get-ChildItem "$A\jdk" -Directory)[0].FullName
$env:Path = "$env:JAVA_HOME\bin;$env:Path"
$env:ANDROID_HOME = "$A\sdk"
Set-Content "$K\local.properties" ("sdk.dir=" + ((Resolve-Path "$A\sdk").Path -replace '\\','\\')) -Encoding ascii
$ErrorActionPreference = 'Continue'
Push-Location $K
if ($deneme) { & "$A\gradle\gradle-8.13\bin\gradle.bat" --no-daemon -q :composeApp:assembleDebug }
else { & "$A\gradle\gradle-8.13\bin\gradle.bat" --no-daemon -q :composeApp:assembleRelease :composeApp:bundleRelease }
$kod = $LASTEXITCODE; Pop-Location
if ($kod) { throw "gradle hata: $kod" }
if ($deneme) {
  $apk = "$K\composeApp\build\outputs\apk\debug\composeApp-debug.apk"
  Copy-Item $apk "$K\UstaKebapci_deneme.apk" -Force; $apk = "$K\UstaKebapci_deneme.apk"
} else {
  Copy-Item "$K\composeApp\build\outputs\apk\release\composeApp-release.apk" "$K\UstaKebapci.apk" -Force
  Copy-Item "$K\composeApp\build\outputs\bundle\release\composeApp-release.aab" "$K\UstaKebapci.aab" -Force
  $apk = "$K\UstaKebapci.apk"
}
"APK: $apk ($([math]::Round((Get-Item $apk).Length/1MB,1)) MB)"
if ($kur) { & "$A\sdk\platform-tools\adb.exe" install -r $apk }

