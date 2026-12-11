#!/usr/bin/env python3
"""Acuan Python Alat 8 — Pembuat Kronologi & Daftar Bukti (Kesenen Legi).

Fungsi murni: validasi baris peristiwa, sortir kronologis stabil,
penandaan duplikat/tanggal sama, penomoran bukti P-1, P-2, ..., dan
render teks. Implementasi peramban di docs/index.html harus menghasilkan
keluaran yang persis sama (diuji harness diferensial).

Aturan:
- Setiap baris: tanggal (YYYY-MM-DD, tanggal nyata), peristiwa (wajib,
  tidak kosong sesudah strip), pihak (opsional), bukti_jenis dan
  bukti_keterangan (opsional; bukti dihitung ada bila bukti_jenis tidak
  kosong).
- Baris tidak sah ditolak terlihat: hasil ok=False dan tidak ada teks
  keluaran. Daftar kosong juga ditolak.
- Sortir menaik menurut tanggal; tanggal sama mempertahankan urutan
  masukan (stabil).
- Duplikat persis (keempat isian sama sesudah strip) dan tanggal sama
  dengan peristiwa berbeda ditandai sebagai catatan perhatian, bukan
  penolakan.
- Penomoran bukti mengikuti urutan kronologi hasil sortir.
"""
import datetime

BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]


def _strip(v):
    return v.strip() if isinstance(v, str) else ""


def _parse_tanggal(s):
    """Kembalikan date bila s format YYYY-MM-DD dan tanggal nyata, else None."""
    if not isinstance(s, str):
        return None
    s = s.strip()
    if len(s) != 10 or s[4] != "-" or s[7] != "-":
        return None
    try:
        y, m, d = int(s[0:4]), int(s[5:7]), int(s[8:10])
    except ValueError:
        return None
    try:
        return datetime.date(y, m, d)
    except ValueError:
        return None


def format_tanggal_id(d):
    return f"{d.day} {BULAN[d.month - 1]} {d.year}"


def proses_kronologi(baris):
    """baris: list of dict {tanggal, peristiwa, pihak, bukti_jenis, bukti_keterangan}.

    Kembalikan dict {ok, galat, kronologi, bukti, teks}.
    galat: list {baris (1-based), pesan}. Bila galat tidak kosong, ok=False
    dan kronologi/bukti/teks kosong.
    """
    galat = []
    if not baris:
        return {"ok": False,
                "galat": [{"baris": 0, "pesan": "Belum ada baris peristiwa. Isi sekurang-kurangnya satu baris."}],
                "kronologi": [], "bukti": [], "teks": ""}
    bersih = []
    for i, b in enumerate(baris, start=1):
        tgl_raw = _strip(b.get("tanggal"))
        peristiwa = _strip(b.get("peristiwa"))
        pihak = _strip(b.get("pihak"))
        bjenis = _strip(b.get("bukti_jenis"))
        bket = _strip(b.get("bukti_keterangan"))
        tgl = _parse_tanggal(tgl_raw)
        if tgl is None:
            galat.append({"baris": i, "pesan": f"Baris {i}: tanggal wajib diisi dengan tanggal yang sah (format YYYY-MM-DD)."})
        if not peristiwa:
            galat.append({"baris": i, "pesan": f"Baris {i}: peristiwa tidak boleh kosong."})
        bersih.append({"indeks": i, "tanggal": tgl, "peristiwa": peristiwa,
                       "pihak": pihak, "bukti_jenis": bjenis, "bukti_keterangan": bket})
    if galat:
        return {"ok": False, "galat": galat, "kronologi": [], "bukti": [], "teks": ""}

    terurut = sorted(bersih, key=lambda b: (b["tanggal"], b["indeks"]))

    # Penandaan perhatian: duplikat persis & tanggal sama peristiwa berbeda.
    terlihat = {}
    tanggal_peristiwa = {}
    for b in terurut:
        kunci = (b["tanggal"].isoformat(), b["peristiwa"], b["pihak"],
                 b["bukti_jenis"], b["bukti_keterangan"])
        b["catatan"] = []
        if kunci in terlihat:
            b["catatan"].append(f"Duplikat persis dari baris {terlihat[kunci]}; periksa apakah peristiwa ini memang terjadi dua kali.")
        else:
            terlihat[kunci] = b["indeks"]
        iso = b["tanggal"].isoformat()
        if iso in tanggal_peristiwa and tanggal_peristiwa[iso] != b["peristiwa"]:
            b["catatan"].append("Tanggal sama dengan peristiwa lain; urutan pada tanggal ini mengikuti urutan isian Anda.")
        else:
            tanggal_peristiwa.setdefault(iso, b["peristiwa"])

    kronologi = []
    bukti = []
    for n, b in enumerate(terurut, start=1):
        kode = ""
        if b["bukti_jenis"]:
            kode = f"P-{len(bukti) + 1}"
            bukti.append({"kode": kode, "jenis": b["bukti_jenis"],
                          "keterangan": b["bukti_keterangan"],
                          "peristiwa_nomor": n,
                          "tanggal": format_tanggal_id(b["tanggal"])})
        kronologi.append({"nomor": n, "tanggal": format_tanggal_id(b["tanggal"]),
                          "tanggal_iso": b["tanggal"].isoformat(),
                          "peristiwa": b["peristiwa"], "pihak": b["pihak"],
                          "bukti_kode": kode, "catatan": b["catatan"]})

    baris_teks = ["KRONOLOGI PERKARA"]
    for k in kronologi:
        s = f"{k['nomor']}. {k['tanggal']} — {k['peristiwa']}"
        if k["pihak"]:
            s += f" (Pihak: {k['pihak']})"
        if k["bukti_kode"]:
            s += f" [Bukti {k['bukti_kode']}]"
        baris_teks.append(s)
    baris_teks.append("")
    baris_teks.append("DAFTAR BUKTI")
    if bukti:
        for b in bukti:
            s = f"{b['kode']} — {b['jenis']}"
            if b["keterangan"]:
                s += f": {b['keterangan']}"
            s += f" (peristiwa {b['peristiwa_nomor']}, {b['tanggal']})"
            baris_teks.append(s)
    else:
        baris_teks.append("(belum ada bukti yang dicatat)")
    teks = "\n".join(baris_teks)

    return {"ok": True, "galat": [], "kronologi": kronologi, "bukti": bukti, "teks": teks}
