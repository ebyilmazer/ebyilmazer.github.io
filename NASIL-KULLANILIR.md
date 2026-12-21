# Portfolyo sitesi – nasıl kullanılır

Bu klasörün tamamı senin siten. GitHub'a bu klasörü yüklüyorsun, gerisi otomatik.

## Klasördekiler

| Dosya / klasör | Ne işe yarar | Dokunacak mısın? |
|---|---|---|
| `works/` | Projelerin | **Evet**, burayı sen düzenliyorsun |
| `cv_enesbircanyilmazer.pdf` | View CV butonunun açtığı CV | CV değişince aynı adla değiştir (önce aşağıdaki "CV güncellemek" adımlarına bak) |
| `index.html` | Sitenin kendisi | Hayır |
| `works.js` | Proje listesi, otomatik oluşur | Hayır |
| `img/` | Avatar ve program logoları | Hayır |
| `tools/`, `.github/` | Otomatik güncelleme | Hayır |
| `favicon…`, `apple-touch-icon.png`, `share-image.jpg` | Sekme ikonu, paylaşım kartı | Hayır |

## Yeni proje eklemek

1. `works/` içinde yeni bir klasör aç. Adı: **numara + boşluk + proje adı**
   - `03 Couple Dance`
   - Numara, projenin sitedeki sırası. `01` en üstte görünür.
   - Sitede başlık olarak numaradan sonraki kısım yazar: "Couple Dance".
2. Görselleri klasöre koy. Her dosyanın adı **numarayla başlasın**: `1.jpg`, `2.jpg`…
   - Numara, görselin şeritteki sırası.
   - Numaradan sonrasını istediğin gibi yazabilirsin: `8 wireframe.jpg`, `9 clay.jpg`.
   - Önerilen sıra: en iyi görsel → video → diğer görseller → breakdown'lar en sonda.
3. Video eklemek için içine YouTube linkini yapıştırdığın bir `.txt` dosyası koy. Adı da sırasının numarası olsun: `2.txt`.
4. Klasöre bir `info.txt` koy:
   ```
   Characters, Environments, Props
   Taba Games
   ```
   - 1. satır: projede ne yaptığın, virgülle ayrılmış.
   - 2. satır: stüdyo.
   - 3. satır (sadece yatay görselli oyunlar için): `landscape`
5. Klasörü GitHub'a yükle. Bir iki dakika içinde site kendini günceller.

## Görsel ayarları

- **Format:** JPG (en iyisi) ya da PNG. PSD sitede görünmez.
- **Boyut:** dikeyde yaklaşık 1300px genişlik, yatayda yaklaşık 1920px genişlik.
- **Dosya boyutu:** her görsel 500 KB altı olsun. Photoshop: *File → Export → Export As → JPG, Quality 80*.
- Aynı projedeki görsellerin hepsi aynı yönde olsun (hepsi dikey ya da hepsi yatay).

## CV güncellemek

1. CV'yi Figma'da düzenle, PDF olarak dışa aktar.
2. PDF'i Claude'a gönder. Figma yazıları fontsuz çizim olarak kaydettiği için CV sitede yavaş açılır ve ATS'ler metni karışık okur. Claude yazıları gerçek fonta çevirip dosyayı küçültür, okuma sırasını düzeltir.
3. Çıkan dosyayı `cv_enesbircanyilmazer.pdf` adıyla bu klasöre koy (eskisinin üzerine) ve yükle.

Figma'dan çıkan PDF'i doğrudan koyarsan da site bozulmaz; CV sadece yavaş açılır.

## Sıra değiştirmek

- **Projelerin sırası:** klasör adındaki numarayı değiştir.
- **Görsellerin sırası:** dosya adındaki numarayı değiştir.

## Proje kaldırmak

Klasörü `works/` içinden sil ve yükle.

## Bir şey yanlış giderse

GitHub'da deponun **Actions** sekmesine gir. En son çalışmaya tıklayıp "Build project list" adımını aç. Orada `UYARI:` ile başlayan satırlar neyin eksik olduğunu Türkçe söyler. Örneğin: numarası olmayan dosya, info.txt'nin olmaması, linki okunamayan bir txt.

## Önemli

PSD'leri ve orijinal dosyaları bu klasöre koyma; GitHub'daki her şey herkese açık. Orijinallerini OneDrive ya da Google Drive gibi bir yerde ayrıca yedekle.
