# 6. Risk Analizi

## 6.1 Ürün riskleri

Olasılık ve etki 1–5 arası puanlanmıştır (olasılık: 1 = çok düşük, 3 = orta, 5 = çok yüksek; etki: 1 = önemsiz, 3 = belirgin para veya memnuniyet kaybı, 5 = ciddi gelir kaybı ya da sistemin çökmesi). Risk düzeyi = olasılık × etki.

| Kimlik | Risk | Olasılık (1–5) | Etki (1–5) | Düzey = O×E | Öncelik | İlgili test durumları | Bulunan hata |
|---|---|---|---|---|---|---|---|
| R-01 | 15 dakikalık ücretsiz süre sınırı (15 dahil) yanlış uygulanırsa, ücretsiz kalması gereken kısa sürelerde müşteriden ücret alınır ve memnuniyetsizlik doğar. (G3) | 4 | 3 | 12 | Orta | TD-08, TD-13, TD-19–TD-22, TD-54, TD-63 | H-03 |
| R-02 | Gece tarifesinin başlangıç sınırı (1320. dakika dahil) yanlış uygulanırsa sabit 60 TL ile süreye göre ücret karışır; bazı müşterilerden fazla, bazılarından eksik ücret alınır. (G4) | 4 | 4 | 16 | Yüksek | TD-04–TD-07, TD-62 | H-01 |
| R-03 | Abonelik doğru kontrol edilmezse ya aboneden ücret alınır (abone kaybı) ya da abone olmayan ücretsiz çıkar (gelir kaybı). (G2) | 2 | 4 | 8 | Orta | TD-48–TD-53, TD-62, TD-63 | H-05 (R-06 ile ortak) |
| R-04 | Süre kademelerinin sınırları (60, 180, 360 dakika, üst sınırlar dahil) yanlış kodlanırsa sınırdaki sürelere bir alt ya da üst kademenin ücreti uygulanır. (G5) | 4 | 4 | 16 | Yüksek | TD-02, TD-03, TD-14, TD-15, TD-22–TD-37 | H-04 |
| R-05 | Girdi doğrulaması hatalı olursa geçersiz girdiler (çıkışın girişten önce olması, 0–1439 dışı değerler, ondalık, metin, `None`, `bool`) ValueError yerine anlamsız bir ücrete ya da çökmeye yol açar; geçerli bir girdi de yanlışlıkla reddedilebilir. (G1, genel kural) | 3 | 3 | 9 | Orta | TD-01, TD-09–TD-12, TD-16–TD-18, TD-38–TD-51, TD-60, TD-61 | H-02 |
| R-06 | Kurallar yanlış sırayla uygulanırsa birden fazla kuralın geçerli olduğu durumlarda (gece + abone, gece + 15 dakikadan kısa kalış) yanlış ücret çıkar. (G2–G5, B-02) | 3 | 4 | 12 | Orta | TD-52, TD-54, TD-62, TD-63 | H-05 |

### Puan gerekçeleri

- **R-01:** Olasılık 4, çünkü tam 15. dakikada `<=` yerine `<` yazmak çok yaygın bir hatadır. Etki 3, çünkü zarar kısa park eden müşterilerle sınırlıdır (50 TL), ama memnuniyetsizlik yaratır.
- **R-02:** Olasılık 4, çünkü 1320 sınırı gündüz ve gece kurallarının ayrıldığı yerdir ve sınır hatasına açıktır. Etki 4, çünkü hata iki yönde de zarar verir (gece girişi gündüz sayılırsa 60 dakikaya kadar kalandan eksik, daha uzun kalandan fazla ücret alınır; gündüz girişi gece sayılırsa tersi olur) ve her gece girişini etkiler.
- **R-03:** Olasılık 2, çünkü tek bir boolean kontrolüdür. Etki 4, çünkü hata olursa ya bütün abonelerden ücret alınır ya da abone olmayanlar ücretsiz çıkar.
- **R-04:** Olasılık 4, çünkü üç ayrı sınır vardır ve her birinde "dahil" kuralı uygulanır. Etki 4, çünkü en sık kullanılan ücret hesabıdır.
- **R-05:** Olasılık 3, çünkü girdi kontrolleri sık unutulur ve geçerli bir girdinin (B-03) yanlışlıkla reddedilmesi de olasıdır. Etki 3, çünkü normal kullanımda nadir görülür.
- **R-06:** Olasılık 3, çünkü kuralların sırası gereksinimde açıkça yazılmamıştır (B-02). Etki 4, çünkü kural çakışan her durumda yanlış ücret çıkar.

## 6.2 Önceliklendirme ve test tasarımına etkisi

Risk düzeyleri iki eşikle önceliğe çevrilmiştir: 15 ve üzeri yüksek, 8–14 orta, 7 ve altı düşük. Buna göre R-02 ve R-04 yüksek, diğer dört risk orta önceliklidir. Düşük riskli alan çıkmamıştır, çünkü sistem bir ücret hesaplayıcıdır ve her hata doğrudan tahsil edilen tutarı etkiler.

Yüksek riskli iki alan, ücretin bir kuraldan diğerine geçtiği sınırlardır. Bu yüzden bu sınırlar 2 ve 3 değerli BVA ile, sınırın altı, kendisi ve üstü denenerek test edilmiştir. Kuralların birlikte uygulanmasına dayanan R-03 ve R-06 sınır analiziyle yakalanamayacağı için karar tablosuyla (KT1) test edilmiştir. En çok test durumu R-05'e düşmüştür (24 test durumu); bunun nedeni risk düzeyi değil, geçersiz girdinin çok sayıda farklı türü olmasıdır. Keşif testi oturumunun odağı da yüksek ve orta riskli alanlara (R-02, R-04, R-05, R-06) göre seçilmiştir.

Bulunan beş hatanın hepsi bir riske karşılık gelmektedir. Yüksek riskli R-02 ve R-04'te birer hata (H-01, H-04) çıkmıştır; orta riskli alanlarda ise H-02, H-03 ve H-05 bulunmuştur.
