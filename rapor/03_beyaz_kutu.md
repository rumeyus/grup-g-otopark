# 3. Beyaz Kutu Testleri ve Kapsama

## 3.1 Test durumlarının pytest ile kodlanması

2. bileşende tasarlanan 54 kara kutu test durumu (`TD-01`–`TD-54`) ve beyaz kutu incelemesiyle eklenen 4 ek test durumu (`TD-60`–`TD-63`) olmak üzere toplam **58 test durumu** `tests/test_otopark.py` dosyasında `pytest` ile kodlanmıştır.

Kodlama sırasında şu ilkelere uyulmuştur:

- **Parametrik test yapısı (`@pytest.mark.parametrize`):** Benzer yapıdaki test durumları tek tek fonksiyon çoğaltmak yerine `@pytest.mark.parametrize` ile gruplanmıştır (geçerli BVA/kademe testleri, Karar Tablosu 1 ek kuralları, geçersiz girdiler ve beyaz kutu ek testleri).
- **İzlenebilirlik:** Her parametrik satırın ilk değerine test durumu kimliği ve ilgili gereksinim (`"TD-xx / Gx"`) yazılmıştır. Böylece `pytest -v` çıktısında her test durumu `rapor/02_kara_kutu.md` tablosuyla birebir eşleştirilebilir.
- **Hata doğrulama (`pytest.raises`):** Geçersiz girdiler için sistemin `ValueError` fırlattığı `with pytest.raises(ValueError):` bloğu ile doğrulanmıştır (19 kara kutu + 2 ek beyaz kutu = 21 geçersiz girdi testi).
- **Beklenen sonuç kaynağı:** Tüm beklenen sonuçlar `sistemler/otopark.py` kodundan değil, `rapor/01_test_esasi.md` içindeki gereksinimlerden (G1–G5) ve belirsizlik varsayımlarından (B-01–B-06) alınmıştır.

`python -m pytest -v tests/test_otopark.py` komutu çalıştırıldığında **58 testin 51'i geçmiş, 7'si başarısız olmuştur**. Başarısız olan testler `sistemler/otopark.py` içindeki gereksinim/varsayım aykırılıklarını ortaya çıkarmıştır:

- **`TD-06`** (`(1320, 1400, False)`): Beklenen `60` TL (G4: 22:00 dahil), dönen `80` TL (`giris_dk > GECE_BASLANGIC` koşulunda `>=` yerine `>` kullanılmış).
- **`TD-09`**, **`TD-12`**, **`TD-18`** (`(1439, 1439, False)`, `(0, 0, False)`, `(600, 600, False)`): Beklenen `0` TL (G1, G3, B-03), dönen `ValueError` (`cikis_dk <= giris_dk` koşulu eşitliği reddediyor).
- **`TD-21`** (`(600, 615, False)`): Beklenen `0` TL (G3: 15 dakika dahil), dönen `50` TL (`sure < UCRETSIZ_SURE` koşulunda `<=` yerine `<` kullanılmış).
- **`TD-29`** (`(600, 780, False)`): Beklenen `80` TL (G5: 180 dakika dahil), dönen `120` TL (`KADEMELER` listesinde `(180, 80)` yerine `(179, 80)` tanımlanmış).
- **`TD-52`** (`(1350, 1410, True)`): Beklenen `0` TL (G2, B-02: abone gece de ücretsiz), dönen `60` TL (gece tarifesi kontrolü abonelik kontrolünden önce yapılıyor).

Ayrıntılı yürütme çıktısı `kanitlar/pytest_TD-01_TD-63_cikti.txt` dosyasında yer almaktadır.

## 3.2 Kapsama ölçümü

Kapsama ölçümü `.coveragerc` yapılandırmasıyla (`branch = True`, `include = sistemler/otopark.py`, `show_missing = True`, `directory = kapsama`) aşağıdaki komutlarla yapılmıştır:

```bash
python -m coverage run -m pytest tests/test_otopark.py
python -m coverage report
python -m coverage html
```

Terminal raporu `kanitlar/coverage_TD-01_TD-63_rapor.txt` dosyasına, etkileşimli HTML kapsama raporu ise `kapsama/` klasörüne (`kapsama/index.html`) kaydedilmiştir.

### Kapsama sonuçları

| Ölçüm | İfade % | Dal % |
|---|---|---|
| İlk ölçüm (yalnızca kara kutu testleri: TD-01–TD-54) | %100 (26/26) | %100 (16/16) |
| Ek testlerden sonra (TD-01–TD-54 ve TD-60–TD-63) | %100 (26/26) | %100 (16/16) |

## 3.3 Eksik dallar ve eklenen testler

İlk kapsama ölçümünde `coverage report` çıktısı `Stmts = 26, Miss = 0, Branch = 16, BrPart = 0, Cover = 100%` sonucunu vermiştir. Dolayısıyla `sistemler/otopark.py` içinde kapsanmayan satır veya eksik dal kalmamıştır; 2. bileşendeki 54 kara kutu test durumu (denklik payları, 2 ve 3 değerli BVA, Karar Tablosu 1 ve 2) koddaki tüm 16 dalı ilk ölçümde kapsama altına almıştır.

Bununla birlikte `coverage.py` yalnızca dal kapsaması ölçer; bileşik `or` koşullarındaki her alt-koşul değerini ve koşul sırası etkileşimlerini ayrı dal olarak raporlamaz. Kodun satır satır beyaz kutu incelemesi sonucunda aşağıdaki 4 ek doğrulama testi (`TD-60`–`TD-63`) `tests/test_otopark.py` dosyasına eklenmiştir:

| İncelenen yapı (satır / koşul) | Eklenen test | Test durumu kimliği |
|---|---|---|
| Satır 11 (`isinstance(deger, bool)` alt koşulu, `giris_dk = False`) | `(False, 660, False)` → `ValueError` (kara kutuda yalnızca `True` denenmişti; `False == 0` durumu doğrulandı) | TD-60 |
| Satır 11 (`isinstance(deger, bool)` alt koşulu, `cikis_dk = False`) | `(0, False, False)` → `ValueError` (`cikis_dk` için `False == 0` alt durumu doğrulandı) | TD-61 |
| Satır 26–28 (`giris_dk > GECE_BASLANGIC` ve `if abone:` etkileşimi) | `(1320, 1400, True)` → `0` TL (abone tam 22:00 sınırında girdiğinde satır 26'daki `>` hatasının satır 28'e düşerek `TD-52`'deki öncelik hatasını gizlediği doğrulandı) | TD-62 |
| Satır 24–28 (`sure < UCRETSIZ_SURE` erken dönüşü ile `abone = True` etkileşimi) | `(600, 610, True)` → `0` TL (abone kısa sürede çıktığında satır 24'ten erken dönüş yapıldığı doğrulandı) | TD-63 |

Ek testlerin tamamı geçmiştir (`TD-60`–`TD-63` PASSED) ve kapsamayı %100 ifade / %100 dal düzeyinde korumuştur.

## 3.4 %100 dal kapsaması tüm hataları bulduğumuz anlamına gelir mi?

**Hayır.** %100 ifade ve %100 dal kapsaması, yalnızca testlerin koddaki her satırı ve her karar noktasının doğru/yanlış yönlerini en az bir kez çalıştırdığını gösterir; kodun gereksinimlere uygun çalıştığını veya tüm hataların bulunduğunu garanti etmez. Bu durum kendi sistemimizdeki sonuçlarla da açıkça görülmektedir:

1. **Sınır değer (off-by-one) ve sabit değer hataları:** `sistemler/otopark.py` içinde üç ayrı sınır hatası vardır: satır 6'da `180` yerine `179`, satır 24'te `<=` yerine `<` (`sure < 15`) ve satır 26'da `>=` yerine `>` (`giris_dk > 1320`). Eğer test setimiz yalnızca her kademenin ortasından tipik değerler (ör. süre = 10, 30, 100, 250, 400 ve gece girişi = 1350) içerseydi, yine **%100 ifade ve %100 dal kapsamasına** ulaşır ama bu üç hatanın (`TD-06`, `TD-21`, `TD-29`) hiçbirini yakalayamazdı.
2. **Koşul sırası ve kombinasyon hataları:** Satır 26 (`if giris_dk > GECE_BASLANGIC`) ile satır 28 (`if abone`) arasındaki öncelik hatası (`TD-52`), gündüz abonesi (`TD-53`) ve gece normal müşterisi (`TD-07`) testleriyle her iki dalın da %100 kapsanmasına rağmen gizli kalabilirdi. Hatayı ortaya çıkaran şey dal kapsaması değil, iki koşulun birlikte doğru olduğu kombinasyonu üreten Karar Tablosu 1 (Kural 1) olmuştur.
3. **Eksik veya yanlış yorumlanan gereksinimler:** Satır 18'deki `cikis_dk <= giris_dk` koşulunun hem doğru hem yanlış dalı, yalnızca `cikis_dk < giris_dk` (`TD-17`) ve `cikis_dk > giris_dk` testleriyle %100 kapsanır. Giriş ve çıkışın eşit olduğu belirsizlik durumu (`B-03`: `TD-09`, `TD-12`, `TD-18`) ancak gereksinim analizi ve sınır değer testi sayesinde yakalanabilmiştir.

Özetle %100 dal kapsaması, test edilmemiş kod parçası bırakmamak için **gerekli ancak tek başına yeterli olmayan** bir ölçüttür. Etkili hata tespiti, gereksinimlere dayalı doğru beklenen sonuçlar ve kara kutu tekniklerinin (BVA, denklik payları, karar tabloları) beyaz kutu kapsama analiziyle birlikte kullanılmasıyla sağlanır.
