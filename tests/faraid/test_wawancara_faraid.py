#!/usr/bin/env python3
"""Uji wawancara kalkulator faraid tanpa server Docassemble.

Menarik blok kode `hitung_faraid` dari docassemble/kesenenlegi/data/questions/kalkulator-faraid.yml,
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


def ambil_pisah_harta_bersama():
    text = (ROOT / "docassemble" / "kesenenlegi" / "data" / "questions" / "kalkulator-faraid.yml").read_text(encoding="utf-8")
    for doc in yaml.safe_load_all(text):
        if isinstance(doc, dict) and "code" in doc and "def pisah_harta_bersama" in str(doc["code"]):
            kode = str(doc["code"]).split("LABEL = {")[0]
            namespace = {}
            exec(kode, namespace)
            return namespace["pisah_harta_bersama"]
    raise RuntimeError("blok kode pisah_harta_bersama tidak ditemukan di wawancara")


def ambil_fungsi_wawancara():
    text = (ROOT / "docassemble" / "kesenenlegi" / "data" / "questions" / "kalkulator-faraid.yml").read_text(encoding="utf-8")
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
            mode_khi=kasus.get("mode_khi", False),
            pengganti_lk=h.get("pengganti_anak_laki"),
            pengganti_pr=h.get("pengganti_anak_perempuan"),
            wasiat_wajibah=Fraction(h.get("wasiat_wajibah", 0)),
            penerima_ww=h.get("penerima_wasiat_wajibah", 1),
            alk_lk=h.get("anak_luar_kawin_laki", 0),
            alk_pr=h.get("anak_luar_kawin_perempuan", 0),
            pewaris_perempuan=bool(h.get("pewaris_perempuan", 0)),
            mode_batas185=h.get("mode_batas185", "terkecil"),
            status_alk=h.get("status_anak_luar_kawin"),
            nonmuslim_lk=h.get("anak_nonmuslim_laki", 0),
            nonmuslim_pr=h.get("anak_nonmuslim_perempuan", 0),
            suami_nonmuslim=h.get("suami_nonmuslim", 0),
            istri_nonmuslim=h.get("istri_nonmuslim", 0),
            keponakan_lk=h.get("keponakan_laki", 0),
            keponakan_pr=h.get("keponakan_perempuan", 0),
            anak_angkat_lk=h.get("anak_angkat_laki", 0),
            anak_angkat_pr=h.get("anak_angkat_perempuan", 0),
            orang_tua_angkat=h.get("orang_tua_angkat", 0),
            wasiat_biasa=Fraction(h.get("wasiat_biasa", 0)),
            persetujuan=bool(h.get("persetujuan_semua_ahli_waris", 0)),
            penerima_sudah_wasiat=bool(h.get("penerima_sudah_menerima_wasiat", 0)),
            ww_topup=bool(h.get("ww_topup", 0)),
            say_lk=h.get("saudara_laki_seayah", 0),
            say_pr=h.get("saudara_perempuan_seayah", 0),
            paman_kandung=h.get("paman_kandung", 0),
            paman_seayah=h.get("paman_seayah", 0),
            anak_paman_kandung=h.get("anak_paman_kandung", 0),
            anak_paman_seayah=h.get("anak_paman_seayah", 0),
            munasakhah_lk=h.get("munasakhah_anak_laki", 0),
            munasakhah_pr=h.get("munasakhah_anak_perempuan", 0),
        )
        ref = hitung_referensi(h, mode_kakek=kasus.get("mode_kakek", "hanafi"),
                               mode_khi=kasus.get("mode_khi", False))
        masalah = []
        if hasil["kelompok"] != ref["kelompok"]:
            masalah.append(f"kelompok beda dari referensi: {hasil['kelompok']} vs {ref['kelompok']}")
        if hasil["per_orang"] != ref["per_orang"]:
            masalah.append("per_orang beda dari referensi")
        for i, harap in enumerate(kasus.get("hasil_pengganti", [])):
            dapat = hasil.get("pengganti", [])
            if i >= len(dapat):
                masalah.append(f"pengganti[{i}] tidak ada")
                continue
            for kunci, nilai in harap.items():
                v = dapat[i].get(kunci)
                if kunci == "dari":
                    if v != nilai:
                        masalah.append(f"pengganti[{i}] dari beda: {v} vs {nilai}")
                elif v != Fraction(nilai):
                    masalah.append(f"pengganti[{i}] {kunci} beda: {v} vs {nilai}")
        if hasil.get("munasakhah", []) != ref.get("munasakhah", []):
            masalah.append("munasakhah beda dari referensi")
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
    from faraid_reference import pisah_harta_bersama as pisah_ref
    pisah_wawancara = ambil_pisah_harta_bersama()
    for rt, bawaan, pisah in (([100], 40, False), ([100, 60], 40, False), ([100], 40, True)):
        if pisah_wawancara(rt, bawaan, pisah) != pisah_ref(rt, bawaan, pisah):
            gagal += 1
            print(f"[GAGAL] pisah_harta_bersama {rt} {bawaan} {pisah} beda dari referensi")
    print(f"\n{len(data['kasus']) - gagal}/{len(data['kasus'])} kasus wawancara lulus")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
