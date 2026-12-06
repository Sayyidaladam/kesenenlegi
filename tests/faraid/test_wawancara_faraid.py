#!/usr/bin/env python3
"""Uji wawancara kalkulator faraid tanpa server Docassemble.

Menarik blok kode `hitung_faraid` dari docassemble/kalkulator-faraid.yml,
menjalankannya terhadap kasus uji di kasus-uji.json, dan memastikan
hasilnya sama dengan implementasi referensi. Jalankan:

    python3 tests/faraid/test_wawancara_faraid.py
"""
import json
import pathlib
import sys
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from faraid_reference import hitung as hitung_referensi

try:
    import yaml
except ImportError:
    print("PyYAML diperlukan: pip install pyyaml")
    sys.exit(2)


def ambil_fungsi_wawancara():
    text = (ROOT / "docassemble" / "kalkulator-faraid.yml").read_text(encoding="utf-8")
    for doc in yaml.safe_load_all(text):
        if isinstance(doc, dict) and "code" in doc and "def hitung_faraid" in str(doc["code"]):
            # Jalankan hanya definisi fungsi; sisa blok kode memakai variabel
            # wawancara (total_harta, dan seterusnya) yang tidak ada di uji ini.
            kode = str(doc["code"]).split("LABEL = {")[0]
            namespace = {}
            exec(kode, namespace)
            return namespace["hitung_faraid"]
    raise RuntimeError("blok kode hitung_faraid tidak ditemukan di wawancara")


def main():
    hitung = ambil_fungsi_wawancara()
    data = json.loads((pathlib.Path(__file__).parent / "kasus-uji.json").read_text())
    gagal = 0
    for kasus in data["kasus"]:
        h = kasus["ahli_waris"]
        hasil = hitung(
            suami=h.get("suami", 0), istri=h.get("istri", 0),
            ayah=h.get("ayah", 0), ibu=h.get("ibu", 0),
            anak_lk=h.get("anak_laki", 0), anak_pr=h.get("anak_perempuan", 0),
            kakek=h.get("kakek", 0), nenek_ibu=h.get("nenek_ibu", 0),
            nenek_ayah=h.get("nenek_ayah", 0),
            sdra_lk=h.get("saudara_laki_kandung", 0),
            sdra_pr=h.get("saudara_perempuan_kandung", 0),
            seibu=h.get("saudara_seibu", 0),
            mode_kakek=kasus.get("mode_kakek", "hanafi"),
            mode_radd=kasus.get("mode_radd", "jumhur"),
            mode_khi=kasus.get("mode_khi", False),
            cucu_lk_dari_lk=h.get("cucu_laki_dari_anak_laki", 0),
            cucu_pr_dari_lk=h.get("cucu_perempuan_dari_anak_laki", 0),
            cucu_lk_dari_pr=h.get("cucu_laki_dari_anak_perempuan", 0),
            cucu_pr_dari_pr=h.get("cucu_perempuan_dari_anak_perempuan", 0),
            wasiat_wajibah=Fraction(h.get("wasiat_wajibah", "0")),
        )
        ref = hitung_referensi(
            h,
            mode_kakek=kasus.get("mode_kakek", "hanafi"),
            mode_radd=kasus.get("mode_radd", "jumhur"),
            mode_khi=kasus.get("mode_khi", False),
        )
        masalah = []
        if hasil["kelompok"] != ref["kelompok"]:
            masalah.append(f"kelompok beda dari referensi: {hasil['kelompok']} vs {ref['kelompok']}")
        if hasil["per_orang"] != ref["per_orang"]:
            masalah.append("per_orang beda dari referensi")
        if sum(hasil["kelompok"].values(), Fraction(0)) != 1:
            masalah.append("total bagian tidak tepat 1")
        if hasil["asal_masalah"] != kasus["asal_masalah"]:
            masalah.append(f"asal masalah {hasil['asal_masalah']}, harap {kasus['asal_masalah']}")
        status = "OK " if not masalah else "GAGAL"
        if masalah:
            gagal += 1
        print(f"[{status}] {kasus['id']} {kasus['nama']}")
        for m in masalah:
            print(f"       {m}")
    print(f"\n{len(data['kasus']) - gagal}/{len(data['kasus'])} kasus wawancara lulus")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
