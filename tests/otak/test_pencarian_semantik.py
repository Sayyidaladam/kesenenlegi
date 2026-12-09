"""Uji pencarian semantik korpus otak/.

Bagian pembangun dokumen berjalan murni Python (cakupan korpus).
Bagian embedding berjalan bila fastembed tersedia (venv semantik
lokal); tanpa fastembed bagian itu dilewati dengan pesan jelas,
karena model tidak dipasang di CI pemeriksa berkas.

Jalankan: python3 tests/otak/test_pencarian_semantik.py
"""
import csv
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(AKAR / "otak"))
from pencarian_semantik import (  # noqa: E402
    _frasa_cocok, _penalti_pembeda, _token_frasa, muat_dokumen_otak)


def uji_cakupan():
    dokumen = muat_dokumen_otak()
    ids = {d["id"] for d in dokumen}
    gagal = []
    for nama, kolom in (("peraturan.csv", "id_peraturan"),
                        ("pasal.csv", "id_pasal"),
                        ("putusan.csv", "id_putusan")):
        with (AKAR / "otak" / nama).open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                if r[kolom] not in ids:
                    gagal.append(f"{r[kolom]} tidak ada di dokumen")
    konsep = list((AKAR / "otak" / "konsep").glob("*.md"))
    n_konsep = sum(1 for d in dokumen if d["jenis"] == "konsep")
    if n_konsep != len(konsep):
        gagal.append(f"konsep {n_konsep} != berkas {len(konsep)}")
    for d in dokumen:
        if not d["teks"].strip():
            gagal.append(f"dokumen kosong: {d['id']}")
    return gagal


KUERI_UJI = [
    ("bunga pinjaman online dibatasi surat edaran OJK",
     {"SEOJK-19-2025-XIV", "POJK-40-2024-140-3",
      "batas-manfaat-ekonomi-seojk"}),
    ("pengemudi ojol disebut mitra padahal algoritma mengatur "
     "order dan suspend akun",
     {"PERPRES-27-2026-16", "UU-27-2026-102-2-4"}),
    ("cucu menggantikan ayahnya yang meninggal sebelum kakek "
     "dalam pembagian waris",
     {"KHI-185-2", "ahli-waris-pengganti-185"}),
    ("data SLIK saya salah tapi tetap dipakai bank lain selama "
     "proses koreksi",
     {"POJK-18-2017-22-26", "POJK-18-2017-18",
      "slik-data-disengketakan"}),
    ("kontrak kerja waktu tertentu diperpanjang sampai lima tahun",
     {"PP-35-2021-8", "UU-27-2026-82-2"}),
    ("anak hasil nikah siri tanpa isbat mendapat wasiat wajibah",
     {"SEMA-3-2023", "KHI-209-1"}),
    ("ijazah saya ditahan perusahaan sampai kontrak selesai",
     {"UU-27-2026-78", "UU-27-2026-79"}),
]


def uji_kueri():
    try:
        from pencarian_semantik import PencarianOtak
        pencarian = PencarianOtak()
    except Exception as e:  # fastembed/model tidak tersedia
        print(f"lewati uji kueri semantik: {e}")
        return []
    gagal = []
    for kueri, harap in KUERI_UJI:
        hasil = pencarian.cari(kueri, k=3)
        ids = [h["id"] for h in hasil]
        status = "OK" if harap & set(ids) else "GAGAL"
        print(f"{status} {kueri[:45]}... -> {ids}")
        if status == "GAGAL":
            gagal.append(f"kueri {kueri!r}: {ids} tidak memuat {harap}")
    return gagal


def uji_putaran3():
    """Frasa utuh dan pembeda waris (murni Python, tanpa embedding)."""
    gagal = []
    # Token bebas tanpa frasa utuh tidak menghasilkan kecocokan.
    if _frasa_cocok(_token_frasa("anak luar kawin"),
                    _token_frasa("anak saya kawin di luar negeri")):
        gagal.append("frasa 'anak luar kawin' cocok pada token bebas")
    # Frasa utuh berurutan cocok.
    if not _frasa_cocok(_token_frasa("anak luar kawin"),
                        _token_frasa("status anak luar kawin saya")):
        gagal.append("frasa utuh 'anak luar kawin' tidak cocok")
    # Frasa satu token generik (df tinggi) tidak dihitung; khas ya.
    if _frasa_cocok(_token_frasa("anak"),
                    _token_frasa("anak saya meninggal"),
                    {"anak": 20}):
        gagal.append("token generik 'anak' ikut dihitung")
    if not _frasa_cocok(_token_frasa("radd"),
                        _token_frasa("sisa dibagi radd ke ibu"),
                        {"radd": 2}):
        gagal.append("token khas 'radd' tidak cocok")
    # Pembeda: klaster 186 kena penalti tanpa penanda luar kawin.
    if _penalti_pembeda("ibu dan anak perempuan membagi sisa waris",
                        "KHI-186") <= 0:
        gagal.append("KHI-186 tanpa penalti pada kueri waris biasa")
    if _penalti_pembeda("anak luar kawin menuntut waris ayahnya",
                        "KHI-186") != 0.0:
        gagal.append("KHI-186 kena penalti padahal penanda ada")
    if _penalti_pembeda("cucu menggantikan ayahnya yang meninggal "
                        "lebih dulu", "KHI-185-2") != 0.0:
        gagal.append("KHI-185-2 kena penalti padahal penanda ada")
    if _penalti_pembeda("anak angkat meminta bagian waris",
                        "KHI-209-1") != 0.0:
        gagal.append("KHI-209-1 kena penalti padahal penanda ada")
    if _penalti_pembeda("anak perempuan menerima separuh harta",
                        "KHI-209-1") <= 0:
        gagal.append("KHI-209-1 tanpa penalti pada kueri tanpa penanda")
    if _penalti_pembeda("bunga pinjaman daring", "SEOJK-19-2025-XIV") != 0.0:
        gagal.append("dokumen di luar klaster waris kena penalti")
    return gagal


def uji_putaran4():
    """Penanda berjarak kata (murni Python, tanpa embedding)."""
    gagal = []
    # Penanda disela kata lain tetap cocok dalam jarak terbatas.
    if _penalti_pembeda("anak laki-laki angkat meminta bagian waris",
                        "KHI-209-1") != 0.0:
        gagal.append("penanda 'anak angkat' gagal pada jarak kata")
    if _penalti_pembeda("anak perempuan angkat sejak kecil",
                        "KHI-209-1") != 0.0:
        gagal.append("penanda 'anak angkat' gagal pada 'anak perempuan angkat'")
    if _penalti_pembeda("cucu dari anak yang meninggal dua tahun "
                        "lebih dulu", "KHI-185-2") != 0.0:
        gagal.append("penanda 'meninggal lebih dulu' gagal pada jarak kata")
    if _penalti_pembeda("ia diangkat menjadi anak oleh pasangan itu",
                        "KHI-209-1") != 0.0:
        gagal.append("penanda 'diangkat anak' gagal pada jarak kata")
    # Token tersebar jauh atau urutan terbalik tidak cocok.
    if _penalti_pembeda("anak saya sudah dewasa dan sekarang angkat "
                        "bicara soal waris", "KHI-209-1") <= 0:
        gagal.append("token tersebar jauh ikut dianggap penanda")
    if _penalti_pembeda("angkat tangan soal anak perempuan waris",
                        "KHI-209-1") <= 0:
        gagal.append("urutan terbalik ikut dianggap penanda")
    return gagal


def main():
    gagal = uji_cakupan() + uji_putaran3() + uji_putaran4() + uji_kueri()
    if gagal:
        print("\n".join(f"GAGAL: {g}" for g in gagal))
        return 1
    print("semua uji pencarian semantik lulus")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
