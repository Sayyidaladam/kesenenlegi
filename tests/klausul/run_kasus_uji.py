#!/usr/bin/env python3
"""Runner suite Alat 9: periksa acuan terhadap harapan kurasi, hitung
presisi/recall suite apa adanya, tulis harapan harness + variasi generate."""
import json
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from klausul_reference import periksa_klausul  # noqa: E402


def variasi_generate(kasus, n=120, seed=20261211):
    rng = random.Random(seed)
    out = []
    sumber = [k for k in kasus if k["harap_kaidah"] is not None]
    for i in range(n):
        k = dict(rng.choice(sumber))
        teks = k["teks"]
        mode = i % 4
        if mode == 0:
            teks = teks.upper()
        elif mode == 1:
            teks = teks.replace(" ", "  ")
        elif mode == 2:
            teks = "  " + teks + "\n\n"
        else:
            teks = teks.replace(", ", "; ")
        out.append({"nama": f"V{i+1} dari {k['nama']}", "daftar": k["daftar"],
                    "teks": teks, "harap_keluaran": periksa_klausul(teks, k["daftar"])})
    return out


def main():
    kasus = json.loads((HERE / "kasus-uji.json").read_text(encoding="utf-8"))
    tp = fp = fn = 0
    gagal = 0
    harapan = []
    for k in kasus:
        hasil = periksa_klausul(k["teks"], k["daftar"])
        if k["harap_kaidah"] is None:
            ok = hasil["ok"] is False and not hasil["penanda"]
            print(f"{'LULUS' if ok else 'GAGAL'} {k['nama']} (penolakan terlihat: {hasil['galat'][:1]})")
            gagal += 0 if ok else 1
        else:
            dapat = sorted({p["kaidah"] for p in hasil["penanda"]})
            harap = sorted(k["harap_kaidah"])
            tp += len(set(dapat) & set(harap))
            fp += len(set(dapat) - set(harap))
            fn += len(set(harap) - set(dapat))
            ok = dapat == harap
            print(f"{'LULUS' if ok else 'GAGAL'} {k['nama']} — dapat {dapat}, harap {harap}")
            gagal += 0 if ok else 1
        harapan.append({"nama": k["nama"], "daftar": k["daftar"], "teks": k["teks"],
                        "harap_keluaran": hasil})
    presisi = tp / (tp + fp) if tp + fp else 1.0
    recall = tp / (tp + fn) if tp + fn else 1.0
    print(f"Suite kurasi: {len(kasus) - gagal}/{len(kasus)} lulus. "
          f"Presisi suite {presisi:.3f} (TP={tp} FP={fp}), recall suite {recall:.3f} (TP={tp} FN={fn}). "
          "Angka ini data penyesuaian atas kasus yang kaidahnya disusun dari pola yang sama, bukan validasi independen.")
    (HERE / "harapan-suite.json").write_text(
        json.dumps(harapan, ensure_ascii=False, indent=1), encoding="utf-8")
    var = variasi_generate(kasus)
    (HERE / "harapan-variasi.json").write_text(
        json.dumps(var, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Variasi generate: {len(var)} kasus ditulis.")
    return 1 if gagal else 0


if __name__ == "__main__":
    raise SystemExit(main())
