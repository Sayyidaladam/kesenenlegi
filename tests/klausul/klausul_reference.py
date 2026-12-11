#!/usr/bin/env python3
"""Acuan Python Alat 9 — Pemeriksa Klausul Perjanjian (Kesenen Legi).

Pemeriksaan pola kata/frasa lokal, BUKAN penilaian hukum. Pencocokan
berbatas kata atas teks ternormalisasi (huruf kecil, non-alfanumerik
menjadi spasi tunggal) dengan peta indeks kembali ke teks asli; frasa
terpanjang menang dan tidak ada penghitungan ganda atas rentang yang
tumpang tindih (pola taksonomi lab). Ekstraksi pihak/tanggal/nilai/
jangka waktu adalah dugaan yang wajib diperiksa pengguna.
"""
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DATA = json.loads((HERE / "kaidah-klausul.json").read_text(encoding="utf-8"))
KAIDAH = DATA["kaidah"]
MIN_PANJANG = 100

BULAN_ID = {"januari": 1, "februari": 2, "maret": 3, "april": 4, "mei": 5,
            "juni": 6, "juli": 7, "agustus": 8, "september": 9, "oktober": 10,
            "november": 11, "desember": 12}


def normalisasi(teks):
    """Kembalikan (teks_norm, peta) — peta[i] = indeks asli karakter norm i."""
    out = []
    peta = []
    spasi_terakhir = True  # buang spasi awal
    for i, ch in enumerate(teks):
        c = ch.lower()
        if c.isascii() and c.isalnum():
            out.append(c)
            peta.append(i)
            spasi_terakhir = False
        else:
            if not spasi_terakhir:
                out.append(" ")
                peta.append(i)
                spasi_terakhir = True
    if out and out[-1] == " ":
        out.pop()
        peta.pop()
    return "".join(out), peta


def _frasa_norm(frasa):
    n, _ = normalisasi(frasa)
    return n


def cari_cocok(teks, daftar):
    norm, peta = normalisasi(teks)
    kandidat = []
    for k in KAIDAH:
        if k["daftar"] != daftar:
            continue
        for frasa in k["frasa"]:
            fn = _frasa_norm(frasa)
            if not fn:
                continue
            mulai = 0
            while True:
                pos = norm.find(fn, mulai)
                if pos < 0:
                    break
                akhir = pos + len(fn)
                sebelum_ok = pos == 0 or norm[pos - 1] == " "
                sesudah_ok = akhir == len(norm) or norm[akhir] == " "
                if sebelum_ok and sesudah_ok:
                    kandidat.append({"kaidah": k["id"], "pos": pos, "akhir": akhir,
                                     "panjang": len(fn)})
                mulai = pos + 1
    # Frasa terpanjang menang; seri dipecahkan posisi lalu id kaidah (deterministik).
    kandidat.sort(key=lambda c: (-c["panjang"], c["pos"], c["kaidah"]))
    diterima = []
    for c in kandidat:
        tumpang = any(not (c["akhir"] <= a["pos"] or c["pos"] >= a["akhir"]) for a in diterima)
        if not tumpang:
            diterima.append(c)
    diterima.sort(key=lambda c: (c["pos"], c["kaidah"]))
    per_id = {k["id"]: k for k in KAIDAH}
    penanda = []
    for c in diterima:
        asli_mulai = peta[c["pos"]]
        asli_akhir = peta[c["akhir"] - 1] + 1
        k = per_id[c["kaidah"]]
        penanda.append({"kaidah": k["id"], "nama": k["nama"], "tingkat": k["tingkat"],
                        "dasar": k["dasar"], "penjelasan": k["penjelasan"],
                        "kutipan": teks[asli_mulai:asli_akhir],
                        "mulai": asli_mulai, "selesai": asli_akhir})
    return penanda


def ekstraksi(teks):
    hasil = []
    # Nilai uang: Rp12.500.000 / Rp 1.000.000,- / Rp500 ribu
    for m in re.finditer(r"Rp\.?\s?\d{1,3}(?:\.\d{3})*(?:,-)?|Rp\.?\s?\d+\s?(?:ribu|juta|miliar)", teks):
        hasil.append({"jenis": "nilai_uang", "nilai": m.group(0).strip(), "kutipan": m.group(0).strip()})
    # Tanggal: 12 Januari 2026
    for m in re.finditer(r"\b(\d{1,2})\s+(Januari|Februari|Maret|April|Mei|Juni|Juli|Agustus|September|Oktober|November|Desember)\s+(\d{4})\b", teks, re.IGNORECASE):
        hasil.append({"jenis": "tanggal", "nilai": m.group(0), "kutipan": m.group(0)})
    # Tanggal: 12/01/2026 dan 2026-01-12
    for m in re.finditer(r"\b\d{1,2}/\d{1,2}/\d{4}\b|\b\d{4}-\d{2}-\d{2}\b", teks):
        hasil.append({"jenis": "tanggal", "nilai": m.group(0), "kutipan": m.group(0)})
    # Jangka waktu: 12 bulan / 30 hari / 2 tahun (boleh didahului kata kurung)
    for m in re.finditer(r"\b\d+\s?(?:\([^)]*\)\s?)?(?:hari|minggu|bulan|tahun)\b", teks, re.IGNORECASE):
        hasil.append({"jenis": "jangka_waktu", "nilai": m.group(0), "kutipan": m.group(0)})
    # Pihak: PIHAK PERTAMA : Nama / bernama Nama
    for m in re.finditer(r"PIHAK\s+(PERTAMA|KEDUA|KESATU)\s*[:\-]?\s*([A-Z][A-Za-z0-9 .,&]{2,60})", teks):
        hasil.append({"jenis": "pihak", "nilai": m.group(2).strip(), "kutipan": m.group(0).strip()})
    for m in re.finditer(r"bernama\s+([A-Z][A-Za-z .]{2,60})", teks):
        hasil.append({"jenis": "pihak", "nilai": m.group(1).strip(), "kutipan": m.group(0).strip()})
    # Urutkan menurut kemunculan di teks, stabil per jenis urutan pola di atas tidak dipertahankan;
    # gunakan posisi kutipan pertama.
    hasil.sort(key=lambda h: teks.find(h["kutipan"]))
    return hasil


def periksa_klausul(teks, daftar):
    teks = teks if isinstance(teks, str) else ""
    if daftar not in ("pinjol", "kerja"):
        return {"ok": False, "galat": ["Pilih daftar periksa: pinjol/pinjam-meminjam atau perjanjian kerja."],
                "penanda": [], "ekstraksi": []}
    if len(teks.strip()) < MIN_PANJANG:
        return {"ok": False,
                "galat": [f"Teks perjanjian terlalu pendek (kurang dari {MIN_PANJANG} karakter). Tempel teks perjanjian yang lengkap; tidak ada hasil dari teks kosong atau sepotong."],
                "penanda": [], "ekstraksi": []}
    return {"ok": True, "galat": [], "penanda": cari_cocok(teks, daftar),
            "ekstraksi": ekstraksi(teks)}
