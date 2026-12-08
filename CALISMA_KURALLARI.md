# Çalışma Kuralları

## Sistem kodu

- `sistemler/` klasörüne dokunulmaz. Kod değiştirilmez, düzeltilmez, içine yorum eklenmez (yönerge kuralı).

## Git akışı

- Çalışmaya başlamadan önce `git pull`, bitirince `git push`.
- Branch ya da pull request kullanmıyoruz; herkes doğrudan `main` dalında çalışır.

## Dosya sahipliği

- Herkes kendi rapor dosyasında çalışır; başkasının dosyasını değiştirmeden önce haber verir.
- `tests/test_otopark.py` dosyasını yalnızca beyaz kutu ve otomasyon sorumlusu düzenler.
- Keşif testinden çıkan testler gerekirse ayrı bir `tests/test_otopark_kesif.py` dosyasına yazılır.

## Commit mesajları

- Commit mesajlarında ilgili TD/H kimliği geçer. Örnek: `TD-12..TD-18 BVA testleri eklendi`, `H-03 hata raporu yazıldı`.

## Beklenen sonuçlar

- Beklenen sonuçlar her zaman gereksinimden alınır, koddan değil.
- Bir test başarısız olduğunda hata raporu yazmadan önce gereksinim tekrar okunur.

## Rapor

- Rapor `rapor/` klasöründeki `.md` dosyalarında yazılır.
- `rapor.pdf` her değişiklikte commit edilmez, yalnızca teslimden önce üretilip ana klasöre konur.
- 3. haftada bir deneme PDF'i alınır ve geniş tabloların sayfaya sığıp sığmadığı kontrol edilir.

## Gizlilik

- Repo private kalır. Başka gruplarla paylaşım kopya sayılır.
