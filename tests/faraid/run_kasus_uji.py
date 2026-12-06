#!/usr/bin/env python3
"""Run faraid test cases against the reference implementation."""
import json
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from faraid_reference import hitung, pisah_harta_bersama


def parse(s):
    return Fraction(s)


def main():
    data = json.loads((Path(__file__).parent / "kasus-uji.json").read_text())
    gagal = 0
    for kasus in data["kasus"]:
        hasil = hitung(kasus["ahli_waris"], mode_kakek=kasus.get("mode_kakek", "hanafi"),
                       mode_khi=kasus.get("mode_khi", False))
        total = sum(hasil["kelompok"].values(), Fraction(0))
        masalah = []
        if total != 1:
            masalah.append(f"total kelompok = {total}, harus 1")
        for kunci, nilai in kasus["hasil_kelompok"].items():
            if hasil["kelompok"].get(kunci) != parse(nilai):
                masalah.append(f"{kunci}: dapat {hasil['kelompok'].get(kunci)}, harap {nilai}")
        for kunci in hasil["kelompok"]:
            if kunci not in kasus["hasil_kelompok"]:
                masalah.append(f"{kunci} muncul tak terduga: {hasil['kelompok'][kunci]}")
        for kunci, nilai in kasus.get("hasil_per_orang", {}).items():
            if hasil["per_orang"].get(kunci) != parse(nilai):
                masalah.append(f"per_orang {kunci}: dapat {hasil['per_orang'].get(kunci)}, harap {nilai}")
        for i, harap in enumerate(kasus.get("hasil_pengganti", [])):
            dapat = hasil.get("pengganti", [])
            if i >= len(dapat):
                masalah.append(f"pengganti[{i}] tidak ada")
                continue
            for kunci, nilai in harap.items():
                v = dapat[i].get(kunci)
                if kunci == "dari":
                    if v != nilai:
                        masalah.append(f"pengganti[{i}] dari: dapat {v}, harap {nilai}")
                elif v != parse(nilai):
                    masalah.append(f"pengganti[{i}] {kunci}: dapat {v}, harap {nilai}")
        for i, harap in enumerate(kasus.get("hasil_munasakhah", [])):
            dapat = hasil.get("munasakhah", [])
            if i >= len(dapat):
                masalah.append(f"munasakhah[{i}] tidak ada")
                continue
            for kunci, nilai in harap.items():
                v = dapat[i].get(kunci)
                if kunci == "dari":
                    if v != nilai:
                        masalah.append(f"munasakhah[{i}] dari: dapat {v}, harap {nilai}")
                elif v != parse(nilai):
                    masalah.append(f"munasakhah[{i}] {kunci}: dapat {v}, harap {nilai}")
        status = "OK " if not masalah else "GAGAL"
        if masalah:
            gagal += 1
        print(f"[{status}] {kasus['id']} {kasus['nama']}")
        for m in masalah:
            print(f"       {m}")
    # Uji pemisahan harta bersama (Pasal 96 ayat (1) dan 190 KHI).
    uji_hb = [
        ("monogami", [100], 40, False, Fraction(50), Fraction(90)),
        ("poligami dua rumah tangga", [100, 60], 40, False, Fraction(80), Fraction(120)),
        ("perjanjian pisah harta", [100], 40, True, Fraction(0), Fraction(140)),
    ]
    for nama, rt, bawaan, pisah, harap_pasangan, harap_warisan in uji_hb:
        pasangan, warisan = pisah_harta_bersama(rt, bawaan, pisah)
        ok = pasangan == harap_pasangan and warisan == harap_warisan
        if not ok:
            gagal += 1
        print(f"[{'OK ' if ok else 'GAGAL'}] harta bersama {nama}: "
              f"pasangan {pasangan}, warisan {warisan}")

    print(f"\n{len(data['kasus']) - gagal}/{len(data['kasus'])} kasus lulus")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
