#!/usr/bin/env python3
"""Rekap observasi uji pengguna wawancara intake bantuan hukum.

Membaca CSV observasi (satu baris per titik bingung yang teramati) dan
mencetak rekap Markdown: jumlah observasi per skenario dan per langkah
wawancara, daftar titik bingung terurut tingkat keparahan dan frekuensi,
tingkat keberhasilan tugas per skenario (bila kolomnya ada), dan usulan
perbaikan terkelompok per langkah.

Format CSV dijelaskan di riset/rekap-uji-pengguna.md. Skrip ini hanya
memakai pustaka baku Python.

Pemakaian:
    python3 scripts/rekap_uji_pengguna.py <berkas.csv>
    python3 scripts/rekap_uji_pengguna.py <berkas.csv> --keluaran rekap.md
"""

import argparse
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

KOLOM_WAJIB = [
    "peserta",
    "skenario",
    "langkah_wawancara",
    "titik_bingung",
    "kutipan_peserta",
    "tingkat",
    "kategori_masalah",
    "usulan_perbaikan",
]

KOLOM_OPSIONAL = ["tugas_selesai", "bidang_tepat"]

# Bobot keparahan; selaras skor bingung protokol uji (3/2/1).
BOBOT_TINGKAT = {"menghalangi": 3, "mengganggu": 2, "kecil": 1}

SKENARIO_SAH = {f"S{i}" for i in range(1, 9)}


def galat(pesan):
    print(f"GALAT: {pesan}", file=sys.stderr)
    sys.exit(1)


def baca_csv(path):
    if not path.exists():
        galat(f"berkas tidak ditemukan: {path}")
    with path.open(encoding="utf-8-sig", newline="") as f:
        pembaca = csv.DictReader(f)
        if pembaca.fieldnames is None:
            galat(f"CSV kosong, tidak ada baris judul kolom: {path}")
        kolom = [k.strip() for k in pembaca.fieldnames]
        hilang = [k for k in KOLOM_WAJIB if k not in kolom]
        if hilang:
            galat(
                "kolom wajib hilang: "
                + ", ".join(hilang)
                + ". Kolom wajib: "
                + ", ".join(KOLOM_WAJIB)
                + " (lihat riset/rekap-uji-pengguna.md)"
            )
        baris = []
        for nomor, mentah in enumerate(pembaca, start=2):
            bersih = {
                k.strip(): (v or "").strip()
                for k, v in mentah.items()
                if k is not None
            }
            if not any(bersih.values()):
                continue
            bersih["_nomor"] = nomor
            baris.append(bersih)
    if not baris:
        galat(f"CSV tidak memuat baris observasi: {path}")
    return baris


def periksa_baris(baris):
    peringatan = []
    for b in baris:
        if b["skenario"] and b["skenario"] not in SKENARIO_SAH:
            peringatan.append(
                f"baris {b['_nomor']}: skenario '{b['skenario']}' di luar S1–S8"
            )
        tingkat = b["tingkat"].lower()
        if tingkat and tingkat not in BOBOT_TINGKAT:
            peringatan.append(
                f"baris {b['_nomor']}: tingkat '{b['tingkat']}' tidak dikenal "
                "(pakai menghalangi/mengganggu/kecil); dihitung sebagai kecil"
            )
        b["tingkat"] = tingkat if tingkat in BOBOT_TINGKAT else "kecil"
        if not b["titik_bingung"]:
            peringatan.append(
                f"baris {b['_nomor']}: titik_bingung kosong; baris dilewati "
                "dari daftar titik bingung"
            )
    return peringatan


def tabel(judul_kolom, baris_tabel):
    garis = ["| " + " | ".join(judul_kolom) + " |"]
    garis.append("| " + " | ".join("---" for _ in judul_kolom) + " |")
    for b in baris_tabel:
        garis.append("| " + " | ".join(str(x) for x in b) + " |")
    return garis


def buat_rekap(baris, nama_sumber):
    keluar = []
    keluar.append("# Rekap Uji Pengguna — Wawancara Intake Bantuan Hukum")
    keluar.append("")
    keluar.append(f"Sumber data: `{nama_sumber}`")
    keluar.append("")

    peserta = sorted({b["peserta"] for b in baris if b["peserta"]})
    skenario_ada = sorted({b["skenario"] for b in baris if b["skenario"]})
    keluar.append("## Ringkasan")
    keluar.append("")
    keluar.append(f"- Total observasi titik bingung: **{len(baris)}**")
    keluar.append(
        f"- Peserta teramati: **{len(peserta)}**"
        + (f" ({', '.join(peserta)})" if peserta else "")
    )
    keluar.append(
        f"- Skenario tercakup: **{len(skenario_ada)}**"
        + (f" ({', '.join(skenario_ada)})" if skenario_ada else "")
    )
    hitung_tingkat = Counter(b["tingkat"] for b in baris)
    keluar.append(
        "- Sebaran tingkat: "
        + ", ".join(
            f"{t} {hitung_tingkat.get(t, 0)}"
            for t in ("menghalangi", "mengganggu", "kecil")
        )
    )
    keluar.append("")

    # Per skenario
    keluar.append("## Observasi per skenario")
    keluar.append("")
    per_skenario = defaultdict(Counter)
    for b in baris:
        per_skenario[b["skenario"]][b["tingkat"]] += 1
        per_skenario[b["skenario"]]["total"] += 1
    baris_tabel = []
    for s in sorted(per_skenario):
        c = per_skenario[s]
        baris_tabel.append(
            [s, c["total"], c.get("menghalangi", 0), c.get("mengganggu", 0),
             c.get("kecil", 0)]
        )
    keluar += tabel(
        ["Skenario", "Total", "Menghalangi", "Mengganggu", "Kecil"], baris_tabel
    )
    keluar.append("")

    # Per langkah wawancara
    keluar.append("## Observasi per langkah wawancara")
    keluar.append("")
    per_langkah = defaultdict(Counter)
    for b in baris:
        per_langkah[b["langkah_wawancara"]][b["tingkat"]] += 1
        per_langkah[b["langkah_wawancara"]]["total"] += 1
    baris_tabel = []
    for langkah in sorted(
        per_langkah, key=lambda x: (-per_langkah[x]["total"], x)
    ):
        c = per_langkah[langkah]
        baris_tabel.append(
            [langkah, c["total"], c.get("menghalangi", 0),
             c.get("mengganggu", 0), c.get("kecil", 0)]
        )
    keluar += tabel(
        ["Langkah wawancara", "Total", "Menghalangi", "Mengganggu", "Kecil"],
        baris_tabel,
    )
    keluar.append("")

    # Titik bingung terurut keparahan lalu frekuensi
    keluar.append("## Titik bingung (terurut keparahan, lalu frekuensi)")
    keluar.append("")
    kelompok = {}
    for b in baris:
        if not b["titik_bingung"]:
            continue
        kunci = (b["langkah_wawancara"], b["titik_bingung"])
        g = kelompok.setdefault(
            kunci,
            {"jumlah": 0, "bobot": 0, "peserta": set(), "skenario": set(),
             "kategori": set(), "kutipan": []},
        )
        g["jumlah"] += 1
        g["bobot"] = max(g["bobot"], BOBOT_TINGKAT[b["tingkat"]])
        if b["peserta"]:
            g["peserta"].add(b["peserta"])
        if b["skenario"]:
            g["skenario"].add(b["skenario"])
        if b["kategori_masalah"]:
            g["kategori"].add(b["kategori_masalah"])
        if b["kutipan_peserta"]:
            g["kutipan"].append(b["kutipan_peserta"])
    nama_bobot = {3: "menghalangi", 2: "mengganggu", 1: "kecil"}
    terurut = sorted(
        kelompok.items(),
        key=lambda kv: (-kv[1]["bobot"], -kv[1]["jumlah"], kv[0][0], kv[0][1]),
    )
    if terurut:
        baris_tabel = []
        for (langkah, titik), g in terurut:
            baris_tabel.append(
                [
                    nama_bobot[g["bobot"]],
                    g["jumlah"],
                    langkah,
                    titik,
                    ", ".join(sorted(g["skenario"])),
                    ", ".join(sorted(g["kategori"])),
                ]
            )
        keluar += tabel(
            ["Tingkat tertinggi", "Kali teramati", "Langkah", "Titik bingung",
             "Skenario", "Kategori masalah terkait"],
            baris_tabel,
        )
        keluar.append("")
        keluar.append("Kutipan peserta per titik bingung:")
        keluar.append("")
        for (langkah, titik), g in terurut:
            for kutipan in g["kutipan"]:
                keluar.append(f'- {langkah} — "{titik}": "{kutipan}"')
        keluar.append("")
    else:
        keluar.append("Tidak ada titik bingung tercatat.")
        keluar.append("")

    # Keberhasilan tugas per skenario (kolom opsional)
    kolom_ada = [k for k in KOLOM_OPSIONAL if any(k in b for b in baris)]
    if kolom_ada:
        keluar.append("## Keberhasilan tugas per skenario")
        keluar.append("")
        for kolom in kolom_ada:
            # Satu nilai per pasangan peserta-skenario: "tidak" menang
            # atas "ya" bila baris-barisnya tidak konsisten.
            per_pasangan = {}
            for b in baris:
                nilai = b.get(kolom, "").lower()
                if nilai in ("ya", "tidak"):
                    kunci = (b["peserta"], b["skenario"])
                    if per_pasangan.get(kunci) != "tidak":
                        per_pasangan[kunci] = nilai
            per = defaultdict(lambda: [0, 0])
            for (_peserta, skenario), nilai in per_pasangan.items():
                per[skenario][1] += 1
                if nilai == "ya":
                    per[skenario][0] += 1
            if not per:
                continue
            keluar.append(
                f"Kolom `{kolom}` (satu nilai per peserta-skenario; "
                "ya dari total):"
            )
            keluar.append("")
            baris_tabel = []
            for s in sorted(per):
                ya, total = per[s]
                persen = f"{ya / total:.0%}" if total else "—"
                baris_tabel.append([s, ya, total, persen])
            keluar += tabel(["Skenario", "Ya", "Total", "Persentase"], baris_tabel)
            keluar.append("")

    # Usulan perbaikan per langkah
    keluar.append("## Usulan perbaikan per langkah wawancara")
    keluar.append("")
    usulan = defaultdict(Counter)
    for b in baris:
        if b["usulan_perbaikan"]:
            usulan[b["langkah_wawancara"]][b["usulan_perbaikan"]] += 1
    if usulan:
        for langkah in sorted(usulan):
            keluar.append(f"### {langkah}")
            keluar.append("")
            for teks, jumlah in usulan[langkah].most_common():
                keluar.append(f"- ({jumlah}×) {teks}")
            keluar.append("")
    else:
        keluar.append("Tidak ada usulan perbaikan tercatat.")
        keluar.append("")

    return "\n".join(keluar).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(
        description="Rekap observasi uji pengguna wawancara intake."
    )
    parser.add_argument("csv", help="berkas CSV observasi")
    parser.add_argument(
        "--keluaran",
        help="tulis rekap ke berkas Markdown ini (bawaan: cetak ke stdout)",
    )
    args = parser.parse_args()

    path = Path(args.csv)
    baris = baca_csv(path)
    for p in periksa_baris(baris):
        print(f"PERINGATAN: {p}", file=sys.stderr)
    rekap = buat_rekap(baris, path.name)
    if args.keluaran:
        Path(args.keluaran).write_text(rekap, encoding="utf-8")
        print(f"Rekap ditulis ke {args.keluaran}")
    else:
        print(rekap, end="")


if __name__ == "__main__":
    main()
