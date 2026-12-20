# 4. Keşif Testi

## 4.1 Test şartnamesi (charter)

<!-- Yönerge Ek B şablonu. Oturum 30–45 dakika sürmelidir. Şartname cümlesi biçimi: "<hedef>'i <kaynaklar> ile keşfet; <amaç> bulmak için." -->

| Alan | İçerik |
|---|---|
| Hedef (Keşfet …) | `otopark_ucreti` fonksiyonunda gece tarifesine geçişi, süre kademelerinin sınırlarını ve birden fazla kuralın birlikte uygulandığı durumları keşfet |
| Kaynaklar (… ile) | Sınırların hemen altındaki, üstündeki ve tam üzerindeki değerler (15. dk, 1320. dk, 60/180/360 dk); abone ve abone olmayan girişler; 0 ve 1439 gibi uç zamanlar; geçersiz girdiler (negatif, ondalıklı, metin, `None`, çıkışın girişten önce olması); Python terminali; risk analizindeki R-02, R-04, R-05 ve R-06 |
| Amaç (… bulmak için) | Yanlış uygulanan tarifeyi, sınırlardaki bir fazla/bir eksik hatalarını, yanlış sırayla uygulanan kuralları ve ValueError fırlatmayan geçersiz girdileri bulmak |
| Süre | <!-- 30–45 dakika; başlangıç ve bitiş saati --> |
| Oturumu yürüten | Murat Can Akyol |
| Notlar | <!-- Denenenler, gözlemler, sorular (ayrıntı 4.2'de) --> |
| Bulgular | <!-- Bulunan hatalar (H-xx kimlikleriyle) ve açık sorular --> |
| Sonraki oturum için fikirler | <!-- Test edilmeden kalan alanlar --> |

## 4.2 Oturum notları

<!-- Oturum sırasında denenen fikirleri, gözlemleri ve bulguları zaman sırasıyla kaydedin. -->

| Saat | Denenen | Gözlem |
|---|---|---|
| | | |

## 4.3 Hata tahmini ile denenen girdiler

<!-- Hata tahmini (error guessing) ile denenen girdileri ayrıca listeleyin: hangi girdi, neden denendi, sonuç ne oldu. Bu oturumdan çıkan otomatik testler gerekirse tests/test_otopark_kesif.py dosyasına yazılır. -->

| Girdi | Neden denendi | Sonuç | İlgili hata raporu |
|---|---|---|---|
| | | | |
