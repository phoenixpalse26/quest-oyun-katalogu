# Quest Ücretsiz Oyun Kataloğu

[APK Yükleyici](https://github.com/phoenixpalse26/quest-apk-yukleyici) uygulamasının "Ücretsiz Oyunlar" sekmesi bu listeyi gösterir. Uygulama her açılışta `ucretsiz_oyunlar.json` dosyasını indirir. İnternet yoksa en son indirdiği listeyi, o da yoksa içindeki yedek listeyi kullanır.

Listede yalnızca **resmi Meta mağazasında ücretsiz** olan oyunlar ve uygulamalar durur. Her kayıt oyunun resmi mağaza sayfasına bağlanır. Bu repo hiçbir oyun dosyası barındırmaz.

## Güncelleme

Liste her gün bir kez otomatik güncellenir: zamanlanmış bir Claude Code görevi web aramasıyla yeni ücretsiz oyunları ekler, ücretli olanları ya da kapananları çıkarır ve `kontrol` tarihini yeniler. Her değişiklikten sonra GitHub Actions `araclar/dogrula.py` ile dosyayı denetler.

Elle düzenlemek de serbest. Push etmeden önce yerelde denetle:

```
python3 araclar/dogrula.py ucretsiz_oyunlar.json
```

## Biçim

```json
{
  "bicim": 1,
  "kontrol": "2026-12-16",
  "oyunlar": [
    {
      "ad": "Gorilla Tag",
      "tur": "Hareket",
      "puan": 4.4,
      "cok": true,
      "aciklama": "Kısa Türkçe açıklama (en fazla 300 karakter).",
      "not": "İsteğe bağlı uyarı",
      "url": "https://www.meta.com/experiences/4979055762136823/",
      "kapak": "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1533390/header.jpg"
    }
  ]
}
```

| Alan | Açıklama |
|---|---|
| `ad` | Oyunun adı (benzersiz) |
| `tur` | Uygulamadaki filtre düğmesi: Nişancı, Hareket, Sosyal… |
| `puan` | Mağaza puanı (0–5). Bilinmiyorsa 0, uygulama göstermez |
| `cok` | Çok oyunculu mu |
| `aciklama` | Kısa Türkçe açıklama |
| `not` | İsteğe bağlı uyarı (kapanma söylentisi, güvenlik vb.) |
| `kapak` | İsteğe bağlı kapak resmi. Yalnızca oyunun Steam sayfasındaki resmi görsel (`https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/<id>/…/header.jpg`). Steam'de olmayan oyunlar için resim bu reponun `kapaklar/` klasörüne konur (616×353 JPEG) ve adresi `https://raw.githubusercontent.com/phoenixpalse26/quest-oyun-katalogu/main/kapaklar/<ad>.jpg` olur. Resim değişirse dosya adı da değişmeli, yoksa uygulama eski resmi önbellekten göstermeye devam eder. Kapak yoksa uygulama baş harfleri gösterir |
| `url` | Yalnızca `https://www.meta.com/experiences/<id>/` ya da `https://horizon.meta.com/world/<id>/` |

Uygulama da `url` ve `kapak` alanlarını aynı kurala göre denetler. Başka bir `url` gelirse o oyunu, başka bir `kapak` gelirse resmi göstermez.

## Quest Kitaplık kısayolu

`kisayol/` klasöründeki sayfa, Quest'te Meta Tarayıcı ile açılıp Kitaplık'a kısayol olarak eklenmek için var: APK Yükleyici'yi "Bilinmeyen kaynaklar"a girmeden açar. Sayfa GitHub Pages ile `https://phoenixpalse26.github.io/quest-oyun-katalogu/kisayol/` adresinde yayınlanır (Ayarlar → Pages → Branch: `main`, klasör: `/ (root)`). Düğmeler `apkyukleyici://ac/katalog` ve `apkyukleyici://ac/apklar` adreslerini açar; bunları APK Yükleyici 0.6 ve sonrası tanır.
