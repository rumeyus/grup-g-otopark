# 2. Kara Kutu Test Tasarımı

<!-- Sistem 7 durum içermediği için durum geçiş testi zorunlu değildir; yönergeye göre karar tablosu iki farklı kural grubu için yapılır. Ağırlıklı teknikler: BVA, denklik payları. -->

## 2.1 Denklik payları

<!-- Her girdi için geçerli ve geçersiz payları tablo halinde verin. -->

| Girdi | Pay kimliği | Pay tanımı | Geçerli / Geçersiz |
|---|---|---|---|
| ÖRNEK – silin: (girdi adı) | DP-xx | (değer aralığı veya değer kümesi) | Geçerli |
| | | | |
| | | | |

### Payları kapsayan test durumları

<!-- Her payın hangi test durumuyla kapsandığını gösterin. -->

| Pay kimliği | Kapsayan test durumu |
|---|---|
| | |

### Denklik payı kapsama oranı

<!-- Kapsama oranı = test edilen pay sayısı / toplam pay sayısı × 100. Hesabı açıkça yazın. -->

## 2.2 Sınır değer analizi

<!-- Sıralı her girdi için sınırları belirleyin; hem 2 değerli hem 3 değerli BVA test değerlerini çıkarın. -->

### Sınırlar

| Girdi | Sınır | Sınırın iki yanındaki paylar |
|---|---|---|
| | | |

### 2 değerli BVA

| Girdi | Sınır | Test değerleri | Test durumu |
|---|---|---|---|
| | | | |

### 3 değerli BVA

| Girdi | Sınır | Test değerleri | Test durumu |
|---|---|---|---|
| | | | |

### 2 değerli ve 3 değerli BVA arasındaki fark (örnek)

<!-- Bir sınır üzerinden, 3 değerli BVA'nın 2 değerliye göre fazladan hangi değeri denediğini ve bunun hangi tür hatayı yakalayabileceğini örnekle açıklayın. -->

## 2.3 Karar tablosu 1

<!-- Kural grubu 1: hangi kuralları kapsadığını bir cümleyle yazın. Koşulları ve eylemleri belirleyin. -->

### Koşullar ve eylemler

| Tür | Kimlik | Tanım |
|---|---|---|
| Koşul | K1 | |
| Eylem | E1 | |

### Tam tablo

| | Kural 1 | Kural 2 | Kural 3 | Kural 4 |
|---|---|---|---|---|
| K1 | | | | |
| K2 | | | | |
| E1 | | | | |

### Sadeleştirilmiş tablo

| | Kural 1 | Kural 2 | Kural 3 |
|---|---|---|---|
| K1 | | | |
| K2 | | | |
| E1 | | | |

### Birleştirilen sütunlar ve gerekçe

<!-- Hangi sütunların birleştirildiğini ve neden (ör. bir koşulun sonucu etkilemediği) yazın. -->

## 2.4 Karar tablosu 2

<!-- Kural grubu 2: karar tablosu 1'den farklı bir kural grubu seçin ve bir cümleyle tanımlayın. -->

### Koşullar ve eylemler

| Tür | Kimlik | Tanım |
|---|---|---|
| Koşul | K1 | |
| Eylem | E1 | |

### Tam tablo

| | Kural 1 | Kural 2 | Kural 3 | Kural 4 |
|---|---|---|---|---|
| K1 | | | | |
| K2 | | | | |
| E1 | | | | |

### Sadeleştirilmiş tablo

| | Kural 1 | Kural 2 | Kural 3 |
|---|---|---|---|
| K1 | | | |
| K2 | | | |
| E1 | | | |

### Birleştirilen sütunlar ve gerekçe

<!-- Hangi sütunların birleştirildiğini ve neden yazın. -->

## 2.5 Test durumları

<!-- Her test durumu en az şu alanları içerir: kimlik, ilgili test koşulu, ön koşul, girdi, beklenen sonuç. Beklenen sonuç gereksinimden alınır. Kimlikler tests/test_otopark.py içindeki docstring'lerle aynı olmalıdır. -->

| Kimlik | Test koşulu | Ön koşul | Girdi | Beklenen sonuç | Teknik |
|---|---|---|---|---|---|
| ÖRNEK – silin: TD-xx | TK-xx | (varsa) | (giris_dk, cikis_dk, abone) | (gereksinime göre sonuç) | (DP / 2-BVA / 3-BVA / KT1 / KT2) |
| | | | | | |
