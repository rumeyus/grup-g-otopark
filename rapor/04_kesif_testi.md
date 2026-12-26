# 4. Keşif Testi

## 4.1 Test şartnamesi (charter)

<!-- Yönerge Ek B şablonu. Oturum 30–45 dakika sürmelidir. Şartname cümlesi biçimi: "<hedef>'i <kaynaklar> ile keşfet; <amaç> bulmak için." -->

| Alan | İçerik |
|---|---|
| Hedef (Keşfet …) | `otopark_ucreti` fonksiyonunda gece tarifesine geçişi, süre kademelerinin sınırlarını ve birden fazla kuralın birlikte uygulandığı durumları keşfet |
| Kaynaklar (… ile) | Sınırların hemen altındaki, üstündeki ve tam üzerindeki değerler (15. dk, 1320. dk, 60/180/360 dk); abone ve abone olmayan girişler; 0 ve 1439 gibi uç zamanlar; geçersiz girdiler (negatif, ondalıklı, metin, `None`, çıkışın girişten önce olması); Python terminali; risk analizindeki R-02, R-04, R-05 ve R-06 |
| Amaç (… bulmak için) | Yanlış uygulanan tarifeyi, sınırlardaki bir fazla/bir eksik hatalarını, yanlış sırayla uygulanan kuralları ve ValueError fırlatmayan geçersiz girdileri bulmak |
| Süre | 35 dakika (20.12.2026, 20:06–20:41) |
| Oturumu yürüten | Murat Can Akyol |
| Notlar | Oturum dört alanda yürütüldü: (1) gece sınırında ücretsiz süre, (2) abonenin diğer kurallarla çakışması, (3) kademelerin farklı başlangıç saatleriyle denenmesi, (4) hata tahmini. Beklenen sonuçlar koddan değil gereksinimden belirlendi (20:10 ve 20:11'deki iki denemede çağrıdan sonra, diğerlerinde çağrıdan önce); fonksiyon Python terminalinden çağrıldı. Ayrıntılar 4.2 ve 4.3'te. |
| Bulgular | Yeni bir hata bulunmadı, ancak mevcut hatalar takımın testlerinin denemediği kombinasyonlarda yeni belirtilerle ortaya çıktı: tam 22:00'de giren ve tam 15 dakika kalan müşteriden 50 TL alınıyor (H-01 ve H-03 birlikte); 22:01'de giren ve tam 15 dakika kalan müşteriden 60 TL alınıyor (H-03 gece de geçerli); 23:20'de giren aboneden 60 TL alınıyor (H-05 farklı değerlerle). Abonenin tam 22:00'de girdiği durumda sonuç doğru (0 TL), ama yalnızca H-01 abonenin gece kontrolüne takılmasını engellediği için. Kademeler ve hata tahmini girdilerinde hata bulunmadı. Açık soru: eksik parametrede Python `TypeError` fırlatıyor; genel kural geçersiz girdiler için `ValueError` ister, ancak eksik parametre bir girdi değeri değil çağrı hatası olduğundan hata sayılmadı. |
| Sonraki oturum için fikirler | Gece saatinde giriş ve çıkışın eşit olması (H-02'nin gece belirtisi); abone ile geçersiz zaman değerlerinin birlikte verilmesi; anahtar kelimeli çağrılar (`f(giris_dk=…, ...)`); `int` alt sınıfı olan özel sayı türleri; çok büyük negatif sayılar. |

## 4.2 Oturum notları

Kanıt: `kanitlar/kesif_oturumu_tekrar_calistirma.txt` (oturumda denenen çağrıların aynı sırayla yeniden çalıştırılmış çıktısı).

<!-- Oturum sırasında denenen fikirleri, gözlemleri ve bulguları zaman sırasıyla kaydedin. -->

| Saat | Denenen | Beklenen (gereksinime göre) | Gözlem |
|---|---|---|---|
| 20:08 | `f(600, 700, False)`: gündüz, 100 dk (ortamın çalıştığını doğrulamak için) | 80 (G5) | 80. Doğru. |
| 20:10 | `f(1320, 1335, False)`: tam 22:00 giriş, tam 15 dk | 0 (G3; G4 yalnızca 15 dk'dan uzun kalışta geçerli) | **50.** Yanlış. Sistem 22:00'yi gece saymıyor (H-01) ve 15 dk'yı ücretsiz saymıyor (H-03); iki hata birlikte müşteriyi gündüz kademesine düşürüyor. |
| 20:11 | `f(1321, 1336, False)`: 22:01 giriş, tam 15 dk | 0 (G3) | **60.** Yanlış. Gece saati doğru tanındı, ama tam 15 dk ücretsiz sayılmadığı için gece tarifesi uygulandı (H-03'ün gece belirtisi). |
| 20:13 | `f(1350, 1360, True)`: abone, gece, 10 dk | 0 (G2, G3) | 0. Doğru. |
| 20:13 | `f(1320, 1335, True)`: abone, tam 22:00, tam 15 dk | 0 (G2, B-02) | 0. Doğru, ama tesadüfen: H-01 yüzünden sistem bu girişi gece saymadığı için abone gece kontrolüne takılmadı (TD-62'deki gizleme ile aynı durum). |
| 20:13 | `f(1400, 1439, True)`: abone, gece, 39 dk | 0 (G2, B-02) | **60.** Yanlış. H-05 farklı değerlerle de tekrarlandı; gece giren her aboneden ücret alınıyor. |
| 20:13 | `f(600, 780, True)`: abone, gündüz, tam 180 dk | 0 (G2) | 0. Doğru. |
| 20:38 | `f(0, 60, False)`: gece yarısı giriş, 60 dk | 50 (G5) | 50. Doğru. |
| 20:38 | `f(1000, 1360, False)`: 16:40 giriş, 360 dk, çıkış gece saatinde | 120 (G4 uygulanmaz, G5) | 120. Doğru. |
| 20:38 | `f(1079, 1439, False)`: 17:59 giriş, 360 dk, günün son dakikasında çıkış | 120 (G5) | 120. Doğru. |
| 20:38 | `f(1300, 1439, False)`: 21:40 giriş, 139 dk | 80 (G4 uygulanmaz, G5) | 80. Doğru. Kademeler başlangıç saatinden bağımsız doğru çalışıyor. |
| 20:41 | Hata tahmini girdileri (bkz. 4.3) | ValueError / TypeError | Hepsi beklendiği gibi. |

## 4.3 Hata tahmini ile denenen girdiler

<!-- Hata tahmini (error guessing) ile denenen girdileri ayrıca listeleyin: hangi girdi, neden denendi, sonuç ne oldu. Bu oturumdan çıkan otomatik testler gerekirse tests/test_otopark_kesif.py dosyasına yazılır. -->

| Girdi | Neden denendi | Sonuç | İlgili hata raporu |
|---|---|---|---|
| `f(600, 10**9, False)` | Çok büyük bir sayının aralık kontrolünü atlatıp atlatmadığı | `ValueError`. Doğru. | — |
| `f(600, 700, "True")` | Metin olarak yazılmış "True"nun abone sayılıp sayılmadığı | `ValueError`. Doğru. | — |
| `f(600, 700)` | Eksik parametrenin varsayılan bir değerle (ör. abone değil) işlenip işlenmediği | `TypeError` (Python'un kendi çağrı hatası). Açık soru olarak not edildi. | — |
| `f(float("nan"), 700, False)` | "Sayı değil" değerinin karşılaştırmaları atlatıp atlatmadığı | `ValueError`. Doğru. | — |
| `f(1e3, 1100, False)` | Bilimsel gösterimdeki ondalık sayının (1000.0) tam sayı sanılıp sanılmadığı | `ValueError`. Doğru (B-04). | — |
