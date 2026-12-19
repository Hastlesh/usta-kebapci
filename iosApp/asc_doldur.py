"""Usta Kebapçı — App Store Connect kaydını API ile doldurur (tarayıcı gerekmez). Tekrar çalıştırılabilir.
Çalıştır: python iosApp\\asc_doldur.py [--ekran] [--gonder]
Uygulama kaydı (New App) API ile AÇILAMAZ; kullanıcı web'den açar, bu betik paket kimliğinden bulur.
Fiyat: ücretsiz, reklamsız, uygulama içi satın alma yok. App Privacy: Data Not Collected (web'de/iris ile).
"""
import argparse, glob, os, sys
sys.path.insert(0, r"C:\Users\GAMEPOWER\Desktop\Uygulamalar")
sys.stdout.reconfigure(encoding="utf-8")
import asc

PAKET = "com.celikgames.ustakebapci"
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GIZLILIK = "https://hastlesh.github.io/usta-kebapci/gizlilik.html"
DESTEK = "https://hastlesh.github.io/usta-kebapci/gizlilik.html"

TR = {
    "ad": "Usta Kebapçı: Közde Kebap",
    "alt": "Mangal başında dükkân işlet",
    "anahtar": "kebap,mangal,restoran,yemek,aşçı,lahmacun,pide,dürüm,işletme,zaman,müşteri,şef,mutfak",
    "tanitim": ("Közü yak, şişleri çevir, dürümleri dür! Mahallenin en sevilen kebapçısı ol: "
                "elemanlarını al, fırını kur, dükkânını büyüt."),
    "aciklama": """Közün başına geç, ustalığını göster!

Usta Kebapçı'da mahalle kebapçısını sen işletiyorsun. Siparişler fişlerle gelir; Adana'yı, tavuk şişi, kanadı ve köfteyi mangala koyar, tam kıvamında alır, lavaşa sarar ya da tabağa dizer, müşteriye yetiştirirsin. Geç kalırsan müşteri sinirlenir, şişi yakarsan zarar edersin!

ÖNE ÇIKANLAR
• Gerçekçi 3B çizimlerle mangal, tezgâh, taş fırın ve salon
• Adana, tavuk şiş, kanat, köfte, dürüm, lahmacun, pide, ayran, çay ve şalgam
• Kendi aralarında muhabbet eden, bekledikçe söylenen müşteriler
• Para ödemek istemeyen "divalar" ve oklava ile çizgi film usulü hesap sorma
• Garson, temizlikçi, çırak, usta yardımcısı, pideci ve kurye işe al
• Dükkânını geliştir: geniş mangal, meşe kömürü, klima, ışıklı tabela ve daha fazlası
• Dükkân puanı ve müşteri yorumları: kötü yorum alırsan müşteri azalır, dikkat et!
• Şubeler aç, rozetler topla, günlük görevleri tamamla
• Sınırsız gün, üç zorluk seviyesi
• İnternet gerekmez, üyelik yok, kayıt telefonunda

Afiyet olsun, usta!""",
}
EN = {
    "ad": "Usta Kebapçı: Kebab Chef",
    "alt": "Run a grill house in Istanbul",
    "anahtar": "kebab,grill,restaurant,cooking,chef,kitchen,time management,food,lahmacun,pide,shop,diner",
    "tanitim": ("Fire up the coals, turn the skewers, roll the wraps! Become the neighbourhood's favourite "
                "kebab house: hire staff, build a stone oven and grow your shop."),
    "aciklama": """Step up to the grill and show your skills!

In Usta Kebapçı you run a neighbourhood kebab house. Orders arrive on tickets: put Adana, chicken, wings and köfte on the coals, take them off at the perfect moment, wrap them in lavash or plate them up, and serve before your customers lose patience. Burn a skewer and you lose money!

HIGHLIGHTS
• Realistic 3D-rendered grill, counter, stone oven and dining hall
• Adana kebab, chicken shish, wings, köfte, wraps, lahmacun, pide, ayran, tea and şalgam
• Customers who chat with each other and grumble when they wait
• "Divas" who refuse to pay, and a cartoon rolling-pin bonk to settle the bill
• Hire waiters, cleaners, apprentices, an assistant chef, a pide baker and a courier
• Upgrade your shop: bigger grill, oak charcoal, air conditioning, neon sign and more
• Shop rating and reviews: bad reviews scare customers away!
• Open branches, collect badges, complete daily tasks
• Endless days, three difficulty levels
• No internet needed, no account, progress stays on your device

The game can be played in Turkish or English (Settings > Language).""",
}

NOT = """Usta Kebapçı is an original offline time-management game made by us; all artwork was created by us in Blender.

HOW TO PLAY
- Tap "Yeni oyun" (New game). A tutorial arrow shows each step on the first order.
- Tap a skewer tray to put it on the grill; when its ring turns green, tap it to place it on a cutting board; add sides (onion, tomato, pepper); tap the board to roll a wrap; tap the waiting customer to serve.
- Between days you can buy upgrades, hire staff and open branches with in-game money (no real money).
- Settings > Dil / Language switches between Turkish and English.

NOTES
- No login, no network access, no ads, no analytics, no in-app purchases. Progress is stored only on the device.
- "Diva" customers sometimes refuse to pay; the player can tap a rolling pin or a soot bomb. This is cartoon slapstick: nobody is hurt, the customer just gets dizzy or sooty and pays. Some customers use mild slang ("lan") in Turkish dialogue. Age rating set to 12+ accordingly."""

YAS = {"advertising": False, "alcoholTobaccoOrDrugUseOrReferences": "NONE", "contests": "NONE",
       "datingAndRelationships": False, "gambling": False, "gamblingSimulated": "NONE", "gunsOrOtherWeapons": "NONE",
       "healthOrWellnessTopics": False, "lootBox": False, "medicalOrTreatmentInformation": "NONE",
       "messagingAndChat": False, "parentalControls": False, "profanityOrCrudeHumor": "INFREQUENT_OR_MILD",
       "ageAssurance": False, "sexualContentGraphicAndNudity": "NONE", "sexualContentOrNudity": "NONE",
       "sharedLocation": False, "socialMedia": False, "socialMediaAgeRestricted": False, "horrorOrFearThemes": "NONE",
       "matureOrSuggestiveThemes": "NONE", "unrestrictedWebAccess": False, "userGeneratedContent": False,
       "violenceCartoonOrFantasy": "INFREQUENT_OR_MILD", "violenceRealisticProlongedGraphicOrSadistic": "NONE",
       "violenceRealistic": "NONE"}


def adim(ad, f):
    try:
        f(); print("TAMAM ", ad)
    except Exception as e:
        print("HATA  ", ad, str(e)[:600])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ekran", action="store_true", help="magaza/ekran_tr ve ekran_en görüntülerini yükle")
    p.add_argument("--gonder", action="store_true", help="Apple incelemesine gönder (KULLANICI ONAYIYLA)")
    o = p.parse_args()
    for d in (TR, EN):
        assert len(d["ad"]) <= 30 and len(d["alt"]) <= 30 and len(d["anahtar"]) <= 100 and len(d["tanitim"]) <= 170, d["ad"]
        assert "ücretsiz" not in (d["ad"] + d["alt"] + d["tanitim"]).lower() and "free" not in (d["ad"] + d["alt"] + d["tanitim"]).lower()
    a = asc.Asc()

    apps = a.get(f"/v1/apps?filter[bundleId]={PAKET}")["data"]
    if not apps:
        sys.exit("App Store Connect'te uygulama kaydı yok: web'den New App ile aç (paket " + PAKET + ").")
    APP = apps[0]["id"]
    print("uygulama", APP, apps[0]["attributes"]["name"])

    info = next(i for i in a.get(f"/v1/apps/{APP}/appInfos")["data"]
                if i["attributes"].get("appStoreState") not in ("READY_FOR_SALE", "REPLACED_WITH_NEW_INFO"))["id"]
    ver = next(v for v in a.get(f"/v1/apps/{APP}/appStoreVersions")["data"]
               if v["attributes"]["appStoreState"] in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED"))
    vid = ver["id"]

    if o.gonder:
        acik = a.get(f"/v1/reviewSubmissions?filter[app]={APP}&filter[state]=READY_FOR_REVIEW")["data"]
        rs = acik[0]["id"] if acik else a.post("reviewSubmissions", {"platform": "IOS"}, {"app": {"data": {"type": "apps", "id": APP}}})["data"]["id"]
        if not a.get(f"/v1/reviewSubmissions/{rs}/items")["data"]:
            a.post("reviewSubmissionItems", None, {"reviewSubmission": {"data": {"type": "reviewSubmissions", "id": rs}},
                                                   "appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}})
        print("gönderim:", a.patch("reviewSubmissions", rs, {"submitted": True})["data"]["attributes"])
        print("durum:", a.get(f"/v1/appStoreVersions/{vid}")["data"]["attributes"]["appStoreState"])
        return

    # Yerelleştirmeler: tr (ana) + en-US
    def iloc_al(dil):
        L = a.get(f"/v1/appInfos/{info}/appInfoLocalizations")["data"]
        x = next((l for l in L if l["attributes"]["locale"] == dil), None)
        if x: return x["id"]
        return a.post("appInfoLocalizations", {"locale": dil, "name": EN["ad"] if dil.startswith("en") else TR["ad"]},
                      {"appInfo": {"data": {"type": "appInfos", "id": info}}})["data"]["id"]

    def vloc_al(dil):
        L = a.get(f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations")["data"]
        x = next((l for l in L if l["attributes"]["locale"] == dil), None)
        if x: return x["id"]
        return a.post("appStoreVersionLocalizations", {"locale": dil},
                      {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}})["data"]["id"]

    vlocs = {}
    for dil, d in (("tr", TR), ("en-US", EN)):
        def ad_bilgisi(dil=dil, d=d):
            a.patch("appInfoLocalizations", iloc_al(dil), {"name": d["ad"], "subtitle": d["alt"], "privacyPolicyUrl": GIZLILIK})
        adim(f"[{dil}] ad, alt başlık, gizlilik URL", ad_bilgisi)

        def metin(dil=dil, d=d):
            vlocs[dil] = vloc_al(dil)
            a.patch("appStoreVersionLocalizations", vlocs[dil], {
                "description": d["aciklama"], "keywords": d["anahtar"], "promotionalText": d["tanitim"],
                "supportUrl": DESTEK, "marketingUrl": "https://hastlesh.github.io/usta-kebapci/"})
        adim(f"[{dil}] sürüm metinleri", metin)

    adim("kategori Oyun: Simülasyon / Gündelik", lambda: a.patch("appInfos", info, iliski={
        "primaryCategory": {"data": {"type": "appCategories", "id": "GAMES"}},
        "primarySubcategoryOne": {"data": {"type": "appCategories", "id": "GAMES_SIMULATION"}},
        "primarySubcategoryTwo": {"data": {"type": "appCategories", "id": "GAMES_CASUAL"}}}))
    adim("yaş derecelendirmesi (hafif çizgi film şiddeti + hafif argo)", lambda: a.patch("ageRatingDeclarations", info, YAS))
    adim("içerik hakları (üçüncü taraf içerik yok)", lambda: a.patch("apps", APP,
         {"contentRightsDeclaration": "DOES_NOT_USE_THIRD_PARTY_CONTENT"}))

    def fiyat():
        try:
            if a.istek("GET", f"/v1/appPriceSchedules/{APP}/manualPrices", sessiz=True).get("data"): return
        except RuntimeError:
            pass
        pp = a.get(f"/v1/apps/{APP}/appPricePoints?filter[territory]=TUR&limit=1")["data"][0]
        assert float(pp["attributes"]["customerPrice"]) == 0, pp
        g = "${f}"
        a.istek("POST", "/v1/appPriceSchedules", {"data": {"type": "appPriceSchedules", "relationships": {
            "app": {"data": {"type": "apps", "id": APP}},
            "baseTerritory": {"data": {"type": "territories", "id": "TUR"}},
            "manualPrices": {"data": [{"type": "appPrices", "id": g}]}}},
            "included": [{"type": "appPrices", "id": g, "attributes": {"startDate": None},
                          "relationships": {"appPricePoint": {"data": {"type": "appPricePoints", "id": pp["id"]}}}}]})
    adim("fiyat: ücretsiz", fiyat)

    def bolge():  # tüm ülkeler (oyun Türkçe + İngilizce)
        try:
            a.istek("GET", f"/v1/apps/{APP}/appAvailabilityV2", sessiz=True); return
        except RuntimeError:
            pass
        ulkeler = [t["id"] for t in a.get("/v1/territories?limit=200")["data"]]
        a.istek("POST", "/v2/appAvailabilities", {"data": {"type": "appAvailabilities",
            "attributes": {"availableInNewTerritories": True}, "relationships": {
                "app": {"data": {"type": "apps", "id": APP}},
                "territoryAvailabilities": {"data": [{"type": "territoryAvailabilities", "id": "${%s}" % u} for u in ulkeler]}}},
            "included": [{"type": "territoryAvailabilities", "id": "${%s}" % u, "attributes": {"available": True},
                          "relationships": {"territory": {"data": {"type": "territories", "id": u}}}} for u in ulkeler]})
    adim("satış bölgesi: tüm ülkeler", bolge)

    def surum():
        yapilar = a.get(f"/v1/builds?filter[app]={APP}&filter[processingState]=VALID&sort=-uploadedDate&limit=1")["data"]
        a.patch("appStoreVersions", vid, {"copyright": "2026 Celik Games", "releaseType": "AFTER_APPROVAL"},
                {"build": {"data": {"type": "builds", "id": yapilar[0]["id"]}}} if yapilar else None)
        print("       yapı:", yapilar[0]["attributes"]["version"] if yapilar else "henüz yok (TestFlight'tan sonra tekrar çalıştır)")
    adim("telif + yapı seçimi", surum)

    def inceleme():
        nit = {"contactFirstName": "Hasan", "contactLastName": "Çelik", "contactPhone": "+905534311699",
               "contactEmail": "celikgames.studio@gmail.com", "demoAccountRequired": False, "notes": NOT}
        d = a.get(f"/v1/appStoreVersions/{vid}/appStoreReviewDetail").get("data")
        if d: a.patch("appStoreReviewDetails", d["id"], nit)
        else: a.post("appStoreReviewDetails", nit, {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}})
    adim("inceleme iletişimi + notu", inceleme)

    if o.ekran:
        for dil, klasor in (("tr", "ekran_tr"), ("en-US", "ekran_en")):
            def ekran(dil=dil, klasor=klasor):
                dosyalar = sorted(glob.glob(os.path.join(KOK, "magaza", klasor, "*.png")))
                if not dosyalar: print("       atlandı (görüntü yok)", klasor); return
                vl = vlocs.get(dil) or vloc_al(dil)
                setler = a.get(f"/v1/appStoreVersionLocalizations/{vl}/appScreenshotSets")["data"]
                s = next((x for x in setler if x["attributes"]["screenshotDisplayType"] == "APP_IPHONE_67"), None)
                if s:
                    for e in a.get(f"/v1/appScreenshotSets/{s['id']}/appScreenshots")["data"]:
                        a.istek("DELETE", f"/v1/appScreenshots/{e['id']}")
                else:
                    s = a.post("appScreenshotSets", {"screenshotDisplayType": "APP_IPHONE_67"},
                               {"appStoreVersionLocalization": {"data": {"type": "appStoreVersionLocalizations", "id": vl}}})["data"]
                for f in dosyalar:
                    a.dosya_yukle("appScreenshots", "appScreenshotSet", "appScreenshotSets", s["id"], f)
                    print("       yüklendi", klasor, os.path.basename(f))
            adim(f"[{dil}] ekran görüntüleri (6,9\")", ekran)


if __name__ == "__main__":
    main()
