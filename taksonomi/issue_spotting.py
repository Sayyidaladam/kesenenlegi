#!/usr/bin/env python3
"""Issue spotting kata kunci untuk taksonomi masalah hukum Kesenen Legi.

Algoritma (hasil peninjauan AI putaran 1, 5 Desember 2026):

1. Normalisasi cerita ke huruf kecil.
2. Cocokkan setiap frasa ``kata_kunci`` sub-isu sebagai frasa berbatas
   kata (bukan substring bebas), sehingga "rups" tidak cocok di dalam
   "korupsi" dan "kk" tidak cocok di dalam "jkk".
3. Untuk satu sub-isu, frasa yang cocok diurutkan dari yang terpanjang;
   frasa yang tumpang tindih dengan frasa yang sudah diterima tidak
   dihitung lagi (mencegah penghitungan ganda frasa bersarang seperti
   "barang tidak dikirim" + "tidak dikirim").
4. Skor sub-isu = (jumlah frasa diterima, total karakter frasa).
   Urutan hasil: skor tertinggi; seri diputus oleh kode terkecil agar
   deterministik.
5. Keluaran bersifat multi-label: semua sub-isu berskor >= 1
   dikembalikan terurut. Pasangan tumpang tindih yang dikenal (mis.
   KDRT pada KEL-05-01 dan PID-01-02) keduanya tampil bila keduanya
   cocok, karena keduanya jalur yang sah.
6. Aturan prioritas penyalahgunaan identitas: bila frasa
   penyalahgunaan identitas cocok pada DIG-01-02, sub-isu itu
   didahulukan atas KON-04-01 dan KEU-03-01, karena akar masalahnya
   adalah penyalahgunaan data, bukan penagihannya.

Ini garis dasar transparan untuk memilah cerita warga, bukan pengganti
penilaian advokat. Kata kunci dan forum divalidasi terpisah; lihat
``riset/validasi-praktisi.md`` dan ``riset/validasi-ai.md``.
"""

import csv
import pathlib
import re

CSV_PATH = pathlib.Path(__file__).parent / "taksonomi-masalah-hukum.csv"

# Sub-isu yang mengalah pada DIG-01-02 bila penyalahgunaan identitas cocok.
PRIORITAS_IDENTITAS = ("KON-04-01", "KEU-03-01")


def muat_subisu(path=CSV_PATH):
    with open(path, encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r["level"] == "3"]


def _pola(frasa):
    return re.compile(r"(?<![a-z0-9])" + re.escape(frasa) + r"(?![a-z0-9])")


def _cocok(teks, frasa_list):
    """Kembalikan frasa yang cocok, terpanjang dulu, tanpa tumpang tindih."""
    temuan = []
    for frasa in frasa_list:
        for m in _pola(frasa).finditer(teks):
            temuan.append((m.start(), m.end(), frasa))
    temuan.sort(key=lambda t: (-(t[1] - t[0]), t[0]))
    diterima, rentang = [], []
    for awal, akhir, frasa in temuan:
        if any(awal < b and akhir > a for a, b in rentang):
            continue
        diterima.append(frasa)
        rentang.append((awal, akhir))
    return diterima


def peringkat(teks, subisu=None):
    """Daftar (kode, frasa_cocok) terurut untuk sebuah cerita warga."""
    if subisu is None:
        subisu = muat_subisu()
    t = teks.lower()
    hasil = []
    for r in subisu:
        frasa = [k.strip() for k in r["kata_kunci"].split(";") if k.strip()]
        cocok = _cocok(t, frasa)
        if cocok:
            hasil.append((r["kode"], cocok))
    hasil.sort(key=lambda h: (-len(h[1]), -sum(len(f) for f in h[1]), h[0]))
    kode_list = [h[0] for h in hasil]
    if "DIG-01-02" in kode_list:
        idx = kode_list.index("DIG-01-02")
        if any(k in kode_list[:idx] for k in PRIORITAS_IDENTITAS):
            hasil.insert(0, hasil.pop(idx))
    return hasil


def bidang_teratas(teks, subisu=None):
    hasil = peringkat(teks, subisu)
    return hasil[0][0].split("-")[0] if hasil else None
