#!/usr/bin/env python3
"""Acuan Python Alat 7 — Kalkulator Tenggat Perkara (Kesenen Legi).

Aritmetika tanggal eksak. Data tenggat dari tenggat-data.json (verifikasi
teks primer: riset-tenggat.md). Aturan:
- kalender + hari pertama tidak dihitung: batas = pemicu + N hari.
- ptun55 / belum terverifikasi: dua varian; batas aman = varian lebih
  awal (hari pemicu dihitung: pemicu + N - 1), varian lain pemicu + N.
- kerja: hitung maju hari Senin-Jumat (libur nasional belum dimasukkan,
  dinyatakan di alat); dua varian bila hari pertama belum terverifikasi.
- tahun: tanggal sama tahun ke-N; 29 Februari menjadi 28 Februari pada
  tahun bukan kabisat (tanggal aman) dengan peringatan; varian hari
  pertama dihitung = satu hari sebelum tanggal sama.
- geser sema7: bila batas kalender jatuh Sabtu/Minggu, batas geser =
  Senin berikutnya (SEMA 7/2012/praktik kepaniteraan; libur nasional
  belum dimasukkan).
Validasi: jenis dikenal, tanggal pemicu dan hari ini sah, pemicu tidak
sesudah hari ini, alasan PK wajib untuk pk-perdata, tahap pidana wajib
untuk tenggat pidana.
"""
import datetime
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DATA = json.loads((HERE / "tenggat-data.json").read_text(encoding="utf-8"))
TENGGAT = {t["id"]: t for t in DATA["tenggat"]}
ALASAN_PK = DATA["alasan_pk"]
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]


def _parse(s):
    if not isinstance(s, str):
        return None
    s = s.strip()
    if len(s) != 10 or s[4] != "-" or s[7] != "-":
        return None
    try:
        return datetime.date(int(s[0:4]), int(s[5:7]), int(s[8:10]))
    except ValueError:
        return None


def fmt(d):
    return f"{HARI[d.weekday()]}, {d.day} {BULAN[d.month - 1]} {d.year}"


def _tambah_tahun(d, n):
    try:
        return d.replace(year=d.year + n), False
    except ValueError:  # 29 Februari
        return d.replace(year=d.year + n, day=28), True


def _kerja_maju(pemicu, n, pemicu_dihitung):
    d = pemicu
    sisa = n
    if pemicu_dihitung and d.weekday() < 5:
        sisa -= 1
        if sisa == 0:
            return d
    while sisa > 0:
        d += datetime.timedelta(days=1)
        if d.weekday() < 5:
            sisa -= 1
    return d


def _geser_akhir_pekan(d):
    while d.weekday() >= 5:
        d += datetime.timedelta(days=1)
    return d


def hitung_tenggat(jenis, tanggal_pemicu, tanggal_hari_ini, opsi=None):
    opsi = opsi or {}
    t = TENGGAT.get(jenis)
    if t is None:
        return {"ok": False, "galat": ["Jenis tenggat tidak dikenal. Pilih salah satu jenis tenggat yang tersedia."]}
    pemicu = _parse(tanggal_pemicu)
    if pemicu is None:
        return {"ok": False, "galat": ["Tanggal pemicu wajib diisi dengan tanggal yang sah (format YYYY-MM-DD)."]}
    hari_ini = _parse(tanggal_hari_ini)
    if hari_ini is None:
        return {"ok": False, "galat": ["Tanggal hari ini tidak sah."]}
    if pemicu > hari_ini:
        return {"ok": False, "galat": ["Tanggal pemicu tidak boleh sesudah hari ini. Periksa kembali tanggal peristiwa pemicunya; tidak ada hasil yang dihitung dari tanggal masa depan."]}
    if t.get("perlu_alasan_pk") and opsi.get("alasan_pk") not in ALASAN_PK:
        return {"ok": False, "galat": ["Pilih alasan peninjauan kembali menurut Pasal 67 huruf a-f; tanggal pemicunya berbeda per alasan."]}
    if t.get("perlu_tahap_pidana") and opsi.get("tahap_pidana") not in ("baru", "lama"):
        return {"ok": False, "galat": ["Pilih tahap perkara pidana per 2 Januari 2026: pemeriksaan sudah dimulai sebelum 2 Januari 2026 (UU 8/1981) atau belum (UU 20/2025). Titik awal kasasi berbeda di antara keduanya."]}

    peringatan = list(t["peringatan"])
    pemicu_label = t["pemicu_label"]
    if t.get("perlu_alasan_pk"):
        pemicu_label = ALASAN_PK[opsi["alasan_pk"]]
    if jenis == "kasasi-pidana":
        if opsi.get("tahap_pidana") == "lama":
            pemicu_label = "Tanggal putusan diberitahukan kepada pemohon (rezim UU 8/1981 Pasal 245 ayat (1), perkara peralihan Pasal 361 UU 20/2025)"
            peringatan.append("Perkara peralihan: titik awal memakai UU 8/1981 (sejak diberitahukan), bukan Pasal 300 UU 20/2025 (sejak dibacakan).")
        else:
            peringatan.append("Perkara memakai UU 20/2025: titik awal sejak putusan dibacakan dalam sidang terbuka untuk umum (Pasal 300 ayat (1)).")
    if jenis == "banding-pidana" and opsi.get("tahap_pidana") == "lama":
        peringatan.append("Perkara peralihan memakai UU 8/1981; tenggat bandingnya sama-sama 7 hari.")

    n = t["jumlah"]
    batas_lain = None
    if t["satuan"] == "kalender":
        if t["hari_pertama"] == "tidak_dihitung":
            batas_aman = pemicu + datetime.timedelta(days=n)
        else:  # ptun55 / belum terverifikasi: aman = pemicu dihitung
            batas_aman = pemicu + datetime.timedelta(days=n - 1)
            batas_lain = pemicu + datetime.timedelta(days=n)
    elif t["satuan"] == "kerja":
        if t["hari_pertama"] == "tidak_dihitung":
            batas_aman = _kerja_maju(pemicu, n, False)
        else:
            batas_aman = _kerja_maju(pemicu, n, True)
            batas_lain = _kerja_maju(pemicu, n, False)
            if batas_lain == batas_aman:
                batas_lain = None
        peringatan.append("Hari kerja dihitung Senin-Jumat; hari libur nasional dan cuti bersama resmi belum dimasukkan, sehingga tanggal hasil adalah batas paling awal — libur resmi menggesernya lebih jauh. Konfirmasikan kalender libur resmi tahun berjalan ke kepaniteraan.")
    else:  # tahun
        dasar_tahun, kabisat = _tambah_tahun(pemicu, n)
        if kabisat:
            peringatan.append("Tanggal pemicu 29 Februari: alat memakai 28 Februari sebagai tanggal aman karena belum ada norma primer untuk tahun bukan kabisat.")
        if t["hari_pertama"] == "tidak_dihitung":
            batas_aman = dasar_tahun
        else:
            batas_aman = dasar_tahun - datetime.timedelta(days=1)
            batas_lain = dasar_tahun

    batas_geser = None
    if t["geser"] == "sema7" and t["satuan"] == "kalender":
        g = _geser_akhir_pekan(batas_aman)
        if g != batas_aman:
            batas_geser = g
            peringatan.append("Tanggal kalender jatuh pada akhir pekan. Menurut SEMA 7/2012 dan praktik kepaniteraan, hari terakhir bergeser ke hari kerja berikutnya; hari libur nasional belum dimasukkan dalam geseran ini. Ajukan selambat-lambatnya pada tanggal aman bila ragu.")

    sisa = (batas_aman - hari_ini).days
    if sisa < 0:
        peringatan.append(f"Menurut tanggal aman, tenggat sudah lewat {-sisa} hari dari hari ini ({fmt(hari_ini)}). Segera konfirmasikan ke kepaniteraan pengadilan yang memutus; jangan mengandalkan hitungan alat ini.")

    satuan_label = {"kalender": f"{n} hari kalender", "kerja": f"{n} hari kerja",
                    "tahun": f"{n} tahun"}[t["satuan"]]
    return {
        "ok": True, "galat": [],
        "jenis": jenis, "nama": t["nama"], "dasar": t["dasar"],
        "pemicu_label": pemicu_label, "pemicu": fmt(pemicu),
        "satuan_label": satuan_label,
        "batas_aman": fmt(batas_aman), "batas_aman_iso": batas_aman.isoformat(),
        "batas_lain": fmt(batas_lain) if batas_lain else None,
        "batas_geser": fmt(batas_geser) if batas_geser else None,
        "hari_ini": fmt(hari_ini), "sisa_hari": sisa,
        "peringatan": peringatan, "langkah_berikut": t["langkah_berikut"],
    }
