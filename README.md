# Grup G – Sistem 7: Otopark Ücreti

YZG3001 Yazılım Testi dönem ödevi (Mini Test Projesi) için grubumuzun çalışma reposu. Çalışma kuralları için [CALISMA_KURALLARI.md](CALISMA_KURALLARI.md) dosyasına bakın.

**Teslim dosyası:** [Grup_G_Otopark.zip](Grup_G_Otopark.zip) (rapor, testler, kapsama raporu ve kanıtlar). Raporu doğrudan okumak için: [rapor.pdf](rapor.pdf).

## Klasörler

```
sistemler/otopark.py   Test edilen kod (DOKUNULMAZ)
conftest.py            sistemler/ klasörünü import yoluna ekler (verilen dosya)
.coveragerc            Kapsama ayarları (HTML raporu kapsama/ içine yazılır)
tests/                 pytest testleri                         -> teslim
rapor/                 Raporun 7 bileşeni, her biri ayrı .md dosyası
rapor/gorseller/       Rapordaki görseller
kapsama/               Kapsama raporunun HTML çıktısı            -> teslim
kanitlar/              Yürütme ve hata kanıtları                 -> teslim
rapor.pdf              rapor/ dosyalarından üretilen rapor       -> teslim
Grup_G_Otopark.zip     Teslim edilen zip dosyası
```

## Kurulum

Python 3.10 veya üstü gerekir.

```
pip install pytest coverage
```

Windows'ta `pytest` veya `coverage` komutu "bulunamadı" hatası verirse komutların başına `python -m` ekleyin: `python -m pytest -v`, `python -m coverage run -m pytest` gibi.

## Testleri çalıştırma

Repo ana klasöründeyken:

```
pytest -v
```

## Kapsama ölçümü

```
coverage run -m pytest
coverage report
coverage html
```

Ayarlar `.coveragerc` dosyasındadır: yalnızca `sistemler/otopark.py` ölçülür, dal kapsaması açıktır (`--branch`), `coverage report` kapsanmayan satırları (`Missing`) gösterir ve `coverage html` raporu doğrudan `kapsama/` klasörüne yazar. Ayrıca kopyalamaya gerek yoktur.

## Teslim

Yönergeye göre teslim tek bir `.zip` dosyasıdır ve şunları içerir:

- `rapor.pdf`: `rapor/` klasöründeki 7 bileşen, bileşen numaralarıyla başlıklandırılmış (`00_kapak.md` … `07_hata_raporlari.md` sırasıyla)
- `tests/`: çalıştırılabilir pytest testleri
- `kapsama/`: kapsama raporunun HTML çıktısı veya ekran görüntüsü
- `kanitlar/`: yürütme ve hata kanıtı olan ekran görüntüleri veya terminal çıktıları

### Teslimden önce kontrol listesi

- [ ] `rapor/` dosyalarındaki bütün tablolar dolduruldu, `ÖRNEK – silin` satırları silindi
- [ ] Kapaktaki roller ve "Yapay zekâ araçlarının kullanımı" paragrafı yazıldı
- [ ] `pytest -v` çalıştırıldı, çıktısı `kanitlar/` klasörüne kaydedildi
- [ ] `coverage run -m pytest` ve `coverage html` son haliyle çalıştırıldı (`kapsama/` güncel)
- [ ] Her hata raporunun kanıtı `kanitlar/` klasöründe
- [ ] `rapor.pdf` ana klasörde
- [ ] `rapor.pdf`, `tests/`, `kapsama/`, `kanitlar/` tek bir `.zip` dosyasında
