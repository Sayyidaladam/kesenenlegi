"""Pengklasifikasi issue spotting berbasis kata kunci taksonomi.

Putaran perbaikan 5 Desember 2026 (sesudah hold-out v1 10/26):
1. Stemming sederhana bahasa Indonesia: awalan dan akhiran umum
   dilucuti dari kata kunci maupun teks cerita sebelum dicocokkan,
   sehingga "menghibahkan" cocok dengan "hibah" dan "uang lemburnya"
   cocok dengan "lembur".
2. Pembobotan: frasa khas berbobot 1,0; kata generik lintas bidang
   (ganti rugi, tersangka, mitra, bocor, ktp, kk, izin) berbobot 0,4
   agar tidak mengalahkan isyarat khas bidang lain.
3. Kosakata tutur warga ditambahkan ke kata kunci taksonomi
   (gaji tidak dibayar, motor hilang, kpr macet, dan sejenisnya).

Batas metode tetap: ini petunjuk awal issue spotting, bukan pengganti
pertanyaan klarifikasi dan penilaian advokat.
"""
import csv
import re
from pathlib import Path

AKAR = Path(__file__).resolve().parents[2]
TAKSONOMI = AKAR / "taksonomi" / "taksonomi-masalah-hukum.csv"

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


def stem(kata):
    k = kata
    for akh in AKHIRAN:
        if k.endswith(akh) and len(k) - len(akh) >= 3:
            k = k[: -len(akh)]
            break
    for aw in AWALAN:
        if k.startswith(aw) and len(k) - len(aw) >= 3:
            k = k[len(aw):]
            # pemulihan huruf awal yang luluh: meny->s, men->t, mem->p, meng->k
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


def muat_kata_kunci():
    rows = list(csv.DictReader(TAKSONOMI.open(encoding="utf-8")))
    bidang = {r["kode"]: r["label_id"] for r in rows if r["level"] == "1"}
    kata = []
    for r in rows:
        if r["kata_kunci"]:
            for frasa in r["kata_kunci"].split(";"):
                frasa = frasa.strip().lower()
                if frasa:
                    bobot = BOBOT_GENERIK if frasa in GENERIK else 1.0
                    kata.append((stem_frasa(frasa), frasa, r["kode"],
                                 r["kode"].split("-")[0], bobot))
    return bidang, kata


def prediksi(teks, kata):
    t = " " + stem_frasa(re.sub(r"[^a-z0-9 ]", " ", teks.lower())) + " "
    t = re.sub(r"\s+", " ", t)
    skor = {}
    cocok = []
    for s_frasa, frasa, kode, b, bobot in kata:
        if re.search(r"(?<![a-z])" + re.escape(s_frasa) + r"(?![a-z])", t):
            skor[b] = skor.get(b, 0.0) + bobot
            cocok.append((frasa, kode, bobot))
    if not skor:
        return None, 0.0, cocok, []
    tertinggi = max(skor.values())
    pemenang = [b for b, s in skor.items() if abs(s - tertinggi) < 1e-9]
    return pemenang[0], tertinggi, cocok, pemenang
