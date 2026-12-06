"""Uji hold-out kueri pencarian otak (korpus dibekukan).

Menjalankan korpus_holdout_kueri.json satu kali terhadap indeks
semantik otak/ dan melaporkan: tepat-1, benar dalam tiga teratas,
serta skor teratas kueri di luar korpus. Hasil putaran ini tidak
dipakai mengubah indeks, dokumen, atau frasa pada putaran yang
sama; perbaikan apa pun adalah putaran berikutnya yang terpisah.

Jalankan: python3 tests/otak/uji_holdout_kueri.py
"""
import json
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(AKAR / "otak"))
from pencarian_semantik import PencarianOtak  # noqa: E402


def main():
    berkas = sys.argv[1] if len(sys.argv) > 1 else "korpus_holdout_kueri.json"
    korpus = json.loads((Path(__file__).parent / berkas).read_text(
        encoding="utf-8"))
    pencarian = PencarianOtak()
    tepat1 = tiga = total = 0
    baris = []
    for k in korpus["kueri"]:
        hasil = pencarian.cari(k["teks"], k=3)
        ids = [h["id"] for h in hasil]
        if k["harapan"]:
            total += 1
            ok1 = ids[0] in k["harapan"]
            ok3 = bool(set(ids) & set(k["harapan"]))
            tepat1 += ok1
            tiga += ok3
            baris.append(f"{k['kode']} tepat1={'ya' if ok1 else 'tidak'} "
                         f"tiga={'ya' if ok3 else 'tidak'} -> {ids}")
        else:
            baris.append(f"{k['kode']} LUAR KORPUS skor teratas "
                         f"{hasil[0]['skor']:.3f} "
                         f"di_luar_korpus={hasil[0]['di_luar_korpus']} "
                         f"-> {ids}")
    print("\n".join(baris))
    print(f"\nDalam korpus: {total} kueri | tepat-1 {tepat1}/{total} "
          f"| tiga teratas {tiga}/{total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
