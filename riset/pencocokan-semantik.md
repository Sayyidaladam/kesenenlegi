# Rancangan Pencocokan Semantik untuk Issue Spotting Intake

Dokumen ini merancang pengganti pencocokan kata kunci murni pada
issue spotting intake, berdasarkan bukti dua putaran hold-out:
kata kunci mencapai 10/26 (38%) pada hold-out v1 dan 12/26 (46%)
pada hold-out v2 sesudah perbaikan morfologi dan kosakata. Hambatan
utamanya bukan struktur taksonomi, melainkan generalisasi ke
kosakata warga dan tumpang tindih antar-bidang.

## Rancangan

Komponen: `tests/taksonomi/pencocok_semantik.py`.

1. **Dokumen sub-isu.** Setiap sub-isu taksonomi (113 baris) menjadi
   satu dokumen berisi label, definisi, contoh masalah, dan kata
   kunci. Taksonomi tetap sumber kebenaran; tidak ada label baru.
2. **Embedding lokal.** Dokumen dan cerita warga di-embedding dengan
   model multibahasa `paraphrase-multilingual-MiniLM-L12-v2` dalam
   format ONNX (fastembed). Model berjalan **lokal di server lab**;
   teks cerita pemohon bantuan hukum tidak dikirim ke API eksternal.
   Model diunduh sekali (±120 MB) lalu bekerja luring.
3. **Skor bidang.** Kemiripan kosinus cerita ke tiap sub-isu; skor
   bidang adalah kemiripan tertinggi sub-isu di bidang itu.
4. **Hibrida kata kunci.** Skor akhir = 0,8 × semantik + 0,2 × skor
   kata kunci ternormalisasi (pengklasifikasi stemming yang sudah
   ada). Kata kunci menjaga presisi istilah khas seperti SKPKB,
   PKPU, dan hadhanah; semantik menjangkau kosakata yang belum ada
   di kata kunci (dispensasi kawin, PTSL, IGD, jamu BPOM).
5. **Keluaran tiga teratas + margin.** Sistem tidak menetapkan satu
   bidang secara diam-diam. Ia menyerahkan tiga bidang teratas
   beserta sub-isu terdekat dan selisih skor (margin) ke langkah
   klarifikasi.

## Alur intake yang dirancang

1. Pemohon menulis uraian masalah dengan bahasanya sendiri.
2. Pencocok semantik mengusulkan tiga bidang teratas.
3. Bila margin bidang pertama dan kedua di bawah 0,1, wawancara
   mengajukan pertanyaan klarifikasi dari kolom Pertanyaan
   Klarifikasi milik bidang-bidang itu sebelum kategori ditetapkan.
4. Bila margin besar, wawancara tetap menampilkan bidang usulan
   sebagai pilihan yang dapat dikoreksi pemohon ("Masalah Anda
   tampaknya tentang …; benar?"), karena kesalahan percaya diri
   tetap terjadi (lihat kegagalan di bawah).
5. Kategori final adalah pilihan pemohon sesudah klarifikasi,
   bukan tebakan mesin. Mesin mempersempit pilihan; manusia
   memutuskan.

## Hasil pengukuran (tolok ukur pengembangan)

Korpus hold-out v1 dan v2 kini berstatus tolok ukur pengembangan
(keduanya telah dilihat selama perancangan), sehingga angka berikut
adalah bukti awal, bukan validasi akhir:

| Metode | v1 (26) | v2 (26) |
|---|---|---|
| Kata kunci (sesudah perbaikan) | 25/26* | 12/26 |
| Semantik murni | 19/26 | 21/26 |
| Hibrida 0,8 semantik + 0,2 kata kunci | 25/26 | 20/26 |
| Bidang benar dalam 3 teratas (hibrida) | 26/26 | 26/26 |

*25/26 pada v1 adalah hasil penyesuaian (kata kunci diperbaiki dari
temuan v1), bukan generalisasi. Perbandingan yang jujur adalah v2:
hibrida 20/26 (77%) melawan kata kunci 12/26 (46%).

Kegagalan hibrida yang tersisa adalah tumpang tindih yang sah:
deposit kontrakan terbaca Konsumen, kuasa menjual tanah warisan
seri Tanah/Perdata, pencabutan izin usaha terbaca Usaha bukan TUN,
pencemaran nama baik terbaca Pidana bukan Digital, merek ditiru
terbaca Konsumen karena kata marketplace, denda pinjaman resmi
terbaca Perdata. Sebagian kesalahan itu percaya diri (margin
besar), sehingga langkah konfirmasi pemohon pada alur di atas tidak
boleh dihilangkan.

## Batasan dan risiko

- **Bukti akhir belum ada.** Validasi memerlukan korpus hold-out v3
  yang disusun sesudah rancangan ini dibekukan, dengan protokol
  yang sama: satu kali uji, tanpa mengubah bobot atau dokumen
  berdasarkan hasilnya.
- **Model multibahasa umum**, bukan model hukum Indonesia. Istilah
  khas daerah dan singkatan (PTSL, SKPKB) ditolong komponen kata
  kunci, bukan semantik.
- **Privasi:** embedding lokal menjaga teks intake tetap di server
  lab. Bila kelak memakai API embedding eksternal, itu keputusan
  tata kelola data tersendiri yang memerlukan persetujuan eksplisit;
  rancangan ini tidak mengasumsikannya.
- **Operasional:** model ONNX memerlukan ±120 MB ruang dan memori
  moderat; cocok dijalankan di server uji Docassemble yang sama
  atau layanan kecil terpisah. Vektor 113 sub-isu dihitung sekali
  saat taksonomi berubah.
- Pencocok ini alat bantu triase, **bukan nasihat hukum** dan bukan
  pengganti penilaian advokat atau paralegal.

## Langkah berikutnya

1. Bekukan rancangan ini (bobot 0,8; margin 0,1; dokumen sub-isu
   dari taksonomi saat ini).
2. Susun korpus hold-out v3 (26 kasus nyata baru) dan uji satu kali.
3. Bila v3 menguatkan hasil v2, integrasikan ke wawancara intake:
   uraian bebas → tiga usulan bidang → pertanyaan klarifikasi →
   kategori pilihan pemohon, lalu uji pada server Docassemble.
