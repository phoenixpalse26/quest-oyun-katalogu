#!/usr/bin/env python3
"""ucretsiz_oyunlar.json dosyasını denetler. Hata varsa 1 ile çıkar.

APK Yükleyici bu dosyayı gözlükte indirip gösterdiği için bozuk bir liste
uygulamada boş ekrana yol açar. Bu kontrol, hatalı bir güncellemenin
main dalına girmesini engeller.
"""
import json
import os
import re
import sys

IZINLI = (
    re.compile(r"^https://www\.meta\.com/experiences/\d+/$"),
    re.compile(r"^https://horizon\.meta\.com/world/\d+/$"),
)
KAPAK = re.compile(
    r"^https://shared\.akamai\.steamstatic\.com/store_item_assets/steam/apps/\d+/"
    r"([0-9a-f]{40}/)?(header|capsule_616x353|library_600x900)\.jpg(\?t=\d+)?$"
)
KAPAK_REPO = re.compile(
    r"^https://raw\.githubusercontent\.com/phoenixpalse26/quest-oyun-katalogu/main/kapaklar/[a-z0-9-]+\.jpg$"
)
TARIH = re.compile(r"^\d{4}-\d{2}-\d{2}$")
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def dogrula(yol):
    hatalar = []
    try:
        with open(yol, encoding="utf-8") as f:
            veri = json.load(f)
    except Exception as e:  # noqa: BLE001
        return [f"JSON okunamadı: {e}"]

    if veri.get("bicim") != 1:
        hatalar.append("'bicim' alanı 1 olmalı")
    if not TARIH.match(str(veri.get("kontrol", ""))):
        hatalar.append("'kontrol' YYYY-AA-GG biçiminde bir tarih olmalı")
    oyunlar = veri.get("oyunlar")
    if not isinstance(oyunlar, list) or not (5 <= len(oyunlar) <= 200):
        return hatalar + ["'oyunlar' 5 ile 200 arasında öğe içeren bir liste olmalı"]

    gorulen_ad, gorulen_url = set(), set()
    for i, o in enumerate(oyunlar):
        yer = f"oyunlar[{i}] ({o.get('ad', '?')})"
        for alan in ("ad", "tur", "aciklama", "url"):
            if not isinstance(o.get(alan), str) or not o[alan].strip():
                hatalar.append(f"{yer}: '{alan}' boş olamaz")
        url = o.get("url", "")
        if not any(p.match(url) for p in IZINLI):
            hatalar.append(f"{yer}: url yalnızca resmi Meta mağazası ya da Horizon sayfası olabilir: {url}")
        if "kapak" in o:
            k = str(o["kapak"])
            if KAPAK_REPO.match(k):
                dosya = k.rsplit("/", 1)[1]
                if not os.path.isfile(os.path.join(KOK, "kapaklar", dosya)):
                    hatalar.append(f"{yer}: kapaklar/{dosya} dosyası repoda yok")
            elif not KAPAK.match(k):
                hatalar.append(f"{yer}: kapak Steam'in görsel sunucusundan ya da bu reponun kapaklar/ klasöründen olmalı: {k}")
        puan = o.get("puan", 0)
        if not isinstance(puan, (int, float)) or not (0 <= puan <= 5):
            hatalar.append(f"{yer}: 'puan' 0-5 arasında olmalı")
        if "cok" in o and not isinstance(o["cok"], bool):
            hatalar.append(f"{yer}: 'cok' true/false olmalı")
        if len(o.get("aciklama", "")) > 300:
            hatalar.append(f"{yer}: açıklama 300 karakteri geçmemeli")
        ad = o.get("ad", "").casefold()
        if ad in gorulen_ad:
            hatalar.append(f"{yer}: aynı ad iki kez var")
        if url in gorulen_url:
            hatalar.append(f"{yer}: aynı url iki kez var")
        gorulen_ad.add(ad)
        gorulen_url.add(url)
    return hatalar


if __name__ == "__main__":
    yol = sys.argv[1] if len(sys.argv) > 1 else "ucretsiz_oyunlar.json"
    hatalar = dogrula(yol)
    for h in hatalar:
        print("HATA:", h)
    if hatalar:
        sys.exit(1)
    print(f"Tamam: {yol}")
