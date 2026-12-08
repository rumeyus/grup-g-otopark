# 7. Hata Raporları ve Değerlendirme

## 7.1 Hata raporları

<!-- Bulduğunuz her hata için aşağıdaki şablonu (yönerge Ek A) KOPYALAYARAK çoğaltın: H-01, H-02, … Her rapor, başka birinin hatayı tekrar üretebileceği kadar açık olmalı ve gereksinime göre beklenen sonuç ile gerçekleşen sonucu içermelidir. Kanıtları kanitlar/ klasörüne koyup dosya adıyla atıf yapın. -->

### H-01

| Alan | İçerik |
|---|---|
| Kimlik | H-01 |
| Başlık | <!-- Hatayı tek cümleyle özetleyen kısa başlık --> |
| Tarih ve raporlayan | <!-- Bulunma tarihi, raporu yazan üye --> |
| Test nesnesi ve ortam | <!-- Dosya adı, Python sürümü, işletim sistemi --> |
| İlgili gereksinim ve test durumu | <!-- Örneğin Gx, TD-xx --> |
| Tekrar üretme adımları | <!-- Hatayı tekrar üreten çağrı veya adım dizisi --> |
| Beklenen sonuç | <!-- Gereksinime göre ne olmalıydı --> |
| Gerçekleşen sonuç | <!-- Sistem ne yaptı --> |
| Önem derecesi (severity) | <!-- Kritik / Yüksek / Orta / Düşük ve kısa gerekçe --> |
| Öncelik (priority) | <!-- Yüksek / Orta / Düşük ve kısa gerekçe --> |
| Hatayı bulan teknik | <!-- Örneğin 3 değerli BVA, karar tablosu sütun x, keşif testi --> |
| Kanıt | <!-- Terminal çıktısı veya başarısız pytest çıktısı; kanitlar/ içindeki dosya adı --> |

## 7.2 Değerlendirme

<!-- TASLAK. H-xx numaraları geçicidir: 7.1'deki hata raporları yazılınca bu numaralar onlarla eşleştirilmelidir. Keşif testi (4. bileşen) sonuçları henüz yoktur; ilgili yerler işaretlidir. -->

`tests/test_otopark.py` içindeki 58 testin 7'si başarısız olmuştur (`kanitlar/pytest_TD-01_TD-63_cikti.txt`). Bu 7 test, birbirinden farklı 5 hataya karşılık gelir.

### Hangi hatayı hangi teknik buldu?

| Hata | Kısa açıklama | Başarısız test durumları | Bulan teknik(ler) |
|---|---|---|---|
| H-01 | Tam 22:00'de (1320) giren müşteriye gece tarifesi uygulanmıyor | TD-06 | 2 değerli BVA, 3 değerli BVA, Karar Tablosu 1 (KT1-B), denklik payı DP-03 |
| H-02 | Giriş ve çıkış eşitken 0 TL yerine ValueError veriliyor | TD-09, TD-12, TD-18 | 2 değerli BVA, 3 değerli BVA, denklik payı DP-19; beklenen sonuç B-03 varsayımından |
| H-03 | Tam 15 dakikalık kalışa ücret alınıyor | TD-21 | 2 değerli BVA, 3 değerli BVA, Karar Tablosu 1 (KT1-C) |
| H-04 | Tam 180 dakikalık kalışa 80 TL yerine 120 TL alınıyor | TD-29 | 2 değerli BVA, 3 değerli BVA |
| H-05 | Gece giren aboneden gece tarifesi alınıyor | TD-52 | Karar Tablosu 1 (KT1-A, kural 1); beklenen sonuç B-02 varsayımından |
| <!-- Keşif testinde bulunan hatalar varsa buraya --> | | | Keşif testi / hata tahmini |

Sonuçlara göre en verimli teknik **sınır değer analizi** olmuştur: 5 hatanın 4'ü (H-01–H-04) BVA test değerleriyle bulunmuştur. Bu hataların ortak noktası, sınırın bir birim kaymış olmasıdır (`>=` yerine `>`, `<=` yerine `<`, 180 yerine 179, eşitliğin geçersiz sayılması). Bu tür hatalar yalnızca sınır değerin kendisi denendiğinde ortaya çıkar.

**Karar tablosu** ise BVA'nın bulamayacağı bir hatayı bulmuştur. H-05 tek bir girdinin sınırıyla ilgili değildir; iki koşulun (abone ve gece girişi) birlikte doğru olduğu kombinasyonda ortaya çıkar. BVA testleri abone = False sabit tutularak tasarlandığı için bu kombinasyonu hiç denemez. Bu kombinasyonu Karar Tablosu 1'in 1. kuralı zorunlu kılmıştır.

**Denklik payları** tabloda H-01 ve H-02 için de yer alır. Ancak bunun nedeni, DP-03 ve DP-19 paylarını temsil eden test durumlarının sınır değerlerden (1320 ve süre 0) seçilmiş olmasıdır. Payın ortasından bir temsilci seçilseydi (örneğin giriş 1350 ya da süre 10), iki hata da bulunamazdı. Bu nedenle bu iki bulgunun asıl kaynağı BVA'dır.

**Belirsizlik analizi** (1.2) tek başına bir test tekniği değildir, ama H-02 ve H-05'in hata sayılabilmesi ona bağlıdır. Gereksinim metni bu iki durumda beklenen sonucu açıkça vermez. B-02 ve B-03 varsayımları yazılmasaydı, bu testlerin beklenen sonucu tartışmalı kalırdı.

<!-- Keşif testi: oturumda bulunan hatalar ve bunların yukarıdaki tekniklerle bulunup bulunmadığı buraya eklenecek. -->

### Hangi teknik bir şey bulmadı?

- **3 değerli BVA'nın ek değerleri:** 3 değerli BVA, 2 değerli BVA'ya 16 ek değer ekledi (TD-03, TD-04, TD-07, TD-08 vb.). Bu değerlerin hiçbiri başarısız olmadı; bulunan dört sınır hatasının tamamı 2 değerli BVA'nın değerleriyle de bulunuyor. Bunun nedeni, sistemdeki hataların sınırın *yerini* kaydıran türden olmasıdır. 2.2'de anlattığımız gibi, 3 değerli BVA'nın ek getirisi koşulun *türünü* yanlış kuran hatalardır (`<=` yerine `==` gibi). Bizim sistemimizde bu tür bir hata yoktu.
- **Karar Tablosu 2 (süre kademeleri):** KT2'nin dört kuralını kapsayan testler (TD-25, TD-26, TD-30, TD-34) geçti. H-04 kademe yapısındaki bir hata olmasına rağmen KT2 onu bulamadı. Çünkü KT2'nin "61–180 dakika → 80 TL" kuralı 61 dakika ile denendi; hata ise kuralın üst ucunda, tam 180 dakikadaydı. Karar tablosu her kural için bir değer seçer ve bu değerin kuralın neresinden seçildiğini söylemez.
- **Geçersiz girdi payları:** Ondalık sayı, metin, `None`, `True`/`False` ve 1/0 abone girdileri (TD-38–TD-51) beklendiği gibi ValueError verdi. Girdi doğrulamasında hata bulunmadı.
- **Beyaz kutu kapsama analizi:** Kara kutu testleri ilk ölçümde %100 ifade ve %100 dal kapsamasına ulaştı; kapsama ölçümü yeni bir test gerektirmedi. Beyaz kutu incelemesiyle eklenen TD-60–TD-63 de geçti. Kapsama ölçümü yeni hata bulmadı, ama iki önemli gözlem sağladı. Birincisi: TD-62'de (abone, giriş 1320) iki hata birbirini gizliyor; H-01 yüzünden müşteri gece kontrolünden geçmiyor ve abone kontrolüne düşerek doğru sonucu (0 TL) alıyor. İkincisi: %100 dal kapsamasına rağmen 5 hata vardı. Kapsama, hatanın yokluğunu göstermez (bkz. 3.4).

<!-- Keşif testi hata bulmadıysa buraya eklenecek. -->

### Bir dahaki sefere neyi farklı yapardık?

- **Karar tablosu kurallarını sınır değerleriyle denemek:** KT2'deki her kuralı kuralın içinden tek bir değerle değil, kuralın alt ve üst sınırıyla denemek H-04'ü karar tablosuyla da yakalardı. Karar tablosu ile BVA'yı ayrı ayrı değil, birlikte uygulardık.
- **Koşul kombinasyonlarını sınırlarda denemek:** BVA testlerinde abone = False sabit tutuldu. H-05 ve TD-62'deki gizleme durumu, sınır değerlerinin abone = True ile de denenmesi gerektiğini gösterdi. Bir sonraki sefer önemli sınırlar (22:00, 15 dakika) için her iki abone değerini de denerdik.
- **3 değerli BVA'yı riske göre seçmek:** Bu sistemde 3 değerli BVA'nın 16 ek testi yeni bir hata bulmadı. Bütün sınırlarda 3 değerli BVA yerine 2 değerli BVA ile başlayıp 3 değerli BVA'yı yalnızca yüksek riskli sınırlarda (ücret kademeleri gibi) uygulamak aynı sonucu daha az testle verebilirdi.
- **Belirsizlikleri erken netleştirmek:** H-02 ve H-05'in hata olup olmadığı grubun varsayımlarına (B-02, B-03) bağlıdır. Gerçek bir projede bu soruları test tasarımından önce müşteriye (burada dersin sorumlusuna) sorup cevabını yazılı alırdık.

<!-- Risk analizi (6. bileşen) ve keşif testi tamamlanınca: riskin yüksek bulunduğu alanlarla hataların çıktığı alanlar örtüşüyor mu, buraya bir cümle eklenebilir. -->
