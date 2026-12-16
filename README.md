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
      "url": "https://www.meta.com/experiences/4979055762136823/"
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
| `url` | Yalnızca `https://www.meta.com/experiences/<id>/` ya da `https://horizon.meta.com/world/<id>/` |

Uygulama da `url` alanını aynı kurala göre denetler. Başka bir adres gelirse o oyunu göstermez.
