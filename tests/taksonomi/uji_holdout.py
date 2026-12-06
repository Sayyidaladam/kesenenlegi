"""Uji hold-out kata kunci taksonomi.

Menjalankan korpus hold-out (kasus nyata yang tidak dipakai menyusun
kata kunci) terhadap pengklasifikasi acuan lab
(``taksonomi/issue_spotting.py`` melalui ``pengklasifikasi.py``).
Bidang dengan skor tertinggi adalah prediksi.

Aturan hold-out: jangan mengubah kata kunci berdasarkan kegagalan di
sini lalu mengklaim hasil yang sama sebagai validasi. Perbaikan kata
kunci memerlukan korpus hold-out baru.

Catatan v0.2 (5 Desember 2026): taksonomi berubah sesudah korpus v1
dan v2 dibekukan, karena peninjauan AI putaran 1 yang independen dari
kedua korpus itu (lihat riset/validasi-ai.md). Hasil uji terhadap
korpus lama karenanya mengukur generalisasi v0.2; kegagalan yang
tersisa adalah temuan untuk putaran berikutnya dan memerlukan korpus
hold-out baru (v3) sebelum diklaim sebagai validasi.

Pemakaian: python3 tests/taksonomi/uji_holdout.py [korpus.json]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from pengklasifikasi import muat_kata_kunci, prediksi


def main():
    bidang, kata = muat_kata_kunci()
    berkas = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("korpus_holdout.json")
    korpus = json.loads(berkas.read_text(encoding="utf-8"))
    lulus = 0
    for kasus in korpus["kasus"]:
        pred, skor, cocok, pemenang = prediksi(kasus["teks"], kata)
        ok = pred == kasus["bidang"]
        lulus += ok
        seri = " SERI:" + ",".join(pemenang) if len(pemenang) > 1 else ""
        print(
            f'{kasus["id"]} harap {kasus["bidang"]} ({bidang[kasus["bidang"]]}) '
            f'prediksi {pred} skor {skor:.1f} {"SESUAI" if ok else "TIDAK SESUAI"}{seri} '
            f'cocok={[c[0] for c in cocok]}'
        )
    total = len(korpus["kasus"])
    print(f"TOTAL {lulus}/{total}")
    return 0 if lulus == total else 1


if __name__ == "__main__":
    sys.exit(main())
