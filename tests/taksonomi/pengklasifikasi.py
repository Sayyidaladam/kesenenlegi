"""Pengklasifikasi issue spotting berbasis kata kunci taksonomi.

Implementasi acuan kini tinggal di ``taksonomi/issue_spotting.py``
(gabungan stemming + pembobotan generik dari putaran perbaikan kata
kunci 5 Desember 2026 dengan pencocokan berbatas kata, frasa
terpanjang, multi-label, dan prioritas penyalahgunaan identitas dari
peninjauan AI putaran 1). Berkas ini mempertahankan antarmuka lama
``muat_kata_kunci``/``prediksi`` untuk uji hold-out.
"""
import csv
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(AKAR / "taksonomi"))
from issue_spotting import muat_subisu, peringkat, skor_frasa  # noqa: E402


def muat_kata_kunci():
    rows = list(csv.DictReader((AKAR / "taksonomi" / "taksonomi-masalah-hukum.csv").open(encoding="utf-8")))
    bidang = {r["kode"]: r["label_id"] for r in rows if r["level"] == "1"}
    return bidang, muat_subisu()


def prediksi(teks, subisu):
    hasil = peringkat(teks, subisu)
    if not hasil:
        return None, 0.0, [], []
    skor_bidang = {}
    cocok = []
    for kode, frasa in hasil:
        b = kode.split("-")[0]
        skor_bidang[b] = skor_bidang.get(b, 0.0) + skor_frasa(frasa)
        cocok.extend((f, kode, skor_frasa([f])) for f in frasa)
    teratas = hasil[0][0].split("-")[0]
    tertinggi = skor_bidang[teratas]
    pemenang = [b for b, s in skor_bidang.items() if abs(s - tertinggi) < 1e-9]
    return teratas, tertinggi, cocok, pemenang
