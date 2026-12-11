#!/usr/bin/env python3
"""Runner suite Alat 8: periksa acuan Python terhadap harapan kurasi,
tulis keluaran harapan untuk harness diferensial JS, dan buat kombinasi
generate di luar suite kurasi."""
import json
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from kronologi_reference import proses_kronologi  # noqa: E402


def periksa(kasus, hasil):
    harap = kasus["harap"]
    masalah = []
    if hasil["ok"] != harap["ok"]:
        masalah.append(f"ok={hasil['ok']} != {harap['ok']}")
    if len(hasil["galat"]) != harap.get("galat", 0):
        masalah.append(f"galat={len(hasil['galat'])} != {harap.get('galat')}")
    if "urutan_iso" in harap:
        urutan = [k["tanggal_iso"] for k in hasil["kronologi"]]
        if urutan != harap["urutan_iso"]:
            masalah.append(f"urutan {urutan} != {harap['urutan_iso']}")
    if "peristiwa_urutan" in harap:
        pu = [k["peristiwa"] for k in hasil["kronologi"]]
        if pu != harap["peristiwa_urutan"]:
            masalah.append(f"peristiwa urutan {pu} != {harap['peristiwa_urutan']}")
    if "kode_bukti" in harap:
        kode = [b["kode"] for b in hasil["bukti"]]
        if kode != harap["kode_bukti"]:
            masalah.append(f"kode bukti {kode} != {harap['kode_bukti']}")
    if "bukti_pertama_jenis" in harap:
        if not hasil["bukti"] or hasil["bukti"][0]["jenis"] != harap["bukti_pertama_jenis"]:
            masalah.append("bukti pertama jenis tidak cocok")
    if "catatan_pada_nomor" in harap:
        bernomor = [k["nomor"] for k in hasil["kronologi"] if k["catatan"]]
        if bernomor != harap["catatan_pada_nomor"]:
            masalah.append(f"catatan pada {bernomor} != {harap['catatan_pada_nomor']}")
    if "teks_mengandung" in harap and harap["teks_mengandung"] not in hasil["teks"]:
        masalah.append("teks tidak mengandung penanda harapan")
    if not hasil["ok"] and hasil["teks"]:
        masalah.append("hasil tidak ok tetapi teks terisi")
    return masalah


def kombinasi_generate(n=200, seed=20261211):
    rng = random.Random(seed)
    peristiwa_pool = ["Perjanjian ditandatangani", "Pembayaran jatuh tempo",
                      "Somasi dikirim", "Pertemuan para pihak", "Barang diserahkan",
                      "Pemberitahuan diterima", "Rapat mediasi", "Dokumen diserahkan"]
    pihak_pool = ["Penggugat", "Tergugat", "Kedua pihak", ""]
    bukti_pool = [("Surat", "Asli"), ("Foto", "Cetak"), ("Kwitansi", ""), ("", "")]
    out = []
    for i in range(n):
        jml = rng.randint(1, 6)
        baris = []
        for _ in range(jml):
            y = rng.choice([2024, 2025, 2026])
            m = rng.randint(1, 12)
            d = rng.randint(1, 28)
            bj, bk = rng.choice(bukti_pool)
            baris.append({"tanggal": f"{y:04d}-{m:02d}-{d:02d}",
                          "peristiwa": rng.choice(peristiwa_pool),
                          "pihak": rng.choice(pihak_pool),
                          "bukti_jenis": bj, "bukti_keterangan": bk})
        if i % 17 == 0 and baris:
            baris.append(dict(baris[0]))  # duplikat persis
        if i % 23 == 0:
            baris.append({"tanggal": "2026-13-01", "peristiwa": "Tanggal rusak",
                          "pihak": "", "bukti_jenis": "", "bukti_keterangan": ""})
        out.append({"nama": f"G{i+1}", "baris": baris,
                    "harap_keluaran": proses_kronologi(baris)})
    return out


def main():
    kasus = json.loads((HERE / "kasus-uji.json").read_text(encoding="utf-8"))
    gagal = 0
    harapan = []
    for k in kasus:
        hasil = proses_kronologi(k["baris"])
        masalah = periksa(k, hasil)
        status = "LULUS" if not masalah else "GAGAL"
        if masalah:
            gagal += 1
        print(f"{status} {k['nama']}" + (f" — {'; '.join(masalah)}" if masalah else ""))
        harapan.append({"nama": k["nama"], "baris": k["baris"], "harap_keluaran": hasil})
    (HERE / "harapan-suite.json").write_text(
        json.dumps(harapan, ensure_ascii=False, indent=1), encoding="utf-8")
    komb = kombinasi_generate()
    (HERE / "harapan-kombinasi.json").write_text(
        json.dumps(komb, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Suite kurasi: {len(kasus) - gagal}/{len(kasus)} lulus; kombinasi generate: {len(komb)} kasus ditulis.")
    return 1 if gagal else 0


if __name__ == "__main__":
    raise SystemExit(main())
