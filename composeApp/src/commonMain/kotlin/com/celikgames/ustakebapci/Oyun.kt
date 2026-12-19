package com.celikgames.ustakebapci

/** İki platformun ortak oyun ayarları */
object Oyun {
    /** Oyun dosyalarının paket içindeki klasörü (Android: assets/oyun, iOS: uygulama paketinde oyun/) */
    const val KLASOR = "oyun"
    const val SAYFA = "index.html"
    /** Uygulama arka plana geçince oyunu mola ekranına alır */
    const val DURAKLAT_JS = "window.oyunDuraklat&&oyunDuraklat()"
    /** Sayfa yüklenmeden önce çalışır: oyun, mağaza uygulamasında olduğunu bilir (tarayıcıdaki sahte reklam düğmesi kapanır) */
    fun baslangicJs(platform: String) = "window.KEBAP_UYGULAMA='$platform';"
}
