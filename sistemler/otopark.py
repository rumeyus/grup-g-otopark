"""Sistem 7: Otopark ücreti."""

UCRETSIZ_SURE = 15
GECE_BASLANGIC = 22 * 60
GECE_TARIFESI = 60
KADEMELER = [(60, 50), (179, 80), (360, 120)]
GUNLUK_TAVAN = 180


def _dakika_dogrula(deger, ad):
    if isinstance(deger, bool) or not isinstance(deger, int) or not (0 <= deger <= 1439):
        raise ValueError(f"{ad} 0-1439 aralığında tam sayı olmalıdır")


def otopark_ucreti(giris_dk, cikis_dk, abone):
    _dakika_dogrula(giris_dk, "Giriş")
    _dakika_dogrula(cikis_dk, "Çıkış")
    if cikis_dk <= giris_dk:
        raise ValueError("Çıkış girişten önce olamaz")
    if not isinstance(abone, bool):
        raise ValueError("Abone bilgisi True/False olmalıdır")

    sure = cikis_dk - giris_dk
    if sure < UCRETSIZ_SURE:
        return 0
    if giris_dk > GECE_BASLANGIC:
        return GECE_TARIFESI
    if abone:
        return 0
    for ust_sinir, ucret in KADEMELER:
        if sure <= ust_sinir:
            return ucret
    return GUNLUK_TAVAN
