"""Sistem 7: Otopark ücreti testleri (Grup G).

Yazım kuralları:
- Her testin docstring'ine (parametrize kullanıyorsanız her satırın ilk
  değerine) test durumu kimliğini (TD-xx) ve ilgili gereksinimi (Gx) yazın.
  Örnek biçim:  \"\"\"TD-xx / Gx: test koşulunun kısa açıklaması.\"\"\"
- Kimlikler rapor/02_kara_kutu.md içindeki test durumu tablosuyla birebir
  eşleşmelidir.
- Beklenen sonuç her zaman gereksinimden alınır, koddan değil.
- Geçersiz girdilerde ValueError beklendiğini pytest.raises ile test edin.
- Yazım biçimi için tests/test_ornek.py dosyasına bakın.
"""
import pytest

from otopark import otopark_ucreti


# ---------------------------------------------------------------------------
# Denklik payları ve Sınır değer analizi (2 değerli ve 3 değerli BVA - geçerli)
# Not: Geçerli BVA testleri aynı zamanda DP-02, DP-03, DP-09, DP-15, DP-19..DP-23
# denklik paylarını, Karar Tablosu 1 (KT1-B, KT1-C, KT1-D) ve Karar Tablosu 2
# (KT2-A..KT2-D) kurallarını kapsar.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "td, giris_dk, cikis_dk, abone, beklenen",
    [
        # giris_dk sınırları (0, 1319, 1320, 1439)
        ("TD-02 / G1, G5", 0, 600, False, 180),
        ("TD-03 / G1, G5", 1, 600, False, 180),
        ("TD-04 / G4, G5", 1318, 1400, False, 80),
        ("TD-05 / G4, G5", 1319, 1400, False, 80),
        ("TD-06 / G4", 1320, 1400, False, 60),
        ("TD-07 / G4", 1321, 1400, False, 60),
        ("TD-08 / G3", 1438, 1439, False, 0),
        ("TD-09 / G1, G3", 1439, 1439, False, 0),
        # cikis_dk sınırları (0, 1439)
        ("TD-12 / G1, G3", 0, 0, False, 0),
        ("TD-13 / G3", 0, 1, False, 0),
        ("TD-14 / G1, G5", 600, 1438, False, 180),
        ("TD-15 / G1, G5", 600, 1439, False, 180),
        # süre sınırları: 0, 15 | 16 (G3 ve 1. kademe)
        ("TD-18 / G1, G3", 600, 600, False, 0),
        ("TD-19 / G3", 600, 601, False, 0),
        ("TD-20 / G3", 600, 614, False, 0),
        ("TD-21 / G3", 600, 615, False, 0),
        ("TD-22 / G2, G5", 600, 616, False, 50),
        ("TD-23 / G5", 600, 617, False, 50),
        # süre sınırları: 60 | 61 (1. ve 2. kademe)
        ("TD-24 / G5", 600, 659, False, 50),
        ("TD-25 / G5", 600, 660, False, 50),
        ("TD-26 / G5", 600, 661, False, 80),
        ("TD-27 / G5", 600, 662, False, 80),
        # süre sınırları: 180 | 181 (2. ve 3. kademe)
        ("TD-28 / G5", 600, 779, False, 80),
        ("TD-29 / G5", 600, 780, False, 80),
        ("TD-30 / G5", 600, 781, False, 120),
        ("TD-31 / G5", 600, 782, False, 120),
        # süre sınırları: 360 | 361 (3. kademe ve günlük tavan)
        ("TD-32 / G5", 600, 959, False, 120),
        ("TD-33 / G5", 600, 960, False, 120),
        ("TD-34 / G5", 600, 961, False, 180),
        ("TD-35 / G5", 600, 962, False, 180),
        # süre üst ucu (1438, 1439)
        ("TD-36 / G5", 0, 1438, False, 180),
        ("TD-37 / G5", 0, 1439, False, 180),
    ],
)
def test_bva_ve_kademeler_gecerli(td, giris_dk, cikis_dk, abone, beklenen):
    """TD-02..TD-37 (geçerli) / G1, G2, G3, G4, G5: BVA, denklik payları ve karar tablosu testleri."""
    assert otopark_ucreti(giris_dk, cikis_dk, abone) == beklenen


# ---------------------------------------------------------------------------
# Karar tablosu 1 (abone ve gece kısa süre ek kuralları)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "td, giris_dk, cikis_dk, abone, beklenen",
    [
        ("TD-52 / G2", 1350, 1410, True, 0),   # KT1-A (kural 1), DP-14, B-02: abone gece 15 dk üstü
        ("TD-53 / G2", 600, 660, True, 0),     # KT1-A (kural 3), DP-14: abone gündüz
        ("TD-54 / G3", 1350, 1360, False, 0),  # KT1-C (kural 6): gece girişi, süre 10 dk
    ],
)
def test_karar_tablosu_1_ek_kurallar(td, giris_dk, cikis_dk, abone, beklenen):
    """TD-52..TD-54 / G2, G3: Karar Tablosu 1 abone ve gece kısa süre kuralları."""
    assert otopark_ucreti(giris_dk, cikis_dk, abone) == beklenen


# ---------------------------------------------------------------------------
# Geçersiz girdiler (ValueError beklenir)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "td, giris_dk, cikis_dk, abone",
    [
        # Aralık dışı ve çıkış < giriş (BVA + DP-01, DP-04, DP-08, DP-10, DP-18)
        ("TD-01 / G1", -1, 600, False),
        ("TD-10 / G1", 1440, 1439, False),
        ("TD-11 / G1", 0, -1, False),
        ("TD-16 / G1", 600, 1440, False),
        ("TD-17 / G1", 600, 599, False),
        # giris_dk tip hataları (DP-05, DP-06, DP-07)
        ("TD-38 / G1", 600.5, 660, False),
        ("TD-39 / G1", 600.0, 660, False),
        ("TD-40 / G1", True, 660, False),
        ("TD-41 / G1", "600", 660, False),
        ("TD-42 / G1", None, 660, False),
        # cikis_dk tip hataları (DP-11, DP-12, DP-13)
        ("TD-43 / G1", 600, 660.5, False),
        ("TD-44 / G1", 600, 660.0, False),
        ("TD-45 / G1", 0, True, False),
        ("TD-46 / G1", 600, "660", False),
        ("TD-47 / G1", 600, None, False),
        # abone tip hataları (DP-16, DP-17)
        ("TD-48 / G2", 600, 660, 1),
        ("TD-49 / G2", 600, 660, 0),
        ("TD-50 / G2", 600, 660, "evet"),
        ("TD-51 / G2", 600, 660, None),
    ],
)
def test_gecersiz_girdiler(td, giris_dk, cikis_dk, abone):
    """TD-01, TD-10, TD-11, TD-16, TD-17, TD-38..TD-51 / G1, G2: Geçersiz girdilerde ValueError beklenir."""
    with pytest.raises(ValueError):
        otopark_ucreti(giris_dk, cikis_dk, abone)


# ---------------------------------------------------------------------------
# Kapsama için ek testler (eksik dallar / beyaz kutu alt-koşul incelemesi;
# rapor/03_beyaz_kutu.md tablosuyla eşleşir)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "td, giris_dk, cikis_dk, abone",
    [
        ("TD-60 / G1", False, 660, False),  # B-06: giris_dk=False, satır 11 isinstance(deger, bool) alt koşulu
        ("TD-61 / G1", 0, False, False),    # B-06: cikis_dk=False, satır 11 isinstance(deger, bool) alt koşulu
    ],
)
def test_beyaz_kutu_ek_gecersiz(td, giris_dk, cikis_dk, abone):
    """TD-60..TD-61 / G1: Satır 11 bileşik koşulundaki bool=False alt durumları."""
    with pytest.raises(ValueError):
        otopark_ucreti(giris_dk, cikis_dk, abone)


@pytest.mark.parametrize(
    "td, giris_dk, cikis_dk, abone, beklenen",
    [
        ("TD-62 / G2, G4", 1320, 1400, True, 0),  # G2, B-02: abone tam 22:00 sınırında giriş (satır 26-28 etkileşimi)
        ("TD-63 / G2, G3", 600, 610, True, 0),    # G2, G3: abone 15 dk altı süre (satır 24 erken dönüş etkileşimi)
    ],
)
def test_beyaz_kutu_ek_gecerli(td, giris_dk, cikis_dk, abone, beklenen):
    """TD-62..TD-63 / G2, G3, G4: Satır 24, 26 ve 28 dal etkileşimlerini doğrulayan ek testler."""
    assert otopark_ucreti(giris_dk, cikis_dk, abone) == beklenen
