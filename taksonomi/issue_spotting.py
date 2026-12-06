#!/usr/bin/env python3
"""Issue spotting kata kunci untuk taksonomi masalah hukum Kesenen Legi.

Algoritma acuan lab (gabungan putaran perbaikan kata kunci dan
peninjauan AI putaran 1, 5 Desember 2026):

1. Normalisasi cerita ke huruf kecil dan lucuti tanda baca.
2. Stemming sederhana bahasa Indonesia pada kata kunci dan teks:
   awalan/akhiran umum dilucuti sehingga "menghibahkan" cocok dengan
   "hibah" dan "uang lemburnya" cocok dengan "lembur".
3. Cocokkan frasa kata kunci (dalam bentuk stem) sebagai frasa
   berbatas kata, bukan substring bebas, sehingga "rups" tidak cocok
   di dalam "korupsi".
4. Untuk satu sub-isu, frasa cocok terpanjang menang dan frasa yang
   tumpang tindih tidak dihitung lagi (mencegah penghitungan ganda
   frasa bersarang seperti "barang tidak dikirim" + "tidak dikirim").
5. Skor sub-isu adalah jumlah bobot frasa yang diterima: frasa khas
   berbobot 1,0; kata generik lintas bidang (ganti rugi, tersangka,
   mitra, bocor, ktp, kk, izin, dan sejenisnya) berbobot 0,4 agar
   tidak mengalahkan isyarat khas bidang lain. Seri diputus oleh
   total karakter frasa, lalu kode terkecil, agar deterministik.
6. Keluaran bersifat multi-label: semua sub-isu berskor > 0
   dikembalikan terurut. Pasangan tumpang tindih yang dikenal (mis.
   KDRT pada KEL-05-01 dan PID-01-02) keduanya tampil, karena
   keduanya jalur yang sah.
7. Aturan prioritas penyalahgunaan identitas: bila frasa
   penyalahgunaan identitas cocok pada DIG-01-02, sub-isu itu
   didahulukan atas KON-04-01 dan KEU-03-01, karena akar masalahnya
   adalah penyalahgunaan data, bukan penagihannya.

Ini garis dasar transparan untuk memilah cerita warga, bukan
pengganti pertanyaan klarifikasi dan penilaian advokat. Hasil uji
hold-out kasus nyata menunjukkan langit-langit metode kata kunci;
lihat ``riset/korpus-holdout.md`` dan ``riset/validasi-ai.md``.
"""

import csv
import pathlib
import re

CSV_PATH = pathlib.Path(__file__).parent / "taksonomi-masalah-hukum.csv"

GENERIK = {
    "ganti rugi", "tersangka", "mitra", "bocor", "ktp", "kk",
    "izin", "perjanjian", "utang", "sengketa", "gugatan",
}
BOBOT_GENERIK = 0.4

AWALAN = (
    "meng", "meny", "men", "mem", "me", "peng", "peny", "pen", "pem",
    "pe", "ber", "ter", "di", "ke", "se", "per",
)
AKHIRAN = ("nya", "kan", "lah", "kah", "an", "i", "ku", "mu")

# Sub-isu yang mengalah pada DIG-01-02 bila penyalahgunaan identitas cocok.
PRIORITAS_IDENTITAS = ("KON-04-01", "KEU-03-01")


def stem(kata):
    k = kata
    for akh in AKHIRAN:
        if k.endswith(akh) and len(k) - len(akh) >= 3:
            k = k[: -len(akh)]
            break
    for aw in AWALAN:
        if k.startswith(aw) and len(k) - len(aw) >= 3:
            k = k[len(aw):]
            # pemulihan huruf awal yang luluh: meny->s, men->t, mem->p
            if aw == "meny":
                k = "s" + k
            elif aw == "men" and k[:1] in "aiueo":
                k = "t" + k
            elif aw == "mem" and k[:1] in "aiueo":
                k = "p" + k
            break
    return k


def stem_frasa(frasa):
    return " ".join(stem(w) for w in frasa.split())


def muat_subisu(path=CSV_PATH):
    with open(path, encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r["level"] == "3"]


def _normalisasi(teks):
    t = re.sub(r"[^a-z0-9 ]", " ", teks.lower())
    return " " + re.sub(r"\s+", " ", stem_frasa(t)).strip() + " "


def _cocok(teks_stem, frasa_list):
    """Frasa asli yang cocok (stem), terpanjang dulu, tanpa tumpang tindih."""
    temuan = []
    for frasa in frasa_list:
        pola = re.compile(r"(?<![a-z0-9])" + re.escape(stem_frasa(frasa)) + r"(?![a-z0-9])")
        for m in pola.finditer(teks_stem):
            temuan.append((m.start(), m.end(), frasa))
    temuan.sort(key=lambda t: (-(t[1] - t[0]), t[0]))
    diterima, rentang = [], []
    for awal, akhir, frasa in temuan:
        if any(awal < b and akhir > a for a, b in rentang):
            continue
        diterima.append(frasa)
        rentang.append((awal, akhir))
    return diterima


def skor_frasa(frasa_list):
    return sum(BOBOT_GENERIK if f in GENERIK else 1.0 for f in frasa_list)


def peringkat(teks, subisu=None):
    """Daftar (kode, frasa_cocok) terurut untuk sebuah cerita warga."""
    if subisu is None:
        subisu = muat_subisu()
    t = _normalisasi(teks)
    hasil = []
    for r in subisu:
        frasa = [k.strip().lower() for k in r["kata_kunci"].split(";") if k.strip()]
        cocok = _cocok(t, frasa)
        if cocok:
            hasil.append((r["kode"], cocok))
    hasil.sort(key=lambda h: (-skor_frasa(h[1]), -sum(len(f) for f in h[1]), h[0]))
    kode_list = [h[0] for h in hasil]
    if "DIG-01-02" in kode_list:
        idx = kode_list.index("DIG-01-02")
        if any(k in kode_list[:idx] for k in PRIORITAS_IDENTITAS):
            hasil.insert(0, hasil.pop(idx))
    return hasil


def bidang_teratas(teks, subisu=None):
    hasil = peringkat(teks, subisu)
    return hasil[0][0].split("-")[0] if hasil else None
