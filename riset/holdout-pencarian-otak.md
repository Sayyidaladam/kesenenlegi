# Hold-out kueri pencarian otak v1

Status: DRAF KAJIAN — bukan nasihat hukum. Disusun 6 Desember 2026
untuk mengukur pencarian semantik korpus `otak/` secara jujur,
mengikuti pola hold-out taksonomi v3.

## Protokol (dibekukan sebelum dijalankan)

- Korpus: `tests/otak/korpus_holdout_kueri.json` — 20 kueri cerita
  warga berredaksi baru yang tidak memakai `frasa_kunci` korpus:
  16 kueri dalam cakupan tiga pilot (Waris/KHI 6, Pinjol 4,
  Ketenagakerjaan 6) dan 4 kueri di luar korpus (tanah, investasi
  bodong, KDRT, BPJS).
- Indeks, dokumen, dan frasa tidak diubah berdasarkan hasil
  putaran ini. Perbaikan apa pun adalah putaran berikutnya dengan
  hold-out baru.
- Ukuran: tepat-1 dan benar-dalam-tiga-teratas untuk kueri dalam
  korpus; skor teratas untuk kueri luar korpus (perilaku di luar
  cakupan).

## Hasil (6 Desember 2026)

**Tepat-1: 10/16 (62%). Tiga teratas: 12/16 (75%).**

| Kode | Hasil | Tiga teratas |
|---|---|---|
| H01 cucu pengganti | tepat-1 | KHI-185-2, KHI-186, anak-luar-kawin-186 |
| H02 istri non-Muslim | tepat-1 | KHI-171-C, KHI-96, KHI-193 |
| H03 anak angkat tanpa wasiat | tepat-1 | KHI-209-1, UUD-1945-28B-2, wasiat-wajibah-209 |
| H04 harta selama perkawinan | tepat-1 | KHI-96, UU-1-1974-35, KHI-193 |
| H05 anak nikah siri | tepat-1 | KHI-186, KHI-209-1, UU-1-1974-43-1 |
| H06 sisa pembagian (radd) | **gagal** | anak-luar-kawin-186, wasiat-wajibah-209, KHI-209-1 |
| H07 kontak darurat ditelepon | tepat-1 | kontak-darurat-data-pribadi, SEOJK-19-2025-VIII, PERPRES-27-2026 |
| H08 denda dari pinjaman awal | **gagal** | UU-8-1999-18, POJK-18-2017-22-26, kompensasi-pkwt-tanpa-mekanisme |
| H09 SLIK jelek padahal lunas | **gagal** (nyaris) | kontak-darurat-data-pribadi, UU-8-1999-18, POJK-18-2017-18 |
| H10 bunga pinjol maks per hari | **gagal** | UU-27-2026-87, PP-35-2021-15-17, PP-35-2021-38-39 |
| H11 akun ojol dibekukan | tepat-1 | PERPRES-27-2026-16, UU-27-2026-103-1, pekerja-platform-kemitraan |
| H12 kontrak 5 tahun | tepat-1 | PP-35-2021-8, UU-27-2026-310, UU-27-2026-82-2 |
| H13 PHK diam dianggap menerima | tepat-1 | PP-35-2021-38-39, PP-35-2021-18-20, UU-27-2026-98 |
| H14 rumus upah minimum | tepat-1 | PP-51-2023-26, UU-27-2026-138-139, SEOJK-19-2025-XIV |
| H15 alih daya bukan penunjang | tiga teratas | UU-27-2026-1-19, UUD-1945-28D-2, UU-27-2026-98 |
| H16 PKWT habis tanpa kompensasi | tiga teratas | kompensasi-pkwt-tanpa-mekanisme, PP-35-2021-15-17, UU-27-2026-88 |
| H17 sertifikat tumpang tindih | luar korpus | skor teratas 0,341 |
| H18 investasi bodong koperasi | luar korpus | skor teratas 0,403 |
| H19 KDRT | luar korpus | skor teratas 0,343 |
| H20 BPJS ditolak | luar korpus | skor teratas 0,251 |

## Pembacaan jujur

- Pencarian otak bekerja baik untuk kueri yang dekat dengan
  substansi pasal (10 tepat-1), tetapi **belum cukup untuk
  penetapan otomatis**: 4 dari 16 kueri dalam korpus tidak
  menemukan dokumen benar dalam tiga teratas.
- Kegagalan berpola: (a) konsep teknis tanpa padanan warga yang
  kuat di dokumen (radd pada H06; denda dari nilai pendanaan awal
  pada H08); (b) kueri pertanyaan faktual pendek (H10 "maksimal
  berapa per hari") kalah oleh dokumen ketenagakerjaan yang
  memuat kata "hari"; (c) H09 nyaris — pasal hak informasi debitur
  (POJK-18-2017-18) masuk tiga teratas tetapi pasal koreksi yang
  menjawab tidak.
- Kueri luar korpus menghasilkan skor teratas 0,251–0,403, di
  bawah skor lazim kueri dalam korpus (sekitar 0,45–0,55). Ambang
  skor sekitar 0,42 layak diuji sebagai penanda "di luar korpus",
  tetapi H18 (0,403) menunjukkan ambang itu rapuh untuk bidang
  tetangga (keuangan).
- Kesimpulan yang dipertahankan sama seperti taksonomi: peringkat
  hasil adalah alat bantu deteksi untuk diverifikasi manusia
  terhadap teks resmi, bukan penetapan otomatis.

## Perbaikan putaran berikutnya (belum dikerjakan)

1. Tambahkan ambang skor dan margin klarifikasi pada keluaran
   pencarian (pola pencocok taksonomi): di bawah ambang, hasil
   ditandai "mungkin di luar korpus".
2. Perkaya `frasa_kunci` bahasa warga untuk radd (KHI-193),
   denda dari nilai pendanaan (SEOJK-19-2025-XIV), dan koreksi
   SLIK sesudah lunas (POJK-18-2017-22-26) — lalu ukur dengan
   hold-out v2 yang baru, bukan korpus ini.
3. Pertimbangkan skor hibrida kata kunci seperti taksonomi untuk
   kueri faktual pendek.
