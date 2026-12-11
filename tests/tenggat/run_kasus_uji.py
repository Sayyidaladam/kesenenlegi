#!/usr/bin/env python3
"""Runner suite Alat 7 + kombinasi generate rentang tanggal x jenis tenggat."""
import datetime
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from tenggat_reference import TENGGAT, hitung_tenggat  # noqa: E402


def periksa(k, h):
    harap = k["harap"]
    m = []
    if h["ok"] != harap["ok"]:
        m.append(f"ok={h['ok']} != {harap['ok']}")
    if harap["ok"] and h["ok"]:
        if "batas_aman_iso" in harap and h["batas_aman_iso"] != harap["batas_aman_iso"]:
            m.append(f"batas_aman {h['batas_aman_iso']} != {harap['batas_aman_iso']}")
        if "sisa_hari" in harap and h["sisa_hari"] != harap["sisa_hari"]:
            m.append(f"sisa {h['sisa_hari']} != {harap['sisa_hari']}")
        if harap.get("batas_geser") is None and "batas_geser" in harap and h["batas_geser"]:
            m.append(f"batas_geser seharusnya kosong, dapat {h['batas_geser']}")
        if "batas_geser_mengandung" in harap and harap["batas_geser_mengandung"] not in (h["batas_geser"] or ""):
            m.append(f"batas_geser {h['batas_geser']} tidak mengandung harapan")
        if "batas_lain_mengandung" in harap and harap["batas_lain_mengandung"] not in (h["batas_lain"] or ""):
            m.append(f"batas_lain {h['batas_lain']} tidak mengandung harapan")
        if "pemicu_label_mengandung" in harap and harap["pemicu_label_mengandung"] not in h["pemicu_label"]:
            m.append("pemicu_label tidak mengandung harapan")
        if "peringatan_mengandung" in harap and not any(harap["peringatan_mengandung"] in p for p in h["peringatan"]):
            m.append("peringatan tidak mengandung harapan")
    return m


def kombinasi():
    out = []
    hari_ini = "2026-12-10"
    tanggal = []
    d = datetime.date(2024, 1, 1)
    while d <= datetime.date(2026, 12, 10):
        tanggal.append(d.isoformat())
        d += datetime.timedelta(days=37)
    tanggal += ["2024-02-29", "2026-02-28", "2026-12-05", "2026-12-06", "2026-12-31" if False else "2026-12-10"]
    for jenis, t in TENGGAT.items():
        opsi_list = [{}]
        if t.get("perlu_alasan_pk"):
            opsi_list = [{"alasan_pk": h} for h in "abcdef"]
        if t.get("perlu_tahap_pidana"):
            opsi_list = [{"tahap_pidana": "baru"}, {"tahap_pidana": "lama"}]
        for tg in tanggal:
            for opsi in opsi_list:
                out.append({"nama": f"{jenis}@{tg}@{opsi}", "jenis": jenis,
                            "pemicu": tg, "hari_ini": hari_ini, "opsi": opsi,
                            "harap_keluaran": hitung_tenggat(jenis, tg, hari_ini, opsi)})
    return out


def main():
    kasus = json.loads((HERE / "kasus-uji.json").read_text(encoding="utf-8"))
    gagal = 0
    harapan = []
    for k in kasus:
        h = hitung_tenggat(k["jenis"], k["pemicu"], k["hari_ini"], k.get("opsi"))
        m = periksa(k, h)
        print(f"{'LULUS' if not m else 'GAGAL'} {k['nama']}" + (f" — {'; '.join(m)}" if m else ""))
        gagal += 1 if m else 0
        harapan.append({"nama": k["nama"], "jenis": k["jenis"], "pemicu": k["pemicu"],
                        "hari_ini": k["hari_ini"], "opsi": k.get("opsi"), "harap_keluaran": h})
    (HERE / "harapan-suite.json").write_text(
        json.dumps(harapan, ensure_ascii=False, indent=1), encoding="utf-8")
    komb = kombinasi()
    (HERE / "harapan-kombinasi.json").write_text(
        json.dumps(komb, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Suite kurasi: {len(kasus) - gagal}/{len(kasus)} lulus; kombinasi generate: {len(komb)} kasus.")
    return 1 if gagal else 0


if __name__ == "__main__":
    raise SystemExit(main())
