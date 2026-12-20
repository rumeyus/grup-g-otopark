# 2. Kara Kutu Test Tasarımı

Sistem 7 bir durum içermediği için durum geçiş testi uygulanmamıştır; yönergeye göre bu sistemlerde karar tablosu iki farklı kural grubu için yapılır (2.3 ve 2.4). Sistemimiz için ağırlıklı teknikler sınır değer analizi ve denklik paylarıdır.

## 2.1 Denklik payları

<!-- Her girdi için geçerli ve geçersiz payları tablo halinde verin. -->

Fonksiyonun üç girdisi (`giris_dk`, `cikis_dk`, `abone`) için paylar ayrı ayrı çıkarılmıştır. Ücreti belirleyen süre bir girdi değildir; B-01 gereği çıkış − giriş olarak hesaplanır. G3 ve G5'teki ücret kademeleri süreye göre tanımlandığından, süre için de türetilmiş değer olarak paylar çıkarılmıştır. Çıkışın girişe göre konumu (TK-01, TK-03, TK-04) süre payları ile kapsanır.

| Girdi | Pay kimliği | Pay tanımı | Geçerli / Geçersiz | İlgili TK / B |
|---|---|---|---|---|
| giris_dk | DP-01 | < 0 | Geçersiz | TK-02 |
| giris_dk | DP-02 | 0–1319 (22:00'den önce) | Geçerli | TK-04, TK-14 |
| giris_dk | DP-03 | 1320–1439 (22:00 veya sonrası) | Geçerli | TK-04, TK-13 |
| giris_dk | DP-04 | > 1439 | Geçersiz | TK-02 |
| giris_dk | DP-05 | Ondalıklı sayı (tam değerli olanlar dahil, ör. 600.0) | Geçersiz | TK-05, B-04 |
| giris_dk | DP-06 | `True` / `False` | Geçersiz | TK-06, B-06 |
| giris_dk | DP-07 | Sayı olmayan değer (metin, `None`) | Geçersiz | TK-07 |
| cikis_dk | DP-08 | < 0 | Geçersiz | TK-02 |
| cikis_dk | DP-09 | 0–1439 | Geçerli | TK-04 |
| cikis_dk | DP-10 | > 1439 | Geçersiz | TK-02 |
| cikis_dk | DP-11 | Ondalıklı sayı (tam değerli olanlar dahil, ör. 600.0) | Geçersiz | TK-05, B-04 |
| cikis_dk | DP-12 | `True` / `False` | Geçersiz | TK-06, B-06 |
| cikis_dk | DP-13 | Sayı olmayan değer (metin, `None`) | Geçersiz | TK-07 |
| abone | DP-14 | `True` | Geçerli | TK-08, TK-09 |
| abone | DP-15 | `False` | Geçerli | TK-11 |
| abone | DP-16 | 1 veya 0 | Geçersiz | TK-10, B-05 |
| abone | DP-17 | Diğer değerler (metin, `None`, başka sayılar) | Geçersiz | TK-10, B-05 |
| süre (çıkış − giriş) | DP-18 | < 0 (çıkış girişten önce) | Geçersiz | TK-01 |
| süre (çıkış − giriş) | DP-19 | 0–15 | Geçerli | TK-03, TK-12, B-03 |
| süre (çıkış − giriş) | DP-20 | 16–60 (15'ten uzun, en fazla 60) | Geçerli | TK-15 |
| süre (çıkış − giriş) | DP-21 | 61–180 | Geçerli | TK-16 |
| süre (çıkış − giriş) | DP-22 | 181–360 | Geçerli | TK-17 |
| süre (çıkış − giriş) | DP-23 | 361 ve üstü | Geçerli | TK-18 |

Toplam 23 pay: 10 geçerli, 13 geçersiz.

### Payları kapsayan test durumları

Her payın hangi test durumlarıyla kapsandığı aşağıdadır. Geçersiz paylar, her test durumunda tek bir geçersiz değer olacak şekilde ayrı ayrı test edilmiştir; tek istisna TD-10 ve TD-11'dir (bkz. 2.2'deki not). Bu iki test durumunda kaçınılmaz olarak bulunan DP-18, TD-17 ile ayrıca tek başına test edilmiştir.

| Pay kimliği | Kapsayan test durumları |
|---|---|
| DP-01 | TD-01 |
| DP-02 | TD-02–TD-05, TD-12–TD-15, TD-18–TD-37, TD-53 |
| DP-03 | TD-06–TD-09, TD-52, TD-54 |
| DP-04 | TD-10 |
| DP-05 | TD-38–TD-39 |
| DP-06 | TD-40 |
| DP-07 | TD-41–TD-42 |
| DP-08 | TD-11 |
| DP-09 | TD-02–TD-09, TD-12–TD-15, TD-18–TD-37, TD-52–TD-54 |
| DP-10 | TD-16 |
| DP-11 | TD-43–TD-44 |
| DP-12 | TD-45 |
| DP-13 | TD-46–TD-47 |
| DP-14 | TD-52–TD-53 |
| DP-15 | TD-02–TD-09, TD-12–TD-15, TD-18–TD-37, TD-54 |
| DP-16 | TD-48–TD-49 |
| DP-17 | TD-50–TD-51 |
| DP-18 | TD-17 |
| DP-19 | TD-08–TD-09, TD-12–TD-13, TD-18–TD-21, TD-54 |
| DP-20 | TD-22–TD-25 |
| DP-21 | TD-04–TD-05, TD-26–TD-29 |
| DP-22 | TD-30–TD-33 |
| DP-23 | TD-02–TD-03, TD-14–TD-15, TD-34–TD-37 |

### Denklik payı kapsama oranı

Denklik payı kapsama oranı = test edilen pay sayısı / toplam pay sayısı × 100 = 23 / 23 × 100 = **%100**.

Toplam 23 payın (10 geçerli, 13 geçersiz) her biri en az bir test durumuyla kapsanmıştır.

## 2.2 Sınır değer analizi

<!-- Sıralı her girdi için sınırları belirleyin; hem 2 değerli hem 3 değerli BVA test değerlerini çıkarın. -->

### Sınırlar

BVA yalnızca sıralı paylara uygulanır; `abone` ile ondalıklı, `True`/`False` ve sayı olmayan değer payları sıralı olmadığından BVA kapsamı dışındadır. "a \| b" gösteriminde a ve b, iki komşu payın birbirine en yakın değerleridir; ikisi de sınır değeridir.

| Girdi | Sınır | Sınırın iki yanındaki paylar | Dayanak |
|---|---|---|---|
| giris_dk | −1 \| 0 | DP-01 (< 0) / DP-02 (0–1319) | G1 |
| giris_dk | 1319 \| 1320 | DP-02 (0–1319) / DP-03 (1320–1439) | G4: "22:00 (1320. dakika) veya sonrası" |
| giris_dk | 1439 \| 1440 | DP-03 (1320–1439) / DP-04 (> 1439) | G1 |
| cikis_dk | −1 \| 0 | DP-08 (< 0) / DP-09 (0–1439) | G1 |
| cikis_dk | 1439 \| 1440 | DP-09 (0–1439) / DP-10 (> 1439) | G1 |
| süre | −1 \| 0 | DP-18 (< 0) / DP-19 (0–15) | G1, B-03 |
| süre | 15 \| 16 | DP-19 (0–15) / DP-20 (16–60) | G3: "15 dahil" |
| süre | 60 \| 61 | DP-20 (16–60) / DP-21 (61–180) | G5: "üst sınırlar dahildir" |
| süre | 180 \| 181 | DP-21 (61–180) / DP-22 (181–360) | G5: "üst sınırlar dahildir" |
| süre | 360 \| 361 | DP-22 (181–360) / DP-23 (361 ve üstü) | G5: "üst sınırlar dahildir" |
| süre | 1439 (üst uç) | DP-23 / — | G1: en uzun süre giriş 0, çıkış 1439 ile elde edilir; 1440 geçerli girdilerle oluşturulamaz |

### Test değerlerinin girdiye dönüştürülmesi

Her test değerinde yalnızca incelenen değişken değiştirilir; diğer girdiler sabit tutulur:

- `giris_dk` sınırlarında çıkış sabittir: alt sınırda 600, gece sınırında 1400 (süre 15 dakikadan uzun kalsın diye), üst sınırda 1439 (çıkış girişten önce olmasın diye).
- `cikis_dk` sınırlarında giriş sabittir: alt sınırda 0, üst sınırda 600.
- Süre sınırlarında giriş 600 (10:00, gündüz) sabittir ve çıkış = 600 + süre olarak verilir; üst uçta giriş 0'dır.
- Tüm BVA değerlerinde `abone = False` alınır; böylece G2 araya girmez.

Not: `giris_dk = 1440` ve `cikis_dk = −1` değerleri tek başına geçersiz kılınamaz. Giriş 1440 iken geçerli bir çıkış girişten önce kalır; çıkış −1 iken her geçerli giriş çıkıştan sonra kalır. Bu iki test değerinde ikinci bir geçersizlik (çıkış girişten önce) kaçınılmazdır; beklenen sonuç her iki nedenle de ValueError'dır.

### 2 değerli BVA

<!-- Her sınır değeri ve komşu paydaki en yakın değer test edilir. -->

| Girdi | Sınır | Test değerleri | Girdi (giris_dk, cikis_dk, abone) | Test durumu |
|---|---|---|---|---|
| giris_dk | −1 \| 0 | −1, 0 | (−1, 600, False), (0, 600, False) | TD-01, TD-02 |
| giris_dk | 1319 \| 1320 | 1319, 1320 | (1319, 1400, False), (1320, 1400, False) | TD-05, TD-06 |
| giris_dk | 1439 \| 1440 | 1439, 1440 | (1439, 1439, False), (1440, 1439, False) | TD-09, TD-10 |
| cikis_dk | −1 \| 0 | −1, 0 | (0, −1, False), (0, 0, False) | TD-11, TD-12 |
| cikis_dk | 1439 \| 1440 | 1439, 1440 | (600, 1439, False), (600, 1440, False) | TD-15, TD-16 |
| süre | −1 \| 0 | −1, 0 | (600, 599, False), (600, 600, False) | TD-17, TD-18 |
| süre | 15 \| 16 | 15, 16 | (600, 615, False), (600, 616, False) | TD-21, TD-22 |
| süre | 60 \| 61 | 60, 61 | (600, 660, False), (600, 661, False) | TD-25, TD-26 |
| süre | 180 \| 181 | 180, 181 | (600, 780, False), (600, 781, False) | TD-29, TD-30 |
| süre | 360 \| 361 | 360, 361 | (600, 960, False), (600, 961, False) | TD-33, TD-34 |
| süre | 1439 (üst uç) | 1439 | (0, 1439, False) | TD-37 |

Toplam 21 test değeri.

### 3 değerli BVA

<!-- Geçerli payların her sınır değeri b için b−1, b ve b+1 test edilir. -->

| Girdi | Sınır değeri | Test değerleri | Girdi (giris_dk, cikis_dk, abone) | Test durumu |
|---|---|---|---|---|
| giris_dk | 0 | −1, 0, 1 | (−1, 600, False), (0, 600, False), (1, 600, False) | TD-01, TD-02, TD-03 |
| giris_dk | 1319 | 1318, 1319, 1320 | (1318, 1400, False), (1319, 1400, False), (1320, 1400, False) | TD-04, TD-05, TD-06 |
| giris_dk | 1320 | 1319, 1320, 1321 | (1319, 1400, False), (1320, 1400, False), (1321, 1400, False) | TD-05, TD-06, TD-07 |
| giris_dk | 1439 | 1438, 1439, 1440 | (1438, 1439, False), (1439, 1439, False), (1440, 1439, False) | TD-08, TD-09, TD-10 |
| cikis_dk | 0 | −1, 0, 1 | (0, −1, False), (0, 0, False), (0, 1, False) | TD-11, TD-12, TD-13 |
| cikis_dk | 1439 | 1438, 1439, 1440 | (600, 1438, False), (600, 1439, False), (600, 1440, False) | TD-14, TD-15, TD-16 |
| süre | 0 | −1, 0, 1 | (600, 599, False), (600, 600, False), (600, 601, False) | TD-17, TD-18, TD-19 |
| süre | 15 | 14, 15, 16 | (600, 614, False), (600, 615, False), (600, 616, False) | TD-20, TD-21, TD-22 |
| süre | 16 | 15, 16, 17 | (600, 615, False), (600, 616, False), (600, 617, False) | TD-21, TD-22, TD-23 |
| süre | 60 | 59, 60, 61 | (600, 659, False), (600, 660, False), (600, 661, False) | TD-24, TD-25, TD-26 |
| süre | 61 | 60, 61, 62 | (600, 660, False), (600, 661, False), (600, 662, False) | TD-25, TD-26, TD-27 |
| süre | 180 | 179, 180, 181 | (600, 779, False), (600, 780, False), (600, 781, False) | TD-28, TD-29, TD-30 |
| süre | 181 | 180, 181, 182 | (600, 780, False), (600, 781, False), (600, 782, False) | TD-29, TD-30, TD-31 |
| süre | 360 | 359, 360, 361 | (600, 959, False), (600, 960, False), (600, 961, False) | TD-32, TD-33, TD-34 |
| süre | 361 | 360, 361, 362 | (600, 960, False), (600, 961, False), (600, 962, False) | TD-33, TD-34, TD-35 |
| süre | 1439 (üst uç) | 1438, 1439 (1440 geçerli girdilerle oluşturulamaz) | (0, 1438, False), (0, 1439, False) | TD-36, TD-37 |

Tekrar edenler çıkarıldığında toplam 37 farklı test değeri vardır. 2 değerli BVA'ya göre eklenen 16 değer: giriş için 1, 1318, 1321, 1438; çıkış için 1, 1438; süre için 1, 14, 17, 59, 62, 179, 182, 359, 362, 1438.

### 2 değerli ve 3 değerli BVA arasındaki fark (örnek)

Süre için 60 | 61 sınırını ele alalım. G5'e göre süre 60 dakikaya kadar (60 dahil) ücret 50 TL, 61 dakikadan itibaren 80 TL'dir.

- 2 değerli BVA bu sınırda yalnızca 60 ve 61'i dener.
- 3 değerli BVA, 60 sınır değeri için ayrıca 59'u, 61 sınır değeri için ayrıca 62'yi dener.

Varsayımsal bir kodlama hatası düşünelim: ilk kademenin koşulu `sure <= 60` yerine yanlışlıkla `sure == 60` yazılmış olsun. Bu durumda yalnızca tam 60 dakika 50 TL'ye düşer; 16–59 dakika arası süreler bir sonraki kademeye kayar ve 80 TL olarak hesaplanır.

| Süre | Girdi | Beklenen (G5) | Hatalı kodun sonucu | 2 değerli BVA | 3 değerli BVA |
|---|---|---|---|---|---|
| 59 | (600, 659, False) | 50 TL | 80 TL | Denenmez | Denenir, hata bulunur |
| 60 | (600, 660, False) | 50 TL | 50 TL | Denenir, geçer | Denenir, geçer |
| 61 | (600, 661, False) | 80 TL | 80 TL | Denenir, geçer | Denenir, geçer |

2 değerli BVA'nın denediği iki değer de doğru sonuç verdiği için bu hata 2 değerli BVA ile bulunamaz. 3 değerli BVA sınır değerinin içerideki komşusunu (59) da denediği için hatayı yakalar.

Buna karşılık sınırın bir birim kaydırıldığı hatalar (örneğin `sure <= 60` yerine `sure <= 59` ya da `sure < 60`) 2 değerli BVA ile de bulunur, çünkü bu durumda 60'ın kendisi yanlış kademeye düşer. 3 değerli BVA'nın ek getirisi, sınırın yerini değil koşulun türünü yanlış kuran (`<=` yerine `==` gibi) hatalardır.

## 2.3 Karar tablosu 1

Kural grubu: Bir girdiye hangi ücret kuralının uygulanacağı (G2, G3, G4 ve G5'e yönlendirme). Ön koşul: girdiler geçerlidir (G1).

### Koşullar ve eylemler

| Tür | Kimlik | Tanım | Dayanak |
|---|---|---|---|
| Koşul | K1 | Sürücü abone mi? | G2 |
| Koşul | K2 | Giriş saati 22:00 (1320. dakika) veya sonrası mı? | G4 |
| Koşul | K3 | Süre (çıkış − giriş) 15 dakikadan uzun mu? | G3, G4, B-01 |
| Eylem | E1 | Ücret alınmaz (0 TL) | G2, G3 |
| Eylem | E2 | Sabit gece tarifesi uygulanır (60 TL) | G4 |
| Eylem | E3 | Ücret süreye göre G5 kademesinden belirlenir (bkz. karar tablosu 2) | G5 |

### Tam tablo

3 koşul için 2³ = 8 kural vardır.

| | Kural 1 | Kural 2 | Kural 3 | Kural 4 | Kural 5 | Kural 6 | Kural 7 | Kural 8 |
|---|---|---|---|---|---|---|---|---|
| K1 Abone | E | E | E | E | H | H | H | H |
| K2 Giriş ≥ 22:00 | E | E | H | H | E | E | H | H |
| K3 Süre > 15 | E | H | E | H | E | H | E | H |
| E1 0 TL | X | X | X | X | | X | | X |
| E2 60 TL | | | | | X | | | |
| E3 G5 kademesi | | | | | | | X | |
| İlgili TK | TK-09 | TK-08 | TK-08 | TK-08 | TK-13 | TK-12 | TK-15–TK-18 | TK-12 |

### Sadeleştirilmiş tablo

| | Kural A (1–4) | Kural B (5) | Kural C (6, 8) | Kural D (7) |
|---|---|---|---|---|
| K1 Abone | E | H | H | H |
| K2 Giriş ≥ 22:00 | – | E | – | H |
| K3 Süre > 15 | – | E | H | E |
| E1 0 TL | X | | X | |
| E2 60 TL | | X | | |
| E3 G5 kademesi | | | | X |

### Birleştirilen sütunlar ve gerekçe

- **Kural 1–4 → Kural A:** Önce Kural 1 ile 2 (yalnızca K3'te farklı) ve Kural 3 ile 4 (yalnızca K3'te farklı) birleştirildi; ardından oluşan iki sütun yalnızca K2'de farklı olduğu için birleştirildi. Dört kuralın da eylemi E1'dir. Gerekçe: G2 koşulsuzdur ve B-02 varsayımına göre abonelik gece tarifesinden önceliklidir; abone için giriş saati ve süre sonucu değiştirmez.
- **Kural 6 ve 8 → Kural C:** Yalnızca K2'de farklıdır ve ikisinin de eylemi E1'dir. Gerekçe: Süre 15 dakika veya daha kısaysa G3 gereği ücret alınmaz; G4 yalnızca "süre 15 dakikadan uzun olduğu sürece" uygulandığından giriş saati sonucu değiştirmez (TK-12).
- **Kural 5 ve 7 birleştirilmedi:** Yalnızca K2'de farklıdırlar ancak eylemleri farklıdır (E2 ve E3).
- **Kural A ile Kural C birleştirilmedi:** Eylemleri aynı (E1) olsa da iki koşulda (K1 ve K3) farklıdırlar; birleştirme yalnızca tek koşulda farklı sütunlar için yapılır.

Sadeleştirilmiş tablo 4 kural içerir; her kural en az bir test durumuyla kapsanır.

## 2.4 Karar tablosu 2

Kural grubu: G5'teki süre kademeleri, yani karar tablosu 1'deki E3 eyleminin ayrıntısı. Ön koşul: abone değil, giriş 22:00'den önce, süre 15 dakikadan uzun (karar tablosu 1, Kural D).

### Koşullar ve eylemler

| Tür | Kimlik | Tanım | Dayanak |
|---|---|---|---|
| Koşul | K1 | Süre ≤ 60 mı? | G5 |
| Koşul | K2 | Süre ≤ 180 mı? | G5 |
| Koşul | K3 | Süre ≤ 360 mı? | G5 |
| Eylem | E1 | Ücret 50 TL | G5 |
| Eylem | E2 | Ücret 80 TL | G5 |
| Eylem | E3 | Ücret 120 TL | G5 |
| Eylem | E4 | Ücret 180 TL (günlük tavan) | G5 |

### Tam tablo

3 koşul için 2³ = 8 kural vardır. Koşullar birbirine bağlı olduğundan (süre ≤ 60 ise ≤ 180 ve ≤ 360 da doğrudur) bazı kombinasyonlar imkânsızdır.

| | Kural 1 | Kural 2 | Kural 3 | Kural 4 | Kural 5 | Kural 6 | Kural 7 | Kural 8 |
|---|---|---|---|---|---|---|---|---|
| K1 Süre ≤ 60 | E | E | E | E | H | H | H | H |
| K2 Süre ≤ 180 | E | E | H | H | E | E | H | H |
| K3 Süre ≤ 360 | E | H | E | H | E | H | E | H |
| E1 50 TL | X | | | | | | | |
| E2 80 TL | | | | | X | | | |
| E3 120 TL | | | | | | | X | |
| E4 180 TL | | | | | | | | X |
| İmkânsız | | X | X | X | | X | | |
| İlgili TK | TK-15 | – | – | – | TK-16 | – | TK-17 | TK-18 |

### Sadeleştirilmiş tablo

| | Kural A (1) | Kural B (5) | Kural C (7) | Kural D (8) |
|---|---|---|---|---|
| K1 Süre ≤ 60 | E | H | H | H |
| K2 Süre ≤ 180 | – | E | H | H |
| K3 Süre ≤ 360 | – | – | E | H |
| E1 50 TL | X | | | |
| E2 80 TL | | X | | |
| E3 120 TL | | | X | |
| E4 180 TL | | | | X |

### Birleştirilen sütunlar ve gerekçe

- **İmkânsız kurallar çıkarıldı (Kural 2, 3, 4, 6):** Bu kurallar mantıksal olarak gerçekleşemez. Örneğin Kural 2'de süre ≤ 180 doğruyken süre ≤ 360 yanlıştır; Kural 6'da da aynı çelişki vardır. Kural 3 ve 4'te süre ≤ 60 doğruyken süre ≤ 180 yanlıştır. Bu kurallar test edilemez.
- **"–" ile gösterilen koşullar:** Kural A'da K1 doğruysa K2 ve K3 de zorunlu olarak doğrudur; Kural B'de K2 doğruysa K3 de doğrudur. Bu koşulların değeri önceki koşuldan belirlendiği için "–" ile gösterilmiştir.
- **Karar tablosu 1'den farkı:** Bu tabloda aynı eyleme sahip iki geçerli kural yoktur; her kademe farklı bir ücrete karşılık gelir. Sadeleştirme, sütun birleştirmekten değil imkânsız kombinasyonların ayıklanmasından gelir.

Sadeleştirilmiş tablo 4 kural içerir; her kural en az bir test durumuyla kapsanır. Kademelerin sınırları ayrıca sınır değer analizinde (2.2) test edilmiştir.

## 2.4.1 Sınır değer ve karar tablosu kapsama oranları

| Teknik | Kapsama öğesi | Toplam | Test edilen | Kapsama oranı |
|---|---|---|---|---|
| 2 değerli BVA | Sınır değeri | 21 | 21 | %100 |
| 3 değerli BVA | Sınır değeri ve komşuları (tekrar edenler çıkarılmış) | 37 | 37 | %100 |
| Karar tablosu 1 | Sadeleştirilmiş tablodaki kural | 4 | 4 | %100 |
| Karar tablosu 2 | Sadeleştirilmiş tablodaki kural (imkânsız kurallar hariç) | 4 | 4 | %100 |

Hesaplama: kapsama oranı = test edilen öğe sayısı / toplam öğe sayısı × 100. BVA tablolarındaki her test değerinin hangi test durumuyla denendiği 2.2'deki "Test durumu" sütunlarında gösterilmiştir.

Karar tablosu 1'de kurallar şu test durumlarıyla kapsanmıştır: Kural A: TD-52, TD-53 (ve beyaz kutu ek testleri TD-62, TD-63); Kural B: TD-06, TD-07; Kural C: TD-08, TD-21, TD-54; Kural D: TD-05, TD-22. Tam tablo (8 kural) üzerinden bakıldığında Kural 2 (abone, giriş 22:00 veya sonrası, süre 15 dakika veya daha kısa) ayrı bir test durumuyla denenmemiştir; bu kural, eylemi aynı olduğu için sadeleştirmede Kural A'ya katılmıştır. Tam tablo üzerinden kapsama 7 / 8 = %87,5'tir.

Karar tablosu 2'de kurallar şu test durumlarıyla kapsanmıştır: Kural A: TD-25; Kural B: TD-26; Kural C: TD-30; Kural D: TD-34. İmkânsız kurallar (2, 3, 4, 6) test edilemeyeceği için hesaba katılmamıştır.

## 2.5 Test durumları

Sistem durumsuz bir fonksiyon olduğundan hiçbir test durumunun ön koşulu yoktur ("—"). Beklenen sonuçlar gereksinimlerden (G1–G5) ve 1.2'deki varsayımlardan (B-01–B-06) alınmıştır. Teknik sütununda bir test durumunun kapsadığı denklik payı (DP), BVA türü (2-BVA, 3-BVA) ve karar tablosu kuralı (KT1-A…D, KT2-A…D) gösterilir; bir test durumu birden fazla tekniğe hizmet edebilir. Kimlikler `tests/test_otopark.py` içindeki docstring'lerle aynı olmalıdır.

| Kimlik | Test koşulu | Ön koşul | Girdi (giris_dk, cikis_dk, abone) | Beklenen sonuç | Teknik |
|---|---|---|---|---|---|
| TD-01 | TK-02 | — | (-1, 600, False) | ValueError | DP-01; 2-BVA; 3-BVA |
| TD-02 | TK-04, TK-18 | — | (0, 600, False) | 180 TL | DP-02; 2-BVA; 3-BVA |
| TD-03 | TK-04, TK-18 | — | (1, 600, False) | 180 TL | 3-BVA |
| TD-04 | TK-14, TK-16 | — | (1318, 1400, False) | 80 TL | 3-BVA |
| TD-05 | TK-14, TK-16 | — | (1319, 1400, False) | 80 TL | 2-BVA; 3-BVA; KT1-D |
| TD-06 | TK-13 | — | (1320, 1400, False) | 60 TL | DP-03; 2-BVA; 3-BVA; KT1-B |
| TD-07 | TK-13 | — | (1321, 1400, False) | 60 TL | 3-BVA |
| TD-08 | TK-12 | — | (1438, 1439, False) | 0 TL | 3-BVA; KT1-C |
| TD-09 | TK-03, TK-12 | — | (1439, 1439, False) | 0 TL | 2-BVA; 3-BVA |
| TD-10 | TK-02 | — | (1440, 1439, False) | ValueError | DP-04; 2-BVA; 3-BVA — çıkışın girişten önce kalması kaçınılmazdır, bkz. 2.2 |
| TD-11 | TK-02 | — | (0, -1, False) | ValueError | DP-08; 2-BVA; 3-BVA — çıkışın girişten önce kalması kaçınılmazdır, bkz. 2.2 |
| TD-12 | TK-03 | — | (0, 0, False) | 0 TL | 2-BVA; 3-BVA |
| TD-13 | TK-12 | — | (0, 1, False) | 0 TL | 3-BVA |
| TD-14 | TK-04, TK-18 | — | (600, 1438, False) | 180 TL | 3-BVA |
| TD-15 | TK-04, TK-18 | — | (600, 1439, False) | 180 TL | DP-09; 2-BVA; 3-BVA |
| TD-16 | TK-02 | — | (600, 1440, False) | ValueError | DP-10; 2-BVA; 3-BVA |
| TD-17 | TK-01 | — | (600, 599, False) | ValueError | DP-18; 2-BVA; 3-BVA |
| TD-18 | TK-03 | — | (600, 600, False) | 0 TL | DP-19; 2-BVA; 3-BVA |
| TD-19 | TK-12 | — | (600, 601, False) | 0 TL | 3-BVA |
| TD-20 | TK-12 | — | (600, 614, False) | 0 TL | 3-BVA |
| TD-21 | TK-12 | — | (600, 615, False) | 0 TL | 2-BVA; 3-BVA; KT1-C |
| TD-22 | TK-11, TK-15 | — | (600, 616, False) | 50 TL | DP-15; DP-20; 2-BVA; 3-BVA; KT1-D |
| TD-23 | TK-15 | — | (600, 617, False) | 50 TL | 3-BVA |
| TD-24 | TK-15 | — | (600, 659, False) | 50 TL | 3-BVA |
| TD-25 | TK-15 | — | (600, 660, False) | 50 TL | 2-BVA; 3-BVA; KT2-A |
| TD-26 | TK-16 | — | (600, 661, False) | 80 TL | DP-21; 2-BVA; 3-BVA; KT2-B |
| TD-27 | TK-16 | — | (600, 662, False) | 80 TL | 3-BVA |
| TD-28 | TK-16 | — | (600, 779, False) | 80 TL | 3-BVA |
| TD-29 | TK-16 | — | (600, 780, False) | 80 TL | 2-BVA; 3-BVA |
| TD-30 | TK-17 | — | (600, 781, False) | 120 TL | DP-22; 2-BVA; 3-BVA; KT2-C |
| TD-31 | TK-17 | — | (600, 782, False) | 120 TL | 3-BVA |
| TD-32 | TK-17 | — | (600, 959, False) | 120 TL | 3-BVA |
| TD-33 | TK-17 | — | (600, 960, False) | 120 TL | 2-BVA; 3-BVA |
| TD-34 | TK-18 | — | (600, 961, False) | 180 TL | DP-23; 2-BVA; 3-BVA; KT2-D |
| TD-35 | TK-18 | — | (600, 962, False) | 180 TL | 3-BVA |
| TD-36 | TK-18 | — | (0, 1438, False) | 180 TL | 3-BVA |
| TD-37 | TK-18 | — | (0, 1439, False) | 180 TL | 2-BVA; 3-BVA |
| TD-38 | TK-05 | — | (600.5, 660, False) | ValueError | DP-05 |
| TD-39 | TK-05 | — | (600.0, 660, False) | ValueError | DP-05 — B-04: tam değerli ondalık |
| TD-40 | TK-06 | — | (True, 660, False) | ValueError | DP-06 — B-06 |
| TD-41 | TK-07 | — | ('600', 660, False) | ValueError | DP-07 |
| TD-42 | TK-07 | — | (None, 660, False) | ValueError | DP-07 |
| TD-43 | TK-05 | — | (600, 660.5, False) | ValueError | DP-11 |
| TD-44 | TK-05 | — | (600, 660.0, False) | ValueError | DP-11 — B-04: tam değerli ondalık |
| TD-45 | TK-06 | — | (0, True, False) | ValueError | DP-12 — B-06; giriş 0 seçildi, böylece True=1 olarak yorumlansa bile çıkış girişten önce kalmaz |
| TD-46 | TK-07 | — | (600, '660', False) | ValueError | DP-13 |
| TD-47 | TK-07 | — | (600, None, False) | ValueError | DP-13 |
| TD-48 | TK-10 | — | (600, 660, 1) | ValueError | DP-16 — B-05 |
| TD-49 | TK-10 | — | (600, 660, 0) | ValueError | DP-16 — B-05 |
| TD-50 | TK-10 | — | (600, 660, 'evet') | ValueError | DP-17 |
| TD-51 | TK-10 | — | (600, 660, None) | ValueError | DP-17 |
| TD-52 | TK-09 | — | (1350, 1410, True) | 0 TL | DP-14; KT1-A (kural 1) — B-02 |
| TD-53 | TK-08 | — | (600, 660, True) | 0 TL | DP-14; KT1-A (kural 3) |
| TD-54 | TK-12 | — | (1350, 1360, False) | 0 TL | KT1-C (kural 6) — TK-12: gece girişi, süre 10 dk |

Toplam 54 test durumu vardır; bunların 19 tanesinde beklenen sonuç ValueError'dır.
