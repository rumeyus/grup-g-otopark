# 7. Hata Raporları ve Değerlendirme

## 7.1 Hata raporları

<!-- Bulduğunuz her hata için aşağıdaki şablonu (yönerge Ek A) KOPYALAYARAK çoğaltın: H-01, H-02, … Her rapor, başka birinin hatayı tekrar üretebileceği kadar açık olmalı ve gereksinime göre beklenen sonuç ile gerçekleşen sonucu içermelidir. Kanıtları kanitlar/ klasörüne koyup dosya adıyla atıf yapın. -->

Bütün hatalar `tests/test_otopark.py` çalıştırılarak bulunmuştur (Onur Uzun, 08.12.2026). Ortak test ortamı: `sistemler/otopark.py`, Python 3.12.10, pytest 9.2.0, Windows. Kanıt dosyası: `kanitlar/pytest_TD-01_TD-63_cikti.txt`. Her raporda beklenen sonuç gereksinimden alınmıştır; koddaki olası yer yalnızca bilgi amaçlı verilmiştir.

### H-01

| Alan | İçerik |
|---|---|
| Kimlik | H-01 |
| Başlık | Tam 22:00'de (1320. dakika) giren müşteriye gece tarifesi uygulanmıyor |
| Tarih ve raporlayan | 08.12.2026 (bulunma), Murat Can Akyol (rapor) |
| Test nesnesi ve ortam | `sistemler/otopark.py`, Python 3.12.10, Windows |
| İlgili gereksinim ve test durumu | G4; TD-06 (TK-13) |
| Tekrar üretme adımları | `otopark_ucreti(1320, 1400, False)` çağrılır (giriş 22:00, süre 80 dakika, abone değil). |
| Beklenen sonuç | 60 TL. G4'e göre giriş 22:00 "veya sonrası" ise ve süre 15 dakikadan uzunsa sabit gece tarifesi uygulanır; 1320 sınıra dahildir. |
| Gerçekleşen sonuç | 80 TL döndü (gündüz kademesi uygulandı). Bir dakika sonrası (TD-07, giriş 1321) doğru sonucu (60 TL) veriyor; hata yalnızca sınırın kendisinde. Koddaki olası yer: satır 26, `>=` yerine `>` kullanılmış. |
| Önem derecesi (severity) | Orta. Yanlış ücret hesaplanıyor, ama yalnızca tam 22:00'de giren araçları etkiliyor. |
| Öncelik (priority) | Yüksek. Yüksek riskli R-02 alanında; ayrıca TD-62'de H-05'i gizleyerek başka bir hatanın görünmesini engelliyor. |
| Hatayı bulan teknik | 2 değerli BVA, 3 değerli BVA, Karar Tablosu 1 (KT1-B), denklik payı DP-03 |
| Kanıt | `kanitlar/pytest_TD-01_TD-63_cikti.txt`: `assert 80 == 60`, `where 80 = otopark_ucreti(1320, 1400, False)` |

### H-02

| Alan | İçerik |
|---|---|
| Kimlik | H-02 |
| Başlık | Giriş ve çıkış zamanı eşitken 0 TL yerine ValueError fırlatılıyor |
| Tarih ve raporlayan | 08.12.2026 (bulunma), Murat Can Akyol (rapor) |
| Test nesnesi ve ortam | `sistemler/otopark.py`, Python 3.12.10, Windows |
| İlgili gereksinim ve test durumu | G1, G3, varsayım B-03; TD-09, TD-12, TD-18 (TK-03) |
| Tekrar üretme adımları | `otopark_ucreti(600, 600, False)` çağrılır. Aynı sonuç `(0, 0, False)` ve `(1439, 1439, False)` ile de alınır. |
| Beklenen sonuç | 0 TL. G1 yalnızca çıkışın girişten **önce** olmasını yasaklar; eşitlik bu yasağın dışındadır (B-03). Süre 0 dakikadır ve G3 gereği 15 dakika veya daha kısa süreden ücret alınmaz. |
| Gerçekleşen sonuç | `ValueError: Çıkış girişten önce olamaz` fırlatıldı. Hata aralığın başında (0), ortasında (600) ve sonunda (1439) aynı. Koddaki olası yer: satır 18, `<` yerine `<=` kullanılmış. |
| Önem derecesi (severity) | Orta. Geçerli bir işlem reddediliyor ve ücret hesaplanamıyor; ancak giriş ve çıkışın aynı dakikada olması nadirdir. |
| Öncelik (priority) | Orta. Hatanın varlığı B-03 varsayımına bağlıdır; düzeltmeden önce gereksinimin netleştirilmesi gerekir. |
| Hatayı bulan teknik | 2 değerli BVA, 3 değerli BVA, denklik payı DP-19 |
| Kanıt | `kanitlar/pytest_TD-01_TD-63_cikti.txt`: TD-09, TD-12 ve TD-18 için `ValueError: Çıkış girişten önce olamaz` |

### H-03

| Alan | İçerik |
|---|---|
| Kimlik | H-03 |
| Başlık | Tam 15 dakikalık kalıştan ücret alınıyor |
| Tarih ve raporlayan | 08.12.2026 (bulunma), Murat Can Akyol (rapor) |
| Test nesnesi ve ortam | `sistemler/otopark.py`, Python 3.12.10, Windows |
| İlgili gereksinim ve test durumu | G3; TD-21 (TK-12) |
| Tekrar üretme adımları | `otopark_ucreti(600, 615, False)` çağrılır (süre tam 15 dakika, abone değil). |
| Beklenen sonuç | 0 TL. G3'e göre süre 15 dakika "veya daha kısa" ise (15 dahil) ücret alınmaz. |
| Gerçekleşen sonuç | 50 TL döndü. 14 dakika (TD-20) doğru sonucu (0 TL) veriyor; hata yalnızca sınırın kendisinde. Koddaki olası yer: satır 24, `<=` yerine `<` kullanılmış. |
| Önem derecesi (severity) | Orta. Ücretsiz olması gereken kalıştan 50 TL alınıyor; yalnızca tam 15 dakikada oluşuyor. |
| Öncelik (priority) | Orta. Orta riskli R-01 alanında; müşteri şikâyetine doğrudan yol açar. |
| Hatayı bulan teknik | 2 değerli BVA, 3 değerli BVA, Karar Tablosu 1 (KT1-C) |
| Kanıt | `kanitlar/pytest_TD-01_TD-63_cikti.txt`: `assert 50 == 0`, `where 50 = otopark_ucreti(600, 615, False)` |

### H-04

| Alan | İçerik |
|---|---|
| Kimlik | H-04 |
| Başlık | Tam 180 dakikalık kalışa 80 TL yerine 120 TL alınıyor |
| Tarih ve raporlayan | 08.12.2026 (bulunma), Murat Can Akyol (rapor) |
| Test nesnesi ve ortam | `sistemler/otopark.py`, Python 3.12.10, Windows |
| İlgili gereksinim ve test durumu | G5; TD-29 (TK-16) |
| Tekrar üretme adımları | `otopark_ucreti(600, 780, False)` çağrılır (süre tam 180 dakika, gündüz girişi, abone değil). |
| Beklenen sonuç | 80 TL. G5'e göre 60 dakikadan fazla, 180 dakikaya kadar 80 TL; üst sınırlar dahildir. |
| Gerçekleşen sonuç | 120 TL döndü. 179 dakika (TD-28) doğru sonucu (80 TL) veriyor; 60 ve 360 dakika sınırları da doğru. Koddaki olası yer: satır 6, kademe üst sınırı 180 yerine 179 yazılmış. |
| Önem derecesi (severity) | Orta. Müşteriden 40 TL fazla alınıyor; yalnızca tam 180 dakikada oluşuyor. |
| Öncelik (priority) | Yüksek. Yüksek riskli R-04 alanında ve en sık kullanılan ücret hesabında. |
| Hatayı bulan teknik | 2 değerli BVA, 3 değerli BVA. Karar Tablosu 2 bu hatayı bulamadı (bkz. 7.2). |
| Kanıt | `kanitlar/pytest_TD-01_TD-63_cikti.txt`: `assert 120 == 80`, `where 120 = otopark_ucreti(600, 780, False)` |

### H-05

| Alan | İçerik |
|---|---|
| Kimlik | H-05 |
| Başlık | Gece giren aboneden gece tarifesi (60 TL) alınıyor |
| Tarih ve raporlayan | 08.12.2026 (bulunma), Murat Can Akyol (rapor) |
| Test nesnesi ve ortam | `sistemler/otopark.py`, Python 3.12.10, Windows |
| İlgili gereksinim ve test durumu | G2, G4, varsayım B-02; TD-52 (TK-09) |
| Tekrar üretme adımları | `otopark_ucreti(1350, 1410, True)` çağrılır (giriş 22:30, süre 60 dakika, abone). |
| Beklenen sonuç | 0 TL. G2'ye göre abonelerden ücret alınmaz; B-02 varsayımına göre abonelik gece tarifesinden önceliklidir. |
| Gerçekleşen sonuç | 60 TL döndü. Gündüz giren abone (TD-53) doğru sonucu (0 TL) alıyor. Tam 22:00'de giren abone (TD-62) H-01 yüzünden gece kontrolüne takılmadığı için doğru sonucu alıyor; iki hata birbirini gizliyor. Koddaki olası yer: satır 26–29, gece kontrolü abone kontrolünden önce yapılıyor. |
| Önem derecesi (severity) | Yüksek. Tek bir dakikayla sınırlı değil: 22:00'den sonra girip 15 dakika veya daha uzun kalan bütün abonelerden haksız ücret alınıyor (tam 15 dakikada H-03 ile birlikte: `otopark_ucreti(1350, 1365, True)` 60 TL döndürüyor). |
| Öncelik (priority) | Yüksek. Bütün bir müşteri grubunu sistematik olarak etkiliyor; ancak beklenen sonuç B-02 varsayımına dayandığı için önce bu varsayım doğrulanmalı. |
| Hatayı bulan teknik | Karar Tablosu 1 (KT1-A, kural 1), denklik payı DP-14 |
| Kanıt | `kanitlar/pytest_TD-01_TD-63_cikti.txt`: `assert 60 == 0`, `where 60 = otopark_ucreti(1350, 1410, True)` |

## 7.2 Değerlendirme


`tests/test_otopark.py` içindeki 58 testin 7'si başarısız olmuştur (`kanitlar/pytest_TD-01_TD-63_cikti.txt`). Bu 7 test, birbirinden farklı 5 hataya karşılık gelir.

### Hangi hatayı hangi teknik buldu?

| Hata | Kısa açıklama | Başarısız test durumları | Bulan teknik(ler) |
|---|---|---|---|
| H-01 | Tam 22:00'de (1320) giren müşteriye gece tarifesi uygulanmıyor | TD-06 | 2 değerli BVA, 3 değerli BVA, Karar Tablosu 1 (KT1-B), denklik payı DP-03 |
| H-02 | Giriş ve çıkış eşitken 0 TL yerine ValueError veriliyor | TD-09, TD-12, TD-18 | 2 değerli BVA, 3 değerli BVA, denklik payı DP-19; beklenen sonuç B-03 varsayımından |
| H-03 | Tam 15 dakikalık kalışa ücret alınıyor | TD-21 | 2 değerli BVA, 3 değerli BVA, Karar Tablosu 1 (KT1-C) |
| H-04 | Tam 180 dakikalık kalışa 80 TL yerine 120 TL alınıyor | TD-29 | 2 değerli BVA, 3 değerli BVA |
| H-05 | Gece giren aboneden gece tarifesi alınıyor | TD-52 | Karar Tablosu 1 (KT1-A, kural 1), denklik payı DP-14; beklenen sonuç B-02 varsayımından |
| (H-01, H-03, H-05) | Keşif testinde yeni hata bulunmadı; mevcut üç hata yeni kombinasyonlarda tekrarlandı (bkz. 4.2) | — | Keşif testi |

Sonuçlara göre en verimli teknik **sınır değer analizi** olmuştur: 5 hatanın 4'ü (H-01–H-04) BVA test değerleriyle bulunmuştur. Bu hataların ortak noktası, sınırın bir birim kaymış olmasıdır (`>=` yerine `>`, `<=` yerine `<`, 180 yerine 179, eşitliğin geçersiz sayılması). Bu tür hatalar yalnızca sınır değerin kendisi denendiğinde ortaya çıkar.

**Karar tablosu** ise BVA'nın bulamayacağı bir hatayı bulmuştur. H-05 tek bir girdinin sınırıyla ilgili değildir; iki koşulun (abone ve gece girişi) birlikte doğru olduğu kombinasyonda ortaya çıkar. BVA testleri abone = False sabit tutularak tasarlandığı için bu kombinasyonu hiç denemez. Bu kombinasyonu Karar Tablosu 1'in 1. kuralı zorunlu kılmıştır.

**Denklik payları** tabloda H-01, H-02 ve H-05 için de yer alır. H-01 ve H-02'de bunun nedeni, DP-03 ve DP-19 paylarını temsil eden test durumlarının sınır değerlerden (1320 ve süre 0) seçilmiş olmasıdır. Payın ortasından bir temsilci seçilseydi (örneğin giriş 1350 ya da süre 10), iki hata da bulunamazdı. Bu nedenle bu iki bulgunun asıl kaynağı BVA'dır. H-05'te ise DP-14'ü (abone) temsil eden TD-52'nin gece girişi karar tablosunun 1. kuralından gelir; pay yalnızca gündüz abonesiyle (TD-53) denenseydi hata bulunamazdı.

**Belirsizlik analizi** (1.2) tek başına bir test tekniği değildir, ama H-02 ve H-05'in hata sayılabilmesi ona bağlıdır. Gereksinim metni bu iki durumda beklenen sonucu açıkça vermez. B-02 ve B-03 varsayımları yazılmasaydı, bu testlerin beklenen sonucu tartışmalı kalırdı.

**Keşif testi** yeni bir hata bulmadı, ama mevcut hataların etkisini genişletti. Takımın testleri her sınırı tek başına denemişti; keşif oturumunda iki sınır aynı anda denendi. Tam 22:00'de giren ve tam 15 dakika kalan müşteriden 50 TL alındı: H-01 ve H-03 birlikte, sınırlardan hiçbirinin tek başına göstermediği bir sonuç üretti. 22:01'de girip tam 15 dakika kalan müşteriden ise 60 TL alındı; yani H-03 gece de geçerlidir. Gece giren abone ile yapılan ek deneme (23:20 giriş) H-05'in tek bir değerle sınırlı olmadığını, gece giren bütün aboneleri etkilediğini doğruladı.

### Hangi teknik bir şey bulmadı?

- **3 değerli BVA'nın ek değerleri:** 3 değerli BVA, 2 değerli BVA'ya 16 ek değer ekledi (TD-03, TD-04, TD-07, TD-08 vb.). Bu değerlerin hiçbiri başarısız olmadı; bulunan dört sınır hatasının tamamı 2 değerli BVA'nın değerleriyle de bulunuyor. Bunun nedeni, sistemdeki hataların sınırın *yerini* kaydıran türden olmasıdır. 2.2'de anlattığımız gibi, 3 değerli BVA'nın ek getirisi koşulun *türünü* yanlış kuran hatalardır (`<=` yerine `==` gibi). Bizim sistemimizde bu tür bir hata yoktu.
- **Karar Tablosu 2 (süre kademeleri):** KT2'nin dört kuralını kapsayan testler (TD-25, TD-26, TD-30, TD-34) geçti. H-04 kademe yapısındaki bir hata olmasına rağmen KT2 onu bulamadı. Çünkü KT2'nin "61–180 dakika → 80 TL" kuralı 61 dakika ile denendi; hata ise kuralın üst ucunda, tam 180 dakikadaydı. Karar tablosu her kural için bir değer seçer ve bu değerin kuralın neresinden seçildiğini söylemez.
- **Geçersiz girdi payları:** Ondalık sayı, metin, `None`, `True`/`False` ve 1/0 abone girdileri (TD-38–TD-51) beklendiği gibi ValueError verdi. Geçersiz girdilerin reddinde hata bulunmadı. Girdi doğrulamasındaki tek hata (H-02) bunun tersidir: geçerli bir girdi (giriş = çıkış) reddediliyor ve bu hatayı geçersiz paylar değil, geçerli payın sınırını deneyen BVA buldu.
- **Beyaz kutu kapsama analizi:** Kara kutu testleri ilk ölçümde %100 ifade ve %100 dal kapsamasına ulaştı; kapsama ölçümü yeni bir test gerektirmedi. Beyaz kutu incelemesiyle eklenen TD-60–TD-63 de geçti. Kapsama ölçümü yeni hata bulmadı, ama iki önemli gözlem sağladı. Birincisi: TD-62'de (abone, giriş 1320) iki hata birbirini gizliyor; H-01 yüzünden müşteri gece kontrolünden geçmiyor ve abone kontrolüne düşerek doğru sonucu (0 TL) alıyor. İkincisi: %100 dal kapsamasına rağmen 5 hata vardı. Kapsama, hatanın yokluğunu göstermez (bkz. 3.4).

- **Keşif testinin kademe ve hata tahmini bölümleri:** Kademeleri farklı başlangıç saatleriyle (0, 1000, 1079, 1300) denemek ve hata tahmini girdileri (çok büyük sayı, metin "True", `nan`, `1e3`) hata bulmadı. Kademe hesabı başlangıç saatinden bağımsız doğru çalışıyor ve girdi kontrolü bu uç değerleri de reddediyor.

### Bir dahaki sefere neyi farklı yapardık?

- **Karar tablosu kurallarını sınır değerleriyle denemek:** KT2'deki her kuralı kuralın içinden tek bir değerle değil, kuralın alt ve üst sınırıyla denemek H-04'ü karar tablosuyla da yakalardı. Karar tablosu ile BVA'yı ayrı ayrı değil, birlikte uygulardık.
- **Koşul kombinasyonlarını sınırlarda denemek:** BVA testlerinde abone = False sabit tutuldu. H-05 ve TD-62'deki gizleme durumu, sınır değerlerinin abone = True ile de denenmesi gerektiğini gösterdi. Bir sonraki sefer önemli sınırlar (22:00, 15 dakika) için her iki abone değerini de denerdik.
- **3 değerli BVA'yı riske göre seçmek:** Bu sistemde 3 değerli BVA'nın 16 ek testi yeni bir hata bulmadı. Bütün sınırlarda 3 değerli BVA yerine 2 değerli BVA ile başlayıp 3 değerli BVA'yı yalnızca yüksek riskli sınırlarda (ücret kademeleri gibi) uygulamak aynı sonucu daha az testle verebilirdi.
- **Belirsizlikleri erken netleştirmek:** H-02 ve H-05'in hata olup olmadığı grubun varsayımlarına (B-02, B-03) bağlıdır. Gerçek bir projede bu soruları test tasarımından önce müşteriye (burada dersin sorumlusuna) sorup cevabını yazılı alırdık.

### Risk analizi ile bulunan hatalar örtüşüyor mu?

Bulunan beş hatanın her biri 6.1'deki bir riske karşılık gelmektedir: H-01 R-02'ye, H-02 R-05'e, H-03 R-01'e, H-04 R-04'e, H-05 ise R-06'ya (ve R-03'e) bağlıdır. Yüksek öncelikli iki riskin (R-02, R-04) ikisinde de hata çıkmıştır. Hataların dördü sınır değerlerde, biri kural sırasındadır; bu, risk analizinde olasılığı yüksek puanlanan "sınırda bir fazla/bir eksik" ve "kural sırası" türü hatalarla uyumludur. Öte yandan R-03'te (abonelik kontrolü) olasılık düşük (2) puanlanmıştı ve abonelik kontrolünün kendisi doğru çalışıyor; aboneyi etkileyen H-05'in asıl nedeni kontrolün yeri, yani kural sırasıdır (R-06).

Keşif testinin bulguları da aynı riskleri doğruladı: hatalar R-01, R-02 ve R-06'nın kesiştiği yerde (gece sınırı, ücretsiz süre ve abonelik birlikte) yoğunlaştı. Kademelerin farklı başlangıç saatleriyle denendiği R-04 alanında ve geçersiz girdilerin denendiği R-05 alanında keşif testi yeni bir sorun bulmadı.
