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
| B-01 | "Süre"nin giriş ve çıkış zamanından nasıl hesaplanacağı tanımlanmamıştır. Süre çıkış − giriş olarak da, giriş ve çıkış dakikalarının ikisi de sayılarak (çıkış − giriş + 1) da hesaplanabilir; sınırlarda sonuç değişir (ör. giriş 600, çıkış 615: 15 dk → ücretsiz ya da 16 dk → 50 TL). | G1, G3, G4, G5 | Süre = çıkış − giriş. Gerekçe: G1 zamanları "gece yarısından itibaren geçen dakika", yani zaman noktası olarak tanımlar; iki zaman noktası arasındaki süre bunların farkıdır. |
| B-02 | Abone, saat 22:00 (1320. dakika) veya sonrasında girip 15 dakikadan uzun kalırsa hem G2 (ücret alınmaz) hem G4 (60 TL gece tarifesi) geçerli olur. Gereksinimlerde G2 ile G4 arasında bir öncelik sırası yoktur. | G2, G4 | Abonelik önceliklidir; abone gece de ücret ödemez (0 TL). Gerekçe: G2 hiçbir istisna içermeyen koşulsuz bir kuraldır. G4 ise ücret ödeyen müşterilere hangi tarifenin uygulanacağını belirler; abone ücret ödemediği için gece tarifesi ona uygulanmaz. |
| B-03 | Çıkışın girişe eşit olduğu durum tanımlanmamıştır. G1 yalnızca çıkışın girişten önce olamayacağını söyler; eşitlik hakkında açık hüküm yoktur. Girdi geçerli sayılırsa süre 0 dakikadır ve ücret alınmaz, geçersiz sayılırsa ValueError fırlatılmalıdır (ör. giriş 600, çıkış 600). | G1, G3 | Eşitlik geçerli bir girdidir; süre 0 dakikadır ve G3 gereği ücret alınmaz (0 TL). Gerekçe: Çıkışın girişe eşit olması, çıkışın girişten "önce" olması anlamına gelmez; G1'in yasakladığı durumun dışında kalır. G3'teki "15 dakika veya daha kısa" süre aralığı 0 dakikayı da kapsar. |
| B-04 | G1 giriş ve çıkış zamanlarının 0–1439 aralığında olduğunu söyler, ancak tam sayı olmaları gerektiğini açıkça belirtmez. Fonksiyon tanımında ise `giris_dk: int`, `cikis_dk: int` yazar. Ondalıklı bir değer verildiğinde (kesirli: 600.5; tam değerli: 600.0) girdinin geçerli mi geçersiz mi olduğu belirsizdir. | G1, genel kural | Ondalıklı değerler, tam değerli olsalar bile (600.0) geçersizdir ve ValueError fırlatılmalıdır. Gerekçe: Yönergedeki fonksiyon tanımı giriş ve çıkış için `int` tipini belirler ve gereksinimin parçasıdır; G1 zamanı "geçen dakika" olarak tanımladığından dakikanın kesri anlamlı değildir. Genel kural gereği geçersiz girdiler için ValueError beklenir. Varsayım giriş ve çıkış için aynıdır. |
| B-05 | Fonksiyon tanımında `abone: bool` yazar, ancak G2 abonelik bilgisinin nasıl verileceğini belirtmez. 1 ve 0 gibi değerler yaygın olarak evet/hayır anlamında kullanıldığından, `abone = 1` abone (0 TL) olarak da, geçersiz girdi (ValueError) olarak da yorumlanabilir. | G2, genel kural | Abone bilgisi yalnızca `True` veya `False` olabilir; 1 ve 0 dahil diğer tüm değerler geçersizdir ve ValueError fırlatılmalıdır. Gerekçe: Fonksiyon tanımı `bool` tipini belirler ve gereksinimin parçasıdır (B-04 ile aynı ilke). Genel kural gereği geçersiz girdiler için ValueError beklenir. |
| B-06 | Python'da `bool`, `int`'in alt türüdür (`True == 1`, `False == 0`). Bu nedenle `giris_dk = True` gibi bir değer, tanımdaki `int` şartını ve 0–1439 aralığını teknik olarak karşılar; 1. dakika olarak geçerli de, dakika olmadığı için geçersiz de sayılabilir. | G1, genel kural | Giriş ve çıkış için `True` ve `False` geçersizdir ve ValueError fırlatılmalıdır. Gerekçe: G1 zamanı "geçen dakika" olarak tanımlar; `True`/`False` bir dakika değeri değil, evet/hayır değeridir. Tip konusundaki katı yaklaşım B-04 ve B-05 ile tutarlıdır. |

## 1.3 Test koşulları ve izlenebilirlik

<!-- Her gereksinimden en az bir test koşulu türetin. Test koşulu ↔ gereksinim izlenebilirliğini bu tabloyla gösterin. Test durumu (TD-xx) eşleşmesi 2. bileşendeki tablodadır. -->

| Gereksinim | Test koşulu kimliği | Test koşulu |
|---|---|---|
| G1 | TK-01 | Çıkış zamanı giriş zamanından önce olduğunda girdi reddedilir ve ValueError fırlatılır. |
| G1 | TK-02 | Giriş veya çıkış zamanı 0–1439 aralığının dışında olduğunda ValueError fırlatılır. |
| G1 | TK-03 | Giriş ile çıkış zamanı aynı olduğunda girdi kabul edilir ve G3 gereği ücret alınmaz. (B-03) |
| G1 | TK-04 | Giriş ve çıkış zamanı 0–1439 aralığında olduğunda ve çıkış girişten sonra olduğunda girdi kabul edilir ve ücret hesaplanır. |
| G1 | TK-05 | Giriş veya çıkış zamanı ondalıklı bir sayı olduğunda, tam değerli olsa bile, ValueError fırlatılır. (B-04) |
| G1 | TK-06 | Giriş veya çıkış zamanı True veya False olduğunda ValueError fırlatılır. (B-06) |
| G1 | TK-07 | Giriş veya çıkış zamanı sayı olmayan bir değer olduğunda (ör. metin, None) ValueError fırlatılır. |
| G2 | TK-08 | Abone olan sürücüden, süre ne olursa olsun, ücret alınmaz. |
| G2 | TK-09 | Abone, saat 22:00 (1320. dakika) veya sonrasında girip 15 dakikadan uzun kalsa da ücret alınmaz. (B-02) |
| G2 | TK-10 | Abone bilgisi True veya False dışında bir değer olduğunda (1 ve 0 dahil) ValueError fırlatılır. (B-05) |
| G2 | TK-11 | Abone olmayan sürücünün ücreti G3, G4 ve G5'e göre belirlenir. |
| G3 | TK-12 | Süre (çıkış − giriş) 15 dakika veya daha kısa olduğunda, giriş saati 22:00 veya sonrası olsa bile, ücret alınmaz. (B-01) |
| G4 | TK-13 | Abone olmayan sürücü saat 22:00 (1320. dakika) veya sonrasında girip 15 dakikadan uzun kalırsa, süreden bağımsız olarak sabit 60 TL gece tarifesi uygulanır. |
| G4 | TK-14 | Giriş saati 22:00'den önce olduğunda, çıkış 22:00 veya sonrasında olsa bile gece tarifesi uygulanmaz; ücret G5'e göre belirlenir. |
| G5 | TK-15 | Gece tarifesi dışındaki abone olmayan sürücü için süre 15 dakikadan uzun ve en fazla 60 dakika olduğunda ücret 50 TL'dir. |
| G5 | TK-16 | Süre 60 dakikadan fazla ve en fazla 180 dakika olduğunda ücret 80 TL'dir. |
| G5 | TK-17 | Süre 180 dakikadan fazla ve en fazla 360 dakika olduğunda ücret 120 TL'dir. |
| G5 | TK-18 | Süre 360 dakikadan fazla olduğunda ücret 180 TL'dir (günlük tavan). |
