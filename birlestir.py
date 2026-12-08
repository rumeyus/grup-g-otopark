"""rapor/0*.md dosyalarını dosya adı sırasıyla rapor/rapor.md içinde birleştirir.

Kullanım (repo ana klasöründe):  python birlestir.py

Çıktı rapor/ klasörüne yazılır; böylece rapor dosyalarındaki
"gorseller/..." gibi göreli görsel yolları birleşik dosyada da çalışır.
"""
from pathlib import Path

KOK = Path(__file__).resolve().parent
RAPOR = KOK / "rapor"
CIKTI = RAPOR / "rapor.md"

# Markdown PDF eklentisi bu satırı sayfa sonu olarak yorumlar; pandoc yok sayar.
SAYFA_SONU = '\n\n<div style="page-break-after: always;"></div>\n\n'


def main():
    dosyalar = sorted(RAPOR.glob("0*.md"))
    if not dosyalar:
        raise SystemExit("rapor/ klasöründe 0*.md dosyası bulunamadı.")
    parcalar = [d.read_text(encoding="utf-8-sig").strip() for d in dosyalar]
    CIKTI.write_text(SAYFA_SONU.join(parcalar) + "\n", encoding="utf-8")
    print(f"{len(dosyalar)} dosya birleştirildi -> {CIKTI.relative_to(KOK)}")
    for d in dosyalar:
        print(f"  - {d.name}")


if __name__ == "__main__":
    main()
