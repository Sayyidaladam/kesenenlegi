"""Uji hold-out kata kunci taksonomi.

Menjalankan korpus hold-out (kasus nyata yang tidak dipakai menyusun
kata kunci) terhadap taksonomi/taksonomi-masalah-hukum.csv dengan
pencocokan frasa berbatas kata. Bidang dengan skor tertinggi adalah
prediksi; seri dimenangkan bidang yang cocok lebih dulu menurut urutan
CSV dan dicatat sebagai seri.

Aturan hold-out: jangan mengubah kata kunci berdasarkan kegagalan di
sini lalu mengklaim hasil yang sama sebagai validasi. Perbaikan kata
kunci memerlukan korpus hold-out baru.
"""
import csv
import json
import re
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parents[2]
TAKSONOMI = AKAR / "taksonomi" / "taksonomi-masalah-hukum.csv"
KORPUS = Path(__file__).with_name("korpus_holdout.json")


def muat_kata_kunci():
    rows = list(csv.DictReader(TAKSONOMI.open(encoding="utf-8")))
    bidang = {r["kode"]: r["label_id"] for r in rows if r["level"] == "1"}
    kata = []
    for r in rows:
        if r["kata_kunci"]:
            for frasa in r["kata_kunci"].split(";"):
                frasa = frasa.strip().lower()
                if frasa:
                    kata.append((frasa, r["kode"], r["kode"].split("-")[0]))
    return bidang, kata


def prediksi(teks, kata):
    t = teks.lower()
    skor = {}
    cocok = []
    for frasa, kode, b in kata:
        if re.search(r"(?<![a-z])" + re.escape(frasa) + r"(?![a-z])", t):
            skor[b] = skor.get(b, 0) + 1
            cocok.append((frasa, kode))
    if not skor:
        return None, 0, cocok, []
    tertinggi = max(skor.values())
    pemenang = [b for b, s in skor.items() if s == tertinggi]
    return pemenang[0], tertinggi, cocok, pemenang


def main():
    bidang, kata = muat_kata_kunci()
    korpus = json.loads(KORPUS.read_text(encoding="utf-8"))
    lulus = 0
    for kasus in korpus["kasus"]:
        pred, skor, cocok, pemenang = prediksi(kasus["teks"], kata)
        ok = pred == kasus["bidang"]
        lulus += ok
        seri = " SERI:" + ",".join(pemenang) if len(pemenang) > 1 else ""
        print(
            f'{kasus["id"]} harap {kasus["bidang"]} ({bidang[kasus["bidang"]]}) '
            f'prediksi {pred} skor {skor} {"SESUAI" if ok else "TIDAK SESUAI"}{seri} '
            f'cocok={cocok}'
        )
    total = len(korpus["kasus"])
    print(f"TOTAL {lulus}/{total}")
    return 0 if lulus == total else 1


if __name__ == "__main__":
    sys.exit(main())
