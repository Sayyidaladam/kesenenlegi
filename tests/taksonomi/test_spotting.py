#!/usr/bin/env python3
"""Uji issue spotting taksonomi: contoh dasar + cerita adversarial.

Jalankan: python3 tests/taksonomi/test_spotting.py
Keluar dengan kode 1 bila ada cerita yang bidang teratasnya keliru
atau kode teratasnya tidak sesuai harapan khusus.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "taksonomi"))
from issue_spotting import muat_subisu, peringkat  # noqa: E402

SUBISU = muat_subisu()

# (cerita, bidang harapan, kode harapan atau None)
KASUS = [
    # Contoh dasar lab
    ("Istri saya ingin bercerai karena suami tidak memberi nafkah", "KEL", None),
    ("Saya ingin menghitung bagian waris Islam untuk keluarga kami", "WAR", "WAR-01-02"),
    ("Sertifikat tanah kami tumpang tindih dengan milik tetangga", "TAN", "TAN-01-01"),
    ("Saya kena PHK dan pesangon belum dibayar", "KER", None),
    ("Belanja online barang tidak dikirim dan refund ditolak", "KON", "KON-02-01"),
    ("Perusahaan kami mengajukan PKPU karena utang menumpuk", "USA", None),
    ("Motor saya ditarik leasing karena menunggak fidusia", "KEU", None),
    ("Rumah kami kemalingan tadi malam", "PID", "PID-01-01"),
    ("Izin usaha saya dicabut oleh pemerintah daerah", "TUN", "TUN-01-01"),
    ("Data pribadi saya bocor dan dipakai pinjol", "DIG", "DIG-01-02"),
    ("Limbah pabrik mencemari sungai di desa kami", "LING", "LING-01-01"),
    ("BPJS menolak klaim operasi ibu saya", "KES", "KES-02-01"),
    ("Mitra bisnis melanggar kontrak kerja sama kami", "USA", None),
    ("Saya tertipu investasi bodong berkedok robot trading", "KEU", None),
    ("Suami saya memukul saya sampai lebam", "KEL", "KEL-05-01"),
    ("Tetangga berutang dengan surat utang dan tidak mau membayar", "PER", None),
    # Cerita adversarial berbahasa sehari-hari
    ("Suami saya selingkuh dan sekarang tinggal dengan perempuan lain, saya mau pisah", "KEL", None),
    ("Anak saya ditangkap polisi katanya bawa sabu, padahal cuma dititipi teman", "PID", None),
    ("Gaji saya sudah tiga bulan tidak dibayar perusahaan", "KER", None),
    ("Saya pinjam di aplikasi, bunganya mencekik dan diteror debt collector", "KEU", "KEU-03-01"),
    ("Tetangga membangun pagar di atas tanah saya tanpa izin", "TAN", None),
    ("Akun Instagram toko saya diambil alih orang dan dipakai menipu pembeli", "DIG", None),
    ("Kakak menguasai rumah warisan dan tidak mau membagi ke adik-adik", "WAR", None),
    ("Saya beli motor bekas ternyata suratnya palsu", "KON", None),
    ("Pemerintah membongkar warung saya tanpa ganti rugi", "TUN", None),
    ("Pabrik membuang limbah ke sawah kami sampai padi mati", "LING", None),
    ("Rekan bisnis membawa kabur modal usaha bersama", "USA", None),
    ("Saya dituduh mencemarkan nama baik karena menulis ulasan di Google", "DIG", None),
    ("Istri saya dipukul suaminya sampai masuk rumah sakit", "KEL", "KEL-05-01"),
    ("Suami meninggal, mertua menuntut semua harta padahal ada anak kecil", "WAR", None),
    ("Saya bekerja 12 jam sehari tanpa lembur dan tanpa kontrak", "KER", None),
    ("Sertifikat tanah saya hilang, mau urus penggantinya", "TAN", None),
    ("Anak saya dibully di sekolah sampai tidak mau berangkat", "PID", None),
    ("Saya mau buat wasiat untuk anak angkat saya", "WAR", "WAR-04-01"),
    ("Tagihan listrik melonjak tiga kali lipat padahal pemakaian sama", "KON", None),
    # Temuan audit AI: false positive yang harus hilang
    ("Atap rumah saya bocor, developer tidak mau memperbaiki", "TAN", None),
    ("Pejabat itu diduga korupsi dana desa", "PID", None),
    ("KTP saya dipakai orang untuk pinjol, sekarang saya ditagih terus", "DIG", "DIG-01-02"),
    ("BPJS saya tidak aktif sejak bulan lalu", "KES", "KES-02-01"),
    ("Suami saya menikah siri tanpa izin saya", "KEL", "KEL-02-03"),
    ("Anak saya dilecehkan tetangga", "PID", "PID-01-05"),
    ("Saya kecanduan judi slot online", "DIG", "DIG-02-03"),
    ("Kami digusur paksa dari lahan yang sudah kami tempati 20 tahun", "TAN", "TAN-02-04"),
    ("Tanah kami hanya pegang girik, belum ada sertifikat", "TAN", None),
    ("Ijazah saya ditahan perusahaan", "KER", "KER-02-03"),
    ("Nama saya blacklist, tidak bisa kredit di bank mana pun", "KEU", "KEU-01-03"),
    ("Saya dibegal di jalan pulang kerja", "PID", "PID-01-01"),
    ("Gaji saya dipotong tanpa alasan jelas", "KER", None),
    ("Tanah sengketa kami sudah bertahun-tahun tidak selesai", "TAN", None),
]


def main():
    gagal = 0
    for cerita, bidang_harap, kode_harap in KASUS:
        hasil = peringkat(cerita, SUBISU)
        teratas = hasil[0][0] if hasil else "(tidak ada)"
        bidang = teratas.split("-")[0] if hasil else "-"
        ok = bidang == bidang_harap and (kode_harap is None or teratas == kode_harap)
        if not ok:
            gagal += 1
            kandidat = [(k, f) for k, f in hasil[:3]]
            print(f"[GAGAL] harap {bidang_harap}/{kode_harap} dapat {teratas} :: {cerita}")
            print(f"        kandidat: {kandidat}")
    print(f"\n{len(KASUS) - gagal}/{len(KASUS)} kasus lulus")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
