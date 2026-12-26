# Yazılım Testi Dönem Ödevi: Mini Test Projesi

| Alan | Bilgi |
|---|---|
| Ders | YZG3001 Yazılım Testi |
| Grup | G |
| Sistem | Sistem 7: Otopark ücreti (`sistemler/otopark.py`) |

## Grup üyeleri ve roller

<!-- Roller 1. haftanın sonunda bildirilir ve sonradan değiştirilemez. Roller: Kara kutu sorumlusu, Beyaz kutu ve otomasyon sorumlusu, Test yöneticisi. -->

| Üye | Rol | Birincil sorumluluk |
|---|---|---|
| Onur Uzun | Beyaz kutu ve otomasyon sorumlusu | pytest ile otomatik testler, ifade ve dal kapsaması ölçümü |
| Tahir Taş | Kara kutu sorumlusu | Denklik payları, sınır değer analizi, karar tablosu ve kapsama hesapları |
| Murat Can Akyol | Test yöneticisi | Risk analizi, keşif testi oturumu, hata raporları, değerlendirme raporunun derlenmesi |

## Yapay zekâ araçlarının kullanımı

<!-- ZORUNLU paragraf (yönerge, Kurallar): hangi yapay zekâ aracını hangi iş için kullandığınızı açıkça yazın. Test tasarımı kararlarını savunmada siz açıklayacaksınız. -->

**Tahir Taş (kara kutu sorumlusu):** Çalışmamda Anthropic'in Claude modelini (Claude masaüstü uygulamasındaki Claude Code aracı) kullandım. Claude'u üç iş için kullandım:

- **Proje altyapısı:** GitHub deposunun klasör yapısını, rapor şablonlarını, `README.md` ve `CALISMA_KURALLARI.md` dosyalarını oluşturmak; görev dağılımı için öneri almak ve değişiklikleri GitHub'a göndermek.
- **Konuları anlamak:** Denklik paylarını, 2 ve 3 değerli sınır değer analizini, karar tablolarını (sadeleştirme ve imkânsız kurallar dahil) ve bir durumun gerçekten belirsizlik sayılıp sayılmayacağını Claude'a sorarak öğrendim.
- **Taslak yazmak:** 1.2 belirsizlikler tablosu, 1.3 test koşulları, 2.1 denklik payları, 2.2 sınır değerleri ve 2 ve 3 değerli BVA farkını gösteren örnek, 2.3 ve 2.4 karar tabloları, 2.5 test durumu tablosu ve 7.2 değerlendirme bölümünün ilk taslaklarını Claude yazdı. TK-02 test koşulunu ve `giris_dk` için DP-01–DP-04 paylarını önce kendim yazdım, Claude düzeltme önerdi.

Belirsizliklerdeki kararları ben verdim: abonelik gece tarifesinden önceliklidir (B-02), giriş ve çıkışın eşit olması geçerlidir (B-03), ondalık sayılar, 1/0 abone değerleri ve `True`/`False` dakika değerleri geçersizdir (B-04–B-06). Claude, test durumlarındaki beklenen sonuçları `sistemler/otopark.py` kodundan değil, yalnızca gereksinimlerden ve bu varsayımlardan hesaplayan bir betikle kontrol etti. Taslakların hepsini okuyup gözden geçirdim, gereken yerlerde değiştirdim.

**Murat Can Akyol (test yöneticisi):** Projede risk analizi, keşif testi, hata raporları ve raporun derlenmesinden sorumluydum. Çalışmamda Anthropic'in Claude modelini (Claude uygulaması) kullandım. Bölümlerimde kendi yaptıklarım ve Claude'dan aldığım yardım şöyle:

- **Risk analizi:** İlk risk listesini elle kendim yazdım; ücretsiz süre, gece tarifesi, abonelik ve süre kademeleri riskleri (R-01–R-04) bu listeden geliyor. Claude maddelerin risk değil test sorusu biçiminde olduğunu ve bazılarının tekrar ettiğini söyleyince listeyi yeniden yazdım. Geçersiz girdi ve kural çakışması risklerini (R-05, R-06) Claude önerdi; son metni, olasılık ve etki puanlarının ilk önerisini ve 6.2 açıklamasının taslağını da Claude hazırladı.
- **Keşif testi:** Oturumu kendim yürüttüm; 16 çağrının hepsini VS Code terminalinde kendim çalıştırdım ve sonuçlarını aldım. Şartnamenin taslağını Claude hazırladı, denediğim alanları ve girdileri Claude önerdi, beklenen sonuçları gereksinimlerden Claude belirledi ve sonuçları yorumlamama yardım etti. Oturum notlarını 4. bileşene Claude aktardı; `kanitlar/kesif_oturumu_tekrar_calistirma.txt` dosyası da oturumdaki çağrıların Claude tarafından bir betikle yeniden çalıştırılmasıyla üretildi.
- **Hata raporları ve değerlendirme:** H-01–H-05 raporlarının taslaklarını Claude, pytest çıktısındaki sonuçlardan ve gereksinimlerden yazdı. 7.2'ye risk analizi ile hataların karşılaştırmasını ekledi.
- **Raporun derlenmesi:** Bölümlerin tamamlanmasını ve eksikleri takip ettim, değişiklikleri GitHub'a gönderdim. Claude raporun bütününü yönergedeki puanlama ölçütlerine göre inceledi; 2.2'deki BVA tablolarına test durumu kimliklerini, 2.4.1'deki kapsama oranlarını ve 5. bileşenin taslağını ekledi.

Yönergeden sorumluluklarımı çıkarırken ve işlerin sırasını planlarken de Claude'a danıştım. Önem derecesi, öncelik ve risk puanlarını savunabilmek için hepsini okuyup gözden geçirdim.

**Onur Uzun (beyaz kutu ve otomasyon sorumlusu):** Çalışmamda Google Antigravity ortamında Gemini modelini kullandım. Aracı şu işler için kullandım:

- **Test otomasyonu:** 2. bileşendeki 54 kara kutu test durumunu (`TD-01`–`TD-54`) `@pytest.mark.parametrize` yapısıyla `tests/test_otopark.py` dosyasına aktarmak, izlenebilirlik etiketlerini (`TD-xx / Gx`) düzenlemek ve geçersiz girdiler için `pytest.raises(ValueError)` yapısını kurmak.
- **Beyaz kutu analizi ve ek testler:** `sistemler/otopark.py` kodunu satır satır inceleyerek `coverage.py` raporunda ayrı dal olarak görünmeyen bileşik `or` alt-koşullarını (`TD-60`, `TD-61`) ve koşul sırası etkileşimlerini (`TD-62`, `TD-63`) belirlemek.
- **Raporlama ve doğrulama:** `rapor/03_beyaz_kutu.md` (3.1–3.4) taslağını oluşturmak, %100 dal kapsamasına rağmen bulunmayan hatalar üzerine teknik yorumu yapılandırmak ve teslim öncesi rapor/kanıt tutarlılığını kontrol etmek.

Tüm beklenen sonuçların `sistemler/otopark.py` kodundan değil gereksinimlerden (`G1`–`G5`) ve belirsizlik varsayımlarından (`B-01`–`B-06`) alınmasını sağladım. Testleri ve kapsama ölçümlerini (`pytest`, `coverage run`, `coverage report`, `coverage html`) kendi bilgisayarımda çalıştırıp çıktıları `kanitlar/` ve `kapsama/` klasörlerine kaydettim; başarısız olan 7 testin nedenlerini ve %100 dal kapsaması yorumunu savunabilmek için tek tek inceleyip doğruladım.

## İçindekiler

1. Test esası ve test koşulları
2. Kara kutu test tasarımı
3. Beyaz kutu testleri ve kapsama
4. Keşif testi
5. Kullanıcı hikâyesi ve kabul kriterleri
6. Risk analizi
7. Hata raporları ve değerlendirme
