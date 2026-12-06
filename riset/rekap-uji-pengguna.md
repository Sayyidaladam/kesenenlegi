# Rekap Uji Pengguna — Wawancara Intake Bantuan Hukum

Panduan mengubah lembar observasi sesi uji pengguna pertama (Sabtu, 12 Desember 2026; protokol di [uji-pengguna-intake.md](uji-pengguna-intake.md)) menjadi rekap temuan dan daftar perbaikan. Tujuannya: sesudah sesi, hasil tinggal diisi dan dijalankan — bukan disusun dari nol. Seluruh data uji bersifat sintetis; dokumen ini bukan nasihat hukum.

## 1. Alur rekap sesudah sesi

1. **Salin lembar observasi ke CSV.** Setiap titik bingung yang teramati menjadi satu baris CSV dengan format pada bagian 2. Satu peserta pada satu skenario dapat menghasilkan beberapa baris (satu per langkah wawancara yang bermasalah).
2. **Jalankan skrip rekap** (bagian 3) untuk memperoleh tabulasi otomatis.
3. **Baca keluaran dengan ambang tindak lanjut** (bagian 4): mana yang wajib diperbaiki sebelum uji server, mana yang dicatat.
4. **Ubah temuan menjadi perbaikan** (bagian 5): redaksi pertanyaan di YAML intake dan kandidat kata kunci taksonomi.
5. **Tulis ringkasan temuan** sebagai catatan riset lanjutan dan bahas sebelum uji server 17 Desember 2026, agar perbaikan naskah ikut teruji di server. Target penyelesaian rekap: paling lambat 3 hari sesudah sesi (sesuai protokol bagian 9).

## 2. Format CSV observasi

Satu baris per titik bingung. Kolom wajib:

| Kolom | Isi | Nilai yang sah |
|---|---|---|
| `peserta` | Kode peserta, **tanpa nama asli** (etika protokol bagian 8) | `P1`–`P8` |
| `skenario` | Skenario yang dikerjakan | `S1`–`S8` (protokol bagian 4) |
| `langkah_wawancara` | Langkah wawancara tempat titik bingung terjadi | Salah satu dari 8 langkah lembar observasi: Data pemohon; Kategori masalah; Uraian masalah; Pihak lawan; Urgensi; Langkah yang sudah ditempuh; Harapan pemohon; Ringkasan akhir |
| `titik_bingung` | Deskripsi singkat kebingungan/kesalahan tafsir yang teramati | Teks bebas, konsisten antarbaris untuk kebingungan yang sama agar terkelompok |
| `kutipan_peserta` | Ucapan peserta apa adanya saat titik bingung terjadi | Teks bebas (boleh kosong bila tidak tercatat) |
| `tingkat` | Keparahan titik bingung | `menghalangi` (peserta tidak bisa melanjutkan; setara skor 3), `mengganggu` (salah tafsir/ragu berat; skor 2), `kecil` (ragu ringan; skor 1) |
| `kategori_masalah` | Kode taksonomi yang terkait temuan | Kode sub-isu/kategori dari [taksonomi](../taksonomi/taksonomi-masalah-hukum.csv), mis. `KEU-03-01` |
| `usulan_perbaikan` | Usulan perbaikan dari fasilitator/pengamat | Teks bebas (boleh kosong) |

Kolom opsional untuk metrik keberhasilan tugas (protokol bagian 6):

| Kolom | Isi | Nilai yang sah |
|---|---|---|
| `tugas_selesai` | Apakah peserta menyelesaikan skenario sampai ringkasan | `ya` / `tidak` |
| `bidang_tepat` | Apakah bidang pilihan peserta sesuai kode harapan skenario | `ya` / `tidak` |

Isi kolom opsional secara konsisten pada baris-baris peserta-skenario yang sama; skrip menghitung satu nilai per pasangan peserta-skenario (`tidak` menang bila barisnya tidak konsisten). Bila kedua kolom tidak ada, bagian keberhasilan tugas tidak dicetak.

Contoh terisi (data contoh sintetis, bukan hasil sesi nyata): [contoh-observasi-uji-pengguna.csv](contoh-observasi-uji-pengguna.csv) — 12 baris menjangkau skenario S1–S8 dan ketiga tingkat.

## 3. Menjalankan skrip

```bash
python3 scripts/rekap_uji_pengguna.py observasi-uji-12-desember.csv
python3 scripts/rekap_uji_pengguna.py observasi-uji-12-desember.csv --keluaran rekap-uji-12-desember.md
```

Skrip hanya memakai pustaka baku Python. CSV kosong, berkas tidak ditemukan, atau kolom wajib hilang menghasilkan pesan `GALAT:` yang menyebut kolom yang hilang dan berhenti dengan kode keluar 1. Skenario di luar S1–S8 dan nilai `tingkat` yang tidak dikenal menghasilkan `PERINGATAN:` per baris (nilai tingkat tak dikenal dihitung sebagai `kecil`).

## 4. Membaca keluaran

Keluaran Markdown berisi lima bagian:

1. **Ringkasan** — total observasi, peserta dan skenario tercakup, sebaran tingkat. Periksa dulu kelengkapan: peserta atau skenario yang tidak muncul berarti lembar observasinya belum tersalin.
2. **Observasi per skenario** — skenario dengan kolom Menghalangi terbanyak adalah skenario yang paling bermasalah; skenario tumpang tindih (S6, S7, S8) wajar lebih tinggi, tetapi titik menghalangi di skenario bidang tunggal (S1–S5) adalah sinyal perbaikan paling mendesak.
3. **Observasi per langkah wawancara** — langkah dengan total tertinggi adalah langkah yang redaksinya paling perlu ditinjau. Langkah Kategori masalah yang tinggi menandakan masalah *issue spotting* (daftar bidang/pemilah), bukan sekadar redaksi.
4. **Titik bingung terurut keparahan, lalu frekuensi** — daftar kerja utama. Ambang tindak lanjut:
   - `menghalangi` (berapa pun frekuensinya): wajib diperbaiki sebelum uji server 17 Desember 2026.
   - `mengganggu` yang teramati pada ≥2 peserta: perbaiki sebelum uji server.
   - `kecil`: catat sebagai kandidat perbaikan; kerjakan bila polanya berulang atau perbaikannya murah (mis. satu kata kunci baru).
   Kutipan peserta di bawah tabel adalah bukti mentahnya — pakai kata-kata peserta itu sendiri saat menulis ulang pertanyaan.
5. **Keberhasilan tugas per skenario** (bila kolom opsional ada) — bandingkan `bidang_tepat` dengan target formatif protokol: ≥75% tepat pada skenario bidang tunggal. Skenario tumpang tindih tidak ditargetkan; yang dinilai adalah alasan pilihan peserta, bukan ketepatannya.
6. **Usulan perbaikan per langkah wawancara** — daftar usulan fasilitator terkelompok; gabungkan usulan yang sama sebelum mengubahnya menjadi tugas perbaikan.

## 5. Dari temuan ke perbaikan

- **Titik bingung redaksi** (istilah tidak dikenal, pertanyaan dijawab tidak sesuai maksud) → perbaiki pertanyaan terkait di `docassemble/kesenenlegi/data/questions/intake-bantuan-hukum.yml`. Petakan langkah ke pertanyaan: Data pemohon → blok data pemohon; Kategori masalah → pilihan `kategori_masalah`; Uraian masalah → `uraian_masalah`; Pihak lawan → `pihak_lawan`; Urgensi → `urgensi`; Langkah yang sudah ditempuh → blok langkah; Harapan pemohon → `harapan`; Ringkasan akhir → templat ringkasan permohonan. Utamakan kata-kata peserta dari kolom `kutipan_peserta` sebagai bahan redaksi baru.
- **Kata/frasa baru dari ucapan peserta** (mis. "girik", "KTP dipakai orang") → kandidat kata kunci pada sub-isu terkait di `taksonomi/taksonomi-masalah-hukum.csv`. Tambahkan sebagai kata kunci tutur warga, lalu jalankan `python3 tests/taksonomi/test_spotting.py` dan pemeriksa repo; jangan menyetel kata kunci dari korpus hold-out (hold-out adalah alat ukur, bukan bahan latihan).
- **Bidang terpilih menyimpang pada skenario tumpang tindih** (S6 pinjol, S7 KDRT, S8 penyalahgunaan data) → jangan memaksa satu bidang yang "benar"; tambahkan atau pertajam **pertanyaan klarifikasi pemilah** di wawancara (mis. untuk pinjol: utang yang belum dibayar, ancaman penagihan, atau data dipakai orang lain) agar peserta memilih jalur dengan sadar. Ini sejalan kesimpulan hold-out v3: pertanyaan klarifikasi dan pilihan pemohon adalah penentu, kategori tidak ditetapkan diam-diam.
- **Ringkasan akhir dinilai tidak mencerminkan masalah** → perbaiki templat ringkasan dan urutan pertanyaan yang mengisinya; tandai bagian ringkasan yang ditunjuk peserta.
- Setiap perbaikan dicatat sebagai PR terpisah per kelompok temuan (redaksi YAML; kata kunci taksonomi) dan harus lulus `python3 scripts/check_files.py` sebelum uji server 17 Desember 2026, agar naskah yang teruji di server adalah naskah hasil perbaikan.

## 6. Contoh keluaran skrip

Keluaran `python3 scripts/rekap_uji_pengguna.py riset/contoh-observasi-uji-pengguna.csv` atas data contoh sintetis (ringkas; keluaran penuh memuat tabel per langkah, kutipan, dan usulan perbaikan):

```markdown
# Rekap Uji Pengguna — Wawancara Intake Bantuan Hukum

Sumber data: `contoh-observasi-uji-pengguna.csv`

## Ringkasan

- Total observasi titik bingung: **12**
- Peserta teramati: **6** (P1, P2, P3, P4, P5, P6)
- Skenario tercakup: **8** (S1, S2, S3, S4, S5, S6, S7, S8)
- Sebaran tingkat: menghalangi 3, mengganggu 5, kecil 4

## Observasi per skenario

| Skenario | Total | Menghalangi | Mengganggu | Kecil |
| --- | --- | --- | --- | --- |
| S1 | 2 | 0 | 1 | 1 |
| S6 | 2 | 1 | 1 | 0 |
| S7 | 2 | 1 | 1 | 0 |
| S8 | 2 | 1 | 1 | 0 |
| S2 | 1 | 0 | 0 | 1 |
| S3 | 1 | 0 | 0 | 1 |
| S4 | 1 | 0 | 1 | 0 |
| S5 | 1 | 0 | 0 | 1 |

## Titik bingung (terurut keparahan, lalu frekuensi)

| Tingkat tertinggi | Kali teramati | Langkah | Titik bingung | Skenario | Kategori masalah terkait |
| --- | --- | --- | --- | --- | --- |
| menghalangi | 1 | Kategori masalah | Peserta bingung memilih antara Keuangan dan Pidana | S6 | KEU-03-01 |
| menghalangi | 1 | Ringkasan akhir | Ringkasan tidak menyebut kebutuhan perlindungan segera | S7 | KEL-05-01 |
| menghalangi | 1 | Uraian masalah | Peserta mengira dirinya berutang pinjol | S8 | DIG-01-02 |
| mengganggu | 1 | Kategori masalah | Peserta memilih Keuangan bukan Digital | S8 | DIG-01-02 |
| mengganggu | 1 | Kategori masalah | Peserta memilih bidang Anak bukan Keluarga & perkawinan | S1 | KEL-01-02 |

## Keberhasilan tugas per skenario

Kolom `tugas_selesai` (satu nilai per peserta-skenario; ya dari total):

| Skenario | Ya | Total | Persentase |
| --- | --- | --- | --- |
| S1 | 1 | 1 | 100% |
| S6 | 0 | 1 | 0% |
| S7 | 0 | 1 | 0% |
| S8 | 0 | 1 | 0% |
```

Pada data contoh ini, tiga titik `menghalangi` semuanya berada di skenario tumpang tindih (S6, S7, S8) dan menunjuk kebutuhan yang sama: pertanyaan klarifikasi pemilah dan ringkasan yang menyebut kebutuhan perlindungan — persis jenis perbaikan yang dibahas pada bagian 5.
