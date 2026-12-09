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

## Perbaikan putaran 2 dan hold-out v2 (6 Desember 2026)

Perbaikan yang dikerjakan: skor hibrida 0,85 semantik + 0,15
tumpang-tindih kata kunci; ambang skor 0,42 menandai kueri yang
mungkin di luar korpus; margin di bawah 0,05 menandai peringkat
yang perlu klarifikasi; pengayaan `frasa_kunci` bahasa warga pada
KHI-193 (radd), SEOJK-19-2025-XIV (denda), dan
POJK-18-2017-22-26 (SLIK sesudah lunas). Korpus v1 sesudah
perbaikan berstatus data penyesuaian (tepat-1 11/16, tiga teratas
15/16) — bukan bukti perbaikan independen.

Hold-out v2 (`tests/otak/korpus_holdout_kueri_v2.json`, 20 kueri
baru dibekukan sesudah perbaikan dan sebelum dijalankan):

**Tepat-1: 7/16 (44%). Tiga teratas: 11/16 (69%).**
Penanda luar korpus benar pada 2 dari 4 kueri luar korpus.

Pembacaan jujur:

- Perbaikan yang ditargetkan menggeneralisasi sebagian: radd
  (V02 tepat-1), SLIK sesudah lunas (V08 tepat-1), dan bunga
  harian (V09 tepat-1) kini ditemukan; denda (V07) masuk tiga
  teratas.
- Tetapi tepat-1 keseluruhan **turun** dari v1. Kegagalan baru
  berpola: dokumen KHI-186 (anak luar kawin) menarik kueri waris
  berunsur anak/perempuan/meninggal (V01 cucu perempuan, V03 anak
  angkat); pasal transisi UU-27-2026-310 mengalahkan pasal PKWT
  (V12); konsep pekerja platform mengalahkan pasal alih daya
  (V16); kueri data KTP (V10) berhenti di pasal perbaikan data,
  bukan dasar pemrosesan.
- Penanda luar korpus gagal pada tilang elektronik (skor 0,519,
  didorong tumpang-tindih kata) dan perundungan anak (0,461,
  ditarik UUD 28B ayat (2) hak anak yang memang berdekatan).
- Kesimpulan tetap: pencarian otak adalah alat bantu deteksi
  untuk diverifikasi manusia; tepat-1 44% pada kueri independen
  menegaskan ia tidak boleh menetapkan pasal atau temuan secara
  otomatis.

Perbaikan putaran berikutnya (belum dikerjakan):

1. Batasi dorongan kata kunci pada pencocokan frasa
   `frasa_kunci` utuh, bukan tumpang-tindih token bebas, agar
   kata generik ("surat", "anak") tidak menggelembungkan skor.
2. Perkaya dokumen konsep waris dengan pembeda eksplisit
   (pengganti vs anak luar kawin vs anak angkat) dan pasal alih
   daya dengan frasa "outsourcing pekerjaan penunjang".
3. Nilai model embedding yang lebih besar, lalu ukur dengan
   hold-out v3 baru.

## Putaran 3 (8 Desember 2026)

Hold-out v3 (`tests/otak/korpus_holdout_kueri_v3.json`, 25 kueri:
19 dalam korpus, 6 luar korpus) dibekukan 8 Desember 2026 sebelum
pengukuran putaran 3, SHA-256
`d0f77670331d86c765dbe3fcffc944ce27b1eb374c8c1aa98da8be0df975c263`.
Korpus saat pengukuran: 19 peraturan, 62 pasal, 3 putusan/SEMA,
10 konsep (sesudah ingest Permenaker 7/2026).

Baseline v3 dengan kode putaran 2 apa adanya: **tepat-1 12/19,
tiga teratas 16/19, penanda luar korpus benar 5/6.**

Perbaikan putaran 3 (disetel hanya pada korpus penyesuaian
v1+v2 dan 7 kueri kurasi; v3 tidak dipakai menyetel):

1. Komponen kata kunci menjadi campuran skor frasa utuh (0,7)
   dan tumpang-tindih token (0,3). Frasa utuh saja menurunkan
   tepat-1 penyesuaian (18/32) dan tiga teratas (25/32); campuran
   menghasilkan tepat-1 20/32, tiga teratas 26/32, penanda luar
   korpus 8/8 — melawan baseline token 19/32, 26/32, 7/8.
   Frasa satu token hanya dihitung bila khas (df <= 3 antar
   dokumen atau mengandung digit/%).
2. Pembeda klaster waris: KHI-186, KHI-185-2, dan KHI-209-1
   (beserta konsep pasangannya) menerima penalti 0,08 bila kueri
   tidak memuat penanda khas klaster itu (mis. "luar kawin",
   "menggantikan", "anak angkat").
3. Model embedding dinilai pada penyesuaian: mpnet-base-v2
   tepat-1 19/32, tiga teratas 29/32, luar korpus 8/8 melawan
   MiniLM 18/32, 25/32, 8/8 (kode frasa-penalti saat penilaian).
   Kriteria yang ditetapkan sebelum pengukuran — tepat-1 membaik
   >= 2 tanpa memperburuk penanda luar korpus — tidak terpenuhi
   (selisih tepat-1 hanya 1), jadi model lama dipertahankan;
   mpnet dicatat kandidat putaran berikut dengan kriteria tiga
   teratas yang dibekukan di muka. multilingual-e5-large tidak
   dinilai pada putaran ini (ukuran unduhan terhadap waktu VM).

Hasil akhir v3 sesudah perbaikan: **tepat-1 11/19, tiga teratas
15/19, penanda luar korpus benar 5/6.** Pengukuran antara dengan
frasa utuh saja (sebelum campuran dipilih dari bukti v1/v2)
mencatat 9/19, 14/19, 6/6; keduanya dilaporkan apa adanya.

Pembacaan jujur:

- Pembeda waris bekerja pada pola yang ditargetkan: W02 (ibu +
  anak perempuan, sisa radd) kini tepat-1 KHI-193 dan W07
  (saudara berpindah agama) tepat-1 KHI-171-C; keduanya gagal
  tepat-1 pada baseline karena ditarik KHI-209/KHI-185.
- Tetapi W03 (anak perempuan angkat, ayah angkat wafat tanpa
  wasiat) keluar dari tiga teratas: penanda "anak angkat" tidak
  cocok sebagai substring pada "anak perempuan angkat", sehingga
  KHI-209-1 ikut terpenalti. Ini kegagalan penanda yang baru
  terlihat pada v3; memperbaikinya dari v3 dilarang disiplin
  hold-out, jadi dicatat sebagai bahan putaran 4 (penanda
  berjarak kata), dan v3 berstatus data penyesuaian sesudah
  putaran ini.
- Kegagalan lain yang bertahan dari baseline: K03 (pengaduan
  tak dijawab -> POJK-22-2023-72-78), K04 (klausula baku ->
  UU-8-1999-18), E04 (PKWT tak tertulis -> Pasal 85); E01/E03
  membaik ke tiga teratas. X01 (akta kelahiran hilang) tetap
  lolos ambang pada skor 0,420 persis di batas.
- Kesimpulan tidak berubah: tepat-1 sekitar 58% pada kueri
  independen menegaskan pencarian otak adalah alat bantu
  deteksi yang wajib diverifikasi manusia terhadap teks resmi,
  bukan penetapan otomatis.

## Putaran 4 (9 Desember 2026) — kriteria dibekukan sebelum pengukuran

Hold-out v4 (`tests/otak/korpus_holdout_kueri_v4.json`, 25 kueri:
19 dalam korpus, 6 luar korpus) dibekukan 9 Desember 2026 sebelum
pengukuran apa pun pada putaran ini, SHA-256
`4c0daf624fe394f71826ffb944113b12a6579401d023645dcf4ce169b1895ce8`.
Korpus saat pengukuran: main 92fe7aa (19 peraturan, 62 pasal,
3 putusan/SEMA, 10 konsep). Hold-out v1+v2+v3 berstatus korpus
penyesuaian (51 kueri dalam korpus, 14 luar korpus) untuk
penyetelan putaran ini; v4 hanya diukur.

Perbaikan yang dinilai putaran ini, dari catatan putaran 3:

1. Penanda pembeda berjarak kata: penanda klaster waris cocok
   bila token-tokennya muncul berurutan dalam kueri dengan jarak
   terbatas antar-token (mis. "anak angkat" cocok pada "anak
   laki-laki angkat"), tanpa membuka tumpang-tindih token bebas.
   **Kriteria adopsi (dibekukan di muka):** penanda berjarak kata
   diadopsi bila pada korpus penyesuaian v1+v2+v3 tepat-1 dan
   tiga teratas tidak turun dari kode putaran 3 dan penanda luar
   korpus benar tidak turun; jarak maksimum dipilih dari bukti
   penyesuaian saja.
2. Model embedding: mpnet-base-v2 dinilai melawan MiniLM dengan
   kode akhir putaran 4 yang sama. **Kriteria adopsi (dibekukan
   di muka, berbasis tiga teratas):** mpnet diadopsi bila pada
   v4 tiga teratas naik >= 2 kueri dibanding MiniLM, tepat-1
   tidak turun, dan penanda luar korpus benar tidak turun. Bila
   kriteria tidak terpenuhi, MiniLM dipertahankan dan selisihnya
   dicatat apa adanya.

### Hasil putaran 4 (9 Desember 2026)

Baseline v4 dengan kode putaran 3 apa adanya (MiniLM):
**tepat-1 7/19, tiga teratas 13/19, penanda luar korpus benar 6/6.**

Penanda berjarak kata disetel pada korpus penyesuaian v1+v2+v3:
jarak 0 (setara substring) mencatat tepat-1 31/51, tiga teratas
41/51, luar korpus 13/14; jarak 1, 2, dan 3 masing-masing
32/51, 42/51, 13/14. Kriteria adopsi terpenuhi (tidak ada
ukuran yang turun), dan jarak 2 dipilih. Pada v3 (kini
penyesuaian) W03 kembali tepat-1 KHI-209-1.

Hasil akhir v4 dengan kode putaran 4 (MiniLM): **tepat-1 7/19,
tiga teratas 14/19, penanda luar korpus benar 6/6.** Klaster
waris: 7/7 masuk tiga teratas dan 5 tepat-1, termasuk W01
(cucu dari anak yang meninggal dua tahun lebih dulu ->
KHI-185-2) dan W03 (anak laki-laki angkat -> KHI-209-1) yang
memakai pola berjarak kata. Kegagalan tiga teratas berpindah ke
keuangan dan ketenagakerjaan: K01 (penagih membocorkan utang ke
atasan), K03 (laporan tak dibalas), K04 (klausula ubah sepihak),
E03 (pencatatan perjanjian alih daya), E04 (PKWT tak tertulis).

Penilaian model dengan kode putaran 4 yang sama: mpnet-base-v2
mencatat v4 tepat-1 9/19, tiga teratas 14/19, luar korpus 6/6,
dan pada penyesuaian 35/51, 47/51, 13/14 melawan MiniLM
32/51, 42/51, 13/14. **Kriteria adopsi yang dibekukan di muka
tidak terpenuhi**: tiga teratas v4 mpnet tidak naik >= 2 dari
MiniLM (14 melawan 14), walaupun tepat-1 naik 2. MiniLM
dipertahankan sesuai kriteria; mpnet dicatat kandidat putaran
berikut dan kriteria berikutnya harus diputuskan sebelum
pengukuran, bukan sesudah melihat angka ini.

Pembacaan jujur: penanda berjarak kata memperbaiki klaster
waris secara terukur pada penyesuaian dan v4, tetapi tepat-1
v4 keseluruhan tetap 7/19 (37%) — pencarian otak tetap alat
bantu deteksi yang wajib diverifikasi manusia terhadap teks
resmi, bukan penetapan otomatis. v4 berstatus data penyesuaian
sesudah putaran ini.
