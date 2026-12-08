# Grup G – Sistem 7: Otopark Ücreti

YZG3001 Yazılım Testi dönem ödevi (Mini Test Projesi) için grubumuzun çalışma reposu. Çalışma kuralları için [CALISMA_KURALLARI.md](CALISMA_KURALLARI.md) dosyasına bakın.

## Klasörler

```
sistemler/otopark.py   Test edilen kod (DOKUNULMAZ)
conftest.py            sistemler/ klasörünü import yoluna ekler (verilen dosya)
tests/                 pytest testleri (test_otopark.py bizim testlerimiz)
rapor/                 Raporun 7 bileşeni, her biri ayrı .md dosyası
rapor/gorseller/       Rapordaki görseller (md içinden "gorseller/..." diye atıf)
kapsama/               Teslim için coverage HTML çıktısı
kanitlar/              Yürütme ve hata kanıtları (ekran görüntüsü, terminal çıktısı)
birlestir.py / .bat    rapor/0*.md dosyalarını rapor/rapor.md içinde birleştirir
```

## Kurulum

Python 3.10 veya üstü gerekir.

```
pip install pytest coverage
```

## Testleri çalıştırma

Repo ana klasöründeyken:

```
pytest -v
```

## Kapsama ölçümü

```
coverage run --branch --include=sistemler/otopark.py -m pytest
coverage report -m
coverage html
```

`coverage html` çıktısı `htmlcov/` klasörüne gelir (git'e girmez). Teslimden önce `htmlcov/` içeriği `kapsama/` klasörüne kopyalanır.

## PDF üretme

Önce rapor dosyaları birleştirilir:

```
python birlestir.py
```

Windows'ta `birlestir.bat` dosyasına çift tıklamak da yeterlidir. Çıktı `rapor/rapor.md` dosyasıdır (git'e girmez).

### Yol 1: VS Code "Markdown PDF" eklentisi (yzane)

1. Eklentiyi kurun: VS Code → Extensions → "Markdown PDF" (yayıncı: yzane).
2. `python birlestir.py` ile `rapor/rapor.md` dosyasını üretin.
3. `rapor/rapor.md` dosyasını açın, sağ tık → "Markdown PDF: Export (pdf)".
4. Oluşan `rapor/rapor.pdf` dosyasını repo ana klasörüne `rapor.pdf` olarak taşıyın.

### Yol 2: Pandoc ve xelatex (Türkçe karakter desteği için)

Pandoc ve bir LaTeX dağıtımı (MiKTeX veya TeX Live) kurulu olmalıdır.

```
pandoc rapor/0*.md -o rapor.pdf --pdf-engine=xelatex --toc --resource-path=rapor -V mainfont="Calibri" -V geometry:margin=2.5cm
```

`--resource-path=rapor`, görsellerin `rapor/gorseller/` altında bulunabilmesi için eklenmiştir. PowerShell `rapor/0*.md` kalıbını kendisi genişletmezse önce `python birlestir.py` çalıştırıp `pandoc rapor/rapor.md ...` biçiminde kullanın.

## Teslim paketi

Tek bir `.zip` dosyası:

- `rapor.pdf`
- `tests/`
- `kapsama/`
- `kanitlar/`
