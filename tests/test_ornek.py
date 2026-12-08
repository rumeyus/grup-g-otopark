"""pytest kullanım örneği. Kendi testleriniz için bu dosyayı şablon olarak kullanın.

Örnekteki fonksiyon ödevdeki sistemlerden biri değildir; yalnızca yazım biçimini gösterir.
"""
import pytest


def indirimli_fiyat(fiyat, oran):
    """Örnek fonksiyon: oran 0-50 arasında olmalı."""
    if not (0 <= oran <= 50):
        raise ValueError("Oran 0-50 aralığında olmalıdır")
    return round(fiyat * (100 - oran) / 100, 2)


def test_TD01_indirimsiz():
    """TD-01 / G1: oran 0 ise fiyat değişmez."""
    assert indirimli_fiyat(100, 0) == 100


# Birden fazla değeri tek testte denemek için parametrize kullanın.
# Sınır değer analizinde her değeri ayrı bir satır olarak yazmak raporla eşleştirmeyi kolaylaştırır.
@pytest.mark.parametrize("td, oran, beklenen", [
    ("TD-02", 1, 99.0),
    ("TD-03", 49, 51.0),
    ("TD-04", 50, 50.0),
])
def test_gecerli_oranlar(td, oran, beklenen):
    assert indirimli_fiyat(100, oran) == beklenen


# Geçersiz girdilerde hata beklendiğini pytest.raises ile test edin.
@pytest.mark.parametrize("td, oran", [("TD-05", -1), ("TD-06", 51)])
def test_gecersiz_oranlar(td, oran):
    with pytest.raises(ValueError):
        indirimli_fiyat(100, oran)


# Durum içeren sistemlerde bir test, bir olay dizisi uygular ve sonundaki durumu kontrol eder:
#
#   def test_TD10_dizi():
#       nesne = Sinif()
#       nesne.olay_a()
#       nesne.olay_b()
#       assert nesne.durum == "BEKLENEN_DURUM"
