# 1. Test Esası ve Test Koşulları

## 1.1 Gereksinimler

<!-- Gereksinimler yönergeden aynen alınmıştır. Beklenen sonucu kod değil, bu metinler belirler. -->

Arayüz: `otopark_ucreti(giris_dk: int, cikis_dk: int, abone: bool) -> int`

Genel kural (yönerge): Tüm geçersiz girdiler için sistem `ValueError` fırlatmalıdır.

| Kimlik | Gereksinim |
|---|---|
| G1 | Giriş ve çıkış zamanları aynı gün içinde, gece yarısından itibaren geçen dakika olarak verilir (0–1439). Çıkış girişten önce olamaz. |
| G2 | Abonelerden ücret alınmaz. |
| G3 | Süre 15 dakika veya daha kısaysa (15 dahil) ücret alınmaz. |
| G4 | Giriş saati 22:00 (1320. dakika) veya sonrasıysa, süre 15 dakikadan uzun olduğu sürece sabit gece tarifesi 60 TL uygulanır. |
| G5 | Diğer durumlarda ücret süreye göre belirlenir: 60 dakikaya kadar 50 TL; 60 dakikadan fazla, 180 dakikaya kadar 80 TL; 180 dakikadan fazla, 360 dakikaya kadar 120 TL; 360 dakikadan fazla 180 TL (günlük tavan). Belirtilen üst sınırlar dahildir. |

## 1.2 Belirsizlikler ve varsayımlarımız

<!-- Gereksinimlerde belirsiz bulduğunuz her noktayı ve kendi varsayımınızı yazın. Yönergeye göre bu bir değerlendirme ölçütüdür. -->

| Kimlik | Belirsizlik | İlgili gereksinim | Varsayım |
|---|---|---|---|
| B-01 | | | |
| B-02 | | | |
| B-03 | | | |

## 1.3 Test koşulları ve izlenebilirlik

<!-- Her gereksinimden en az bir test koşulu türetin. Test koşulu ↔ gereksinim izlenebilirliğini bu tabloyla gösterin. Test durumu (TD-xx) eşleşmesi 2. bileşendeki tablodadır. -->

| Gereksinim | Test koşulu kimliği | Test koşulu |
|---|---|---|
| ÖRNEK – silin: Gx | TK-xx | (test koşulunun tek cümlelik tanımı) |
| G1 | | |
| G2 | | |
| G3 | | |
| G4 | | |
| G5 | | |
