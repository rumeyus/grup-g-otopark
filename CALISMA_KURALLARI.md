# Çalışma Kuralları

## Sistem kodu

- `sistemler/` klasörüne dokunulmaz. Kod değiştirilmez, düzeltilmez, içine yorum eklenmez (yönerge kuralı).

## Git akışı

- Çalışmaya başlamadan önce `git pull`, bitirince `git push`.
- Branch ya da pull request kullanmıyoruz; herkes doğrudan `main` dalında çalışır.

## Roller ve görevler

| Üye | Rol | Görevler | Bölüm |
|---|---|---|---|
| Tahir Taş | Kara kutu sorumlusu | Test esası ve test koşulları; denklik payları, sınır değer analizi, karar tablosu 1 ve 2, test durumları, denklik payı kapsama oranı | 1, 2 |
| Onur Uzun | Beyaz kutu ve otomasyon sorumlusu | Test durumlarını pytest ile kodlamak; ifade ve dal kapsamasını ölçmek; eksik dallar için ek testler; %100 dal kapsaması yorumu; test ve kapsama kanıtları | 3 |
| Murat Can Akyol | Test yöneticisi | Risk analizi ve önceliklendirme; keşif testi şartnamesi ve oturumu; hata raporları; değerlendirme raporunun derlenmesi | 4, 6, 7 |

Herkes birlikte: yapay zekâ kullanımı paragrafı (her üye kendi kullandığı aracı yazar), değerlendirmede kendi tekniğinin ne bulduğu, savunma hazırlığı (her soru her üyeye sorulabilir).

## Dosya sahipliği

- Herkes kendi rapor dosyasında çalışır; başkasının dosyasını değiştirmeden önce haber verir.

| Dosya / klasör | Sahibi |
|---|---|
| `rapor/01_test_esasi.md`, `rapor/02_kara_kutu.md` | Tahir |
| `rapor/03_beyaz_kutu.md`, `tests/test_otopark.py`, `kapsama/` | Onur |
| `rapor/04_kesif_testi.md`, `rapor/06_risk_analizi.md`, `rapor/07_hata_raporlari.md` | Murat |
| `tests/test_otopark_kesif.py` (keşif testinden çıkan testler, gerekirse açılır) | Murat |
| `kanitlar/` | Herkes kendi kanıtını koyar; dosya adında ilgili TD-xx veya H-xx geçer |

## Kimlik aralıkları

Aynı kimliğin iki kez kullanılmaması için kimlikler şu aralıklarda verilir:

| Kimlik | Kim verir | Aralık |
|---|---|---|
| TK-xx (test koşulu) | Tahir | TK-01'den başlar |
| TD-xx (kara kutu test durumları) | Tahir | TD-01 – TD-59 |
| TD-xx (kapsama için ek testler) | Onur | TD-60 – TD-79 |
| TD-xx (keşiften çıkan testler) | Murat | TD-80 ve sonrası |
| H-xx (hata raporu) | Murat | H-01'den başlar |
| R-xx (risk) | Murat | R-01'den başlar |

## Commit mesajları

- Commit mesajlarında ilgili TD/H kimliği geçer. Örnek: `TD-12..TD-18 BVA testleri eklendi`, `H-03 hata raporu yazıldı`.

## Beklenen sonuçlar

- Beklenen sonuçlar her zaman gereksinimden alınır, koddan değil.
- Bir test başarısız olduğunda hata raporu yazmadan önce gereksinim tekrar okunur.

## Rapor

- Rapor `rapor/` klasöründeki `.md` dosyalarında yazılır.
- `rapor.pdf` her değişiklikte commit edilmez, yalnızca teslimden önce üretilip ana klasöre konur.

## Gizlilik

- Repo private kalır. Başka gruplarla paylaşım kopya sayılır.
