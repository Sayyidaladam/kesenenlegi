"""Uji hold-out kata kunci taksonomi.

Menjalankan korpus hold-out (kasus nyata yang tidak dipakai menyusun
kata kunci) terhadap taksonomi/taksonomi-masalah-hukum.csv memakai
algoritma acuan lab di taksonomi/issue_spotting.py (pencocokan frasa
berbatas kata, frasa terpanjang menang, multi-label, prioritas
penyalahgunaan identitas). Bidang sub-isu teratas adalah prediksi;
sub-isu lain yang ikut cocok dicatat sebagai kandidat multi-label.

Aturan hold-out: jangan mengubah kata kunci berdasarkan kegagalan di
sini lalu mengklaim hasil yang sama sebagai validasi. Perbaikan kata
kunci memerlukan korpus hold-out baru.

Catatan v0.2 (5 Desember 2026): taksonomi berubah sesudah korpus ini
dibekukan karena peninjauan AI putaran 1 yang independen dari korpus
ini (lihat riset/validasi-ai.md). Hasil uji di bawah karenanya
mengukur generalisasi v0.2; kegagalan yang tersisa adalah temuan
untuk putaran berikutnya dan memerlukan korpus hold-out baru sebelum
diklaim sebagai validasi.
"""
import json
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(AKAR / "taksonomi"))
from issue_spotting import muat_subisu, peringkat  # noqa: E402

KORPUS = Path(__file__).with_name("korpus_holdout.json")


def main():
    subisu = muat_subisu()
    korpus = json.loads(KORPUS.read_text(encoding="utf-8"))
    lulus = 0
    for kasus in korpus["kasus"]:
        hasil = peringkat(kasus["teks"], subisu)
        teratas = hasil[0][0] if hasil else None
        pred = teratas.split("-")[0] if teratas else None
        ok = pred == kasus["bidang"]
        lulus += ok
        kandidat = [(k, f) for k, f in hasil[:3]]
        print(
            f'{kasus["id"]} harap {kasus["bidang"]} prediksi {pred} '
            f'({"SESUAI" if ok else "TIDAK SESUAI"}) kandidat={kandidat}'
        )
    total = len(korpus["kasus"])
    print(f"TOTAL {lulus}/{total}")
    return 0 if lulus == total else 1


if __name__ == "__main__":
    sys.exit(main())
