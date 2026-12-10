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

## Putaran 5 (10 Desember 2026) — kriteria dibekukan sebelum pengukuran

Hold-out v5 (`tests/otak/korpus_holdout_kueri_v5.json`, 25 kueri:
19 dalam korpus, 6 luar korpus) dibekukan 10 Desember 2026
sebelum pengukuran apa pun pada putaran ini, SHA-256
`aeca7b63f20e359773b41535feac6581f880c0417db13d58dc0ad64ebc8657d5`.
Korpus saat pengukuran: main 3ef34a25 (22 peraturan, 71 pasal,
5 putusan/SEMA, 11 konsep). Hold-out v1+v2+v3+v4 berstatus
korpus penyesuaian (70 kueri dalam korpus, 20 luar korpus)
untuk penyetelan putaran ini; v5 hanya diukur.

Perbaikan yang dinilai putaran ini, disasar pada klaster
keuangan dan ketenagakerjaan tempat kegagalan v4 berpindah
(K01, K03, K04, E03, E04):

1. Pengayaan `frasa_kunci` bahasa warga pada sembilan pasal
   sasaran (POJK-22-2023-62-2 penagihan, POJK-22-2023-72-78
   pengaduan, UU-8-1999-18 klausula baku, PERMENAKER-7-2026-5
   pencatatan alih daya, UU-27-2026-85 PKWT tidak tertulis,
   UU-27-2026-95-2-3 dan UU-27-2026-98 batas alih daya,
   PP-35-2021-8 dan UU-27-2026-82-2 durasi PKWT), diturunkan
   dari substansi norma dan uraian register, termasuk varian
   morfologi me-/di- kata warga (mis. "membocorkan utang",
   "menagih ke kantor").
2. Pembeda klaster keuangan/ketenagakerjaan mengikuti pola
   pembeda waris: dokumen platform (pekerja-platform-
   kemitraan, UU-27-2026-102-2-4, UU-27-2026-103-1,
   PERPRES-27-2026-16, PERPRES-27-2026-12), dokumen SLIK
   (POJK-18-2017-22-26, POJK-18-2017-18,
   slik-data-disengketakan), pencatatan PKWT (UU-27-2026-87),
   alih daya rezim lama (PP-35-2021-18-20), dan hak konsumen
   umum (UU-8-1999-4) menerima penalti 0,08 bila kueri tidak
   memuat penanda khas klaster itu, dengan pencocokan penanda
   berjarak kata <=2 token penyela seperti putaran 4.

**Kriteria adopsi (dibekukan di muka):** perbaikan diadopsi
bila pada korpus penyesuaian v1+v2+v3+v4 tiga teratas naik
>= 2 kueri dibanding baseline kode putaran 4, tepat-1 tidak
turun, dan penanda luar korpus benar tidak turun. Model
embedding tetap MiniLM; kriteria model tidak dibuka pada
putaran ini.

### Hasil putaran 5 (10 Desember 2026)

Baseline kode putaran 4 pada korpus penyesuaian: **tepat-1
33/70, tiga teratas 55/70, penanda luar korpus benar 19/20**
(v1 10/16, 14/16, 4/4; v2 7/16, 11/16, 4/4; v3 10/19, 16/19,
5/6; v4 6/19, 14/19, 6/6). Tepat-1 v4 satu lebih rendah
daripada laporan putaran 4 (7/19) karena korpus bertambah:
KHI-185-1 yang masuk sesudah putaran 4 mengalahkan KHI-185-2
pada W01; tiga teratas v4 sama 14/19 dan himpunan kegagalan
tiga teratas sama persis (K01, K03, K04, E03, E04).

Tiga varian disetel berurutan hanya pada korpus penyesuaian.
Pengayaan frasa saja: tepat-1 39/70, tiga teratas 60/70, luar
korpus 19/20 — memenuhi kriteria tetapi menimbulkan regresi
E01/E02 v4 (UU-27-2026-98 yang diperkaya menggeser harapan
keluar tiga teratas). Ditambah pembeda: 40/70, 64/70, 19/20.
Ditambah varian morfologi frasa dan pembeda klausula:
**tepat-1 44/70, tiga teratas 68/70, luar korpus 19/20**,
tanpa regresi per kueri terhadap baseline. Kriteria adopsi
terpenuhi (tiga teratas naik 13, tepat-1 naik 11, luar korpus
tidak turun), jadi varian terakhir diadopsi. Sisa kegagalan
penyesuaian: H06 dan V01, keduanya karena KHI-185-1 belum
termasuk klaster pembeda ahli waris pengganti sehingga
menarik kueri radd dan cucu — dicatat sebagai bahan putaran
6, bukan disetel diam-diam di luar cakupan kriteria putaran
ini — dan X01 v3 yang lolos ambang pada skor 0,420 persis,
sudah ada sejak baseline.

Hasil akhir v5 dengan kode putaran 5: **tepat-1 14/19, tiga
teratas 19/19, penanda luar korpus benar 5/6**, melawan
baseline kode putaran 4 pada v5 yang sama sebesar **tepat-1
10/19, tiga teratas 13/19, luar korpus 5/6**. Perbaikan
menggeneralisasi ke kueri independen: seluruh kueri keuangan
dan ketenagakerjaan v5 masuk tiga teratas (baseline gagal
pada K01, K02, K03, E01, E02, E03), dengan tepat-1 pada
K03, K04, K05, E01, E02, E04, E05, E06. K01 dan K02 belum
tepat-1 (konsep kontak darurat dan UU-27-2022-30 di
peringkat pertama) dan E03 berhenti di tiga teratas di bawah
UUD-1945-28D-2; ketiganya bahan putaran 6.

Pembacaan jujur: penanda luar korpus tetap 5/6 — X04
(pembagian harta pusaka adat matrilineal) lolos ambang pada
skor 0,514 baik pada baseline maupun hasil akhir, ditarik
UU-1-1974-43-2; ambang 0,42 rapuh untuk kueri tetangga
waris dan tidak disetel dari v5. Tepat-1 keseluruhan naik ke
14/19 (74%) pada kueri independen, tetapi pencarian otak
tetap alat bantu deteksi yang wajib diverifikasi manusia
terhadap teks resmi, bukan penetapan otomatis. v5 berstatus
data penyesuaian sesudah putaran ini.

## Putaran 6 (10 Desember 2026) — kriteria dibekukan sebelum pengukuran

Hold-out v6 (`tests/otak/korpus_holdout_kueri_v6.json`, 25 kueri:
19 dalam korpus, 6 luar korpus) dibekukan 10 Desember 2026
sebelum pengukuran apa pun pada putaran ini, SHA-256
`3ee7d7d1abb014a5fe30e5c414f153be3cd3947e6adf9272069df3279e9e43d4`.
Korpus saat pengukuran awal: main 9289c1da (23 peraturan,
89 pasal, 10 putusan/SEMA, 13 konsep). PR #85 sesudah itu
ter-merge (merge commit 5ded62fb) menjadikan korpus
24 peraturan/91 pasal/10 putusan; pengukuran ulang terhadap
korpus pasca-PR #85 dicatat pada subbagian terakhir bagian
ini dan angka pascamerge itulah yang berlaku untuk korpus
24/91/10. Hold-out
v1+v2+v3+v4+v5 berstatus korpus penyesuaian (89 kueri dalam
korpus, 26 luar korpus) untuk penyetelan putaran ini; v6 hanya
diukur, tidak dipakai menyetel apa pun.

Sasaran putaran ini adalah kegagalan penanda luar korpus
putaran 5: X04 v5 (pembagian harta pusaka adat matrilineal)
lolos ambang 0,42 pada skor 0,514 ditarik UU-1-1974-43-2.
Kueri tetangga waris adat memang mirip leksikal dan semantik
dengan dokumen waris KHI/UU Perkawinan, tetapi korpus tidak
memuat norma waris adat; jawaban jujur untuk kueri semacam itu
adalah penanda di luar korpus, bukan pasal KHI yang dipaksakan.
Hold-out v6 memuat empat varian tetangga waris adat (X01
pusaka garis ibu, X02 adat Bali, X03 tanah ulayat, X04
kerapatan adat) dan dua kueri luar korpus jauh (X05, X06).

Perbaikan yang dinilai putaran ini, dipilih hanya dari data
penyesuaian v1–v5 (termasuk kegagalan X04 v5 dan X01 v3 yang
lolos ambang pada 0,420 persis):

1. Pembeda tetangga waris adat: bila kueri memuat penanda adat
   yang kuat (mis. "adat", "pusaka", "ulayat", "matrilineal",
   "kerapatan", "mamak", "nagari", "kaum") dan tidak memuat
   penanda rezim korpus (mis. "KHI", "faraid", "Pengadilan
   Agama", "Islam", "musyawarah" pembagian KHI-183), dokumen
   klaster waris menerima penalti pembeda tambahan sehingga
   skor teratas turun di bawah ambang luar korpus. Besaran
   penalti dan daftar penanda disetel hanya pada korpus
   penyesuaian; kueri dalam korpus yang menyebut adat dalam
   konteks rezim korpus tidak boleh ikut terpenalti.
2. Penyesuaian ambang luar korpus hanya bila bukti penyesuaian
   menunjukkan ambang baru tidak menurunkan penanda benar
   kueri dalam korpus; ambang tidak disetel dari v6.
3. Klaster pembeda ahli waris pengganti diperluas ke
   KHI-185-1 (bahan putaran 6 yang dicatat putaran 5: H06 dan
   V01 gagal karena KHI-185-1 menarik kueri radd dan cucu),
   disetel dan dinilai pada korpus penyesuaian yang sama.

**Kriteria adopsi (dibekukan di muka):** perbaikan diadopsi
bila pada korpus penyesuaian v1+v2+v3+v4+v5 (89 dalam korpus,
26 luar korpus) terpenuhi ketiganya terhadap baseline kode
putaran 5: (a) penanda luar korpus benar naik >= 1 kueri dan
mencapai >= 25/26; (b) tepat-1 tidak turun; (c) tiga teratas
tidak turun. Sasaran keberhasilan pada hold-out v6 beku
(dilaporkan, bukan syarat penyetelan): penanda luar korpus
>= 5/6 dengan >= 3 dari 4 varian waris adat benar, tepat-1
>= baseline v6, dan tiga teratas >= baseline v6. Model
embedding tetap MiniLM; kriteria model tidak dibuka pada
putaran ini. Pencarian tetap alat bantu deteksi yang wajib
diverifikasi manusia terhadap teks resmi, bukan penetapan
otomatis.

### Hasil putaran 6 (10 Desember 2026)

Baseline kode putaran 5 pada korpus penyesuaian v1–v5
terhadap korpus main 9289c1da: **tepat-1 51/89, tiga teratas
80/89, penanda luar korpus benar 24/26**. Angka ini tidak
sama dengan laporan putaran 5 (44/70, 68/70, 19/20 pada
v1–v4) karena penyesuaian kini mencakup v5 dan korpus
bertambah (putusan 5 menjadi 10, pasal 71 menjadi 89);
X04 v5 ter-replikasi persis pada 0,514 ditarik
UU-1-1974-43-2 dan X01 v3 tetap lolos ambang pada 0,420
persis, sama seperti laporan putaran 5.

Varian disetel berurutan hanya pada korpus penyesuaian.
Penalti adat hanya pada dokumen klaster waris (0,08–0,16)
tidak menggerakkan penanda luar korpus (tetap 24/26): X04
v5 turun dari UU-1-1974-43-2 tetapi berhenti di
UUD-1945-28B-2 pada 0,426, tetap di atas ambang — menekan
dokumen waris saja memindahkan penariknya, bukan
menyelesaikan penandanya. Pengurang skor menyeluruh 0,10
untuk kueri berpenanda adat kuat tanpa penanda rezim korpus
(setara menaikkan ambang efektif khusus kueri itu) ditambah
perluasan klaster pembeda pengganti ke KHI-185-1 mencatat
**tepat-1 51/89, tiga teratas 82/89, luar korpus benar
25/26**: X04 v5 kini terflag di luar korpus, W03 v4 kembali
masuk tiga teratas, dan tidak ada regresi tepat-1. Menaikkan
ambang umum ke 0,43 akan membuat luar korpus 26/26 (X01 v3
pada 0,420 ikut terflag), tetapi menambah flag keliru
kueri dalam korpus pada penyesuaian dari 29/89 menjadi
34/89; sesuai butir 2 kriteria yang dibekukan, ambang umum
tetap 0,42 dan X01 v3 dicatat apa adanya sebagai sisa.
Kriteria adopsi terpenuhi (luar korpus naik 1 mencapai
25/26, tepat-1 tidak turun, tiga teratas naik 2), jadi
varian pengurang menyeluruh diadopsi.

Hasil akhir v6 dengan kode putaran 6: **tepat-1 12/19, tiga
teratas 18/19, penanda luar korpus benar 5/6**, melawan
baseline kode putaran 5 pada v6 yang sama sebesar **tepat-1
12/19, tiga teratas 17/19, luar korpus 4/6**. Sasaran v6
yang dibekukan terpenuhi: penanda luar korpus 5/6 dengan 3
dari 4 varian waris adat benar (X01 pusaka garis ibu, X03
ulayat, X04 kerapatan adat terflag; X02 adat Bali tetap
lolos pada 0,474 ditarik UUD-1945-28B-2 dan tidak disetel
dari v6), tepat-1 sama dengan baseline, tiga teratas naik 1
(W01 wasiat separuh harta kembali masuk tiga teratas
sesudah KHI-185-1 masuk klaster pembeda). Sisa kegagalan
tiga teratas v6: W02 perdamaian pembagian waris (KHI-183
belum masuk tiga teratas; UU-1-1974-43-2 teratas) — bahan
putaran 7.

Pembacaan jujur: penanda luar korpus membaik dari 4/6
menjadi 5/6 pada kueri independen dan sasaran waris adat
tercapai 3/4, tetapi satu varian adat Bali masih lolos dan
tepat-1 keseluruhan tetap 12/19 (63%) — pencarian otak
tetap alat bantu deteksi yang wajib diverifikasi manusia
terhadap teks resmi, bukan penetapan otomatis. v6 berstatus
data penyesuaian sesudah putaran ini. Pengukuran awal
terhadap korpus main 9289c1da (23/89/10); pengukuran ulang
pada korpus pasca-PR #85 (24/91/10) menyusul di bawah.

### Pengukuran ulang pasca-PR #85 (korpus 24/91/10)

Sesudah PR #85 ter-merge (merge commit 5ded62fb; korpus
24 peraturan, 91 pasal, 10 putusan/SEMA, 13 konsep; pasal
baru UU-20-2025-361 dan UU-1-2026-LI-182, baris
UU-1-2023-622-1-R diperbarui), pengukuran diulang tanpa
penyetelan apa pun: kode putaran 5 sebagai baseline dan
kode putaran 6 (pengurang menyeluruh 0,10 + klaster
KHI-185-1) diukur pada hold-out v6 beku yang sama
(SHA-256 `3ee7d7d1…` tidak berubah) dan korpus penyesuaian
v1–v5 yang sama. Hasilnya identik dengan pengukuran
pra-#85 pada setiap angka:

- Baseline kode putaran 5: penyesuaian v1–v5 tepat-1
  51/89, tiga teratas 80/89, luar korpus benar 24/26;
  v6 tepat-1 12/19, tiga teratas 17/19, luar korpus 4/6.
- Kode putaran 6: penyesuaian v1–v5 tepat-1 51/89, tiga
  teratas 82/89, luar korpus benar 25/26; v6 tepat-1
  12/19, tiga teratas 18/19, luar korpus 5/6.

Varian waris adat v6 tidak berubah: X01 pusaka garis ibu
terflag (skor teratas 0,338), X03 tanah ulayat terflag
(0,261), X04 kerapatan adat terflag (0,228), dan X02 adat
Bali tetap lolos pada 0,474 ditarik UUD-1945-28B-2 —
3 dari 4 varian benar, sama seperti sebelum #85. Dua
pasal baru #85 tidak masuk tiga teratas kueri mana pun
pada v6 maupun penyesuaian (kueri pencemaran P01–P03 v6
tidak berubah peringkatnya), dan sisa kegagalan tiga
teratas v6 tetap W02 (KHI-183 belum masuk tiga teratas).
Kriteria adopsi yang dibekukan tetap terpenuhi pada
korpus 24/91/10, sehingga angka putaran 6 di atas adalah
angka yang berlaku untuk korpus pascamerge. Pencarian
tetap alat bantu deteksi yang wajib diverifikasi manusia
terhadap teks resmi, bukan penetapan otomatis.

## Putaran 7 (11 Desember 2026) — kriteria dibekukan sebelum pengukuran

Hold-out v7 (`tests/otak/korpus_holdout_kueri_v7.json`, 25 kueri:
19 dalam korpus, 6 luar korpus) dibekukan 11 Desember 2026
sebelum pengukuran apa pun pada putaran ini, SHA-256
`7dd10a60f9ca1f7869e26772057cb8d16ea065435f5d261aec99d65c415977f5`.
Korpus saat pembekuan: main 13b5e60d (25 peraturan, 100 pasal,
10 putusan/SEMA, 13 konsep) ditambah ingest putaran 7 di bawah
(25 peraturan, 102 pasal, 11 putusan/SEMA). Hold-out
v1+v2+v3+v4+v5+v6 berstatus korpus penyesuaian (108 kueri dalam
korpus, 32 luar korpus) untuk penyetelan putaran ini; v7 hanya
diukur, tidak dipakai menyetel apa pun.

Sasaran putaran ini adalah sisa kegagalan putaran 6: varian
waris adat Bali X02 v6 lolos penanda luar korpus pada skor
0,474 ditarik UUD-1945-28B-2 (luar korpus 5/6; varian adat 3/4
benar), dan W02 v6 (perdamaian pembagian waris KHI-183) belum
masuk tiga teratas.

Perkayaan korpus waris adat (dikerjakan sebelum pembekuan v7,
hanya baris terverifikasi kata demi kata dari sumber resmi):

1. `UUD-1945-18B-2` — pengakuan kesatuan masyarakat hukum adat
   beserta hak tradisionalnya; bunyi pasal terverifikasi dari
   naskah UUD 1945 JDIH DPR dan sumber UUD korpus.
2. `UU-3-2006-PENJUMUM` — Penjelasan Umum UU 3/2006 menyatakan
   kalimat pilihan hukum pembagian warisan pada Penjelasan
   Umum UU 7/1989 dinyatakan dihapus; terverifikasi kata demi
   kata dari PDF resmi JDIH DPR UU 3/2006, bersama Penjelasan
   Pasal 49 huruf b tentang pengertian waris.
3. `MA-4766KPDT-1998` — kaidah yurisprudensi waris adat Bali
   (perempuan Bali berhak atas harta peninggalan pewaris
   walaupun sistem pewarisan Bali menganut mayorat laki-laki),
   dibaca dari laman Yurisprudensi Waris Adat Direktori
   Putusan Mahkamah Agung; teks putusan asli belum dibaca utuh
   dan dicatat apa adanya pada baris korpus.

Temuan batas perkayaan: norma substantif pembagian waris adat
(purusa/predana, sentana rajeg, pusaka tinggi, sanksi adat)
tidak terkodifikasi dalam peraturan negara; rujukan yang ada
adalah yurisprudensi MA dan keputusan majelis adat yang bukan
sumber negara resmi yang dapat diverifikasi kata demi kata
dari laman resmi. KUHPerdata Buku II Bab XII tidak diingest
pada putaran ini: keberlakuan waris BW bagi kelompok adat
tidak ditentukan oleh BW sendiri (golongan penduduk dan
penundukan), sehingga mengingest pasal BW tanpa norma
keberlakuannya berisiko menyesatkan; taksonomi WAR-02 sudah
memuat kategorinya untuk ingest kelak yang disertai norma
keberlakuan. UU 1/1974 Pasal 66 tidak diingest karena isinya
pencabutan peraturan perkawinan lama sejauh telah diatur UU
Perkawinan, bukan norma waris adat. Dengan ingest di atas,
korpus kini menjawab pertanyaan jembatan waris adat (forum
dan pilihan hukum, pengakuan masyarakat hukum adat, kaidah
yurisprudensi perempuan Bali), sedangkan mekanika substantif
pembagian adat tetap di luar korpus dan harus tetap terflag
penanda luar korpus.

Perbaikan yang dinilai putaran ini, disetel hanya pada korpus
penyesuaian v1–v6 dan kueri kurasi:

1. Pembeda tetangga waris adat putaran 6 (pengurang menyeluruh
   0,10) ditinjau ulang terhadap korpus yang kini memuat
   dokumen jembatan adat: penalti tidak boleh menekan dokumen
   jembatan yang memang menjawab kueri, dan tidak boleh
   membuka jalan bagi dokumen tetangga non-jembatan
   (UUD-1945-28B-2 dan sejenisnya) pada kueri adat substantif.
   Bentuk dan besaran dipilih dari bukti penyesuaian saja.
2. Pengayaan `frasa_kunci` bahasa warga pada pasal sasaran
   kegagalan penyesuaian (antara lain KHI-183 perdamaian
   pembagian), diturunkan dari substansi norma.
3. Pembeda klaster dokumen penarik berulang pada penyesuaian
   (mis. UU-1-1974-43-2) mengikuti pola pembeda putaran 3/5,
   bila bukti penyesuaian mendukungnya.
4. Ambang umum 0,42 dipertahankan kecuali bukti penyesuaian
   menunjukkan ambang baru tidak menurunkan penanda benar
   kueri dalam korpus; ambang tidak disetel dari v7.

**Kriteria adopsi (dibekukan di muka):** perbaikan diadopsi
bila pada korpus penyesuaian v1+v2+v3+v4+v5+v6 terhadap
baseline kode putaran 6 pada korpus yang sama terpenuhi
ketiganya: (a) tepat-1 tidak turun; (b) tiga teratas tidak
turun; (c) penanda luar korpus benar tidak turun. Perlakuan
X02 v6 dibekukan di muka: sesudah ingest MA-4766KPDT-1998,
kueri Bali v6 itu secara substansi dijawab kaidah
yurisprudensi, sehingga pada pengukuran penyesuaian X02 v6
dikeluarkan dari denominator luar korpus (31 kueri luar) dan
dilaporkan terpisah — keberhasilan untuk X02 v6 adalah
MA-4766KPDT-1998 masuk tiga teratas, bukan terflag. Sasaran
keberhasilan pada hold-out v7 beku (dilaporkan, bukan syarat
penyetelan): penanda luar korpus >= 5/6 dengan >= 3 dari 4
varian waris adat substantif benar, dua kueri jembatan waris
adat (W01, W02) masuk tiga teratas, tepat-1 >= baseline v7,
dan tiga teratas >= baseline v7. Model embedding tetap
MiniLM; kriteria model tidak dibuka pada putaran ini.
Pencarian tetap alat bantu deteksi yang wajib diverifikasi
manusia terhadap teks resmi, bukan penetapan otomatis.

### Hasil putaran 7 (11 Desember 2026)

Baseline kode putaran 6 pada hold-out v7 dengan korpus main
13b5e60d apa adanya: **tepat-1 10/19, tiga teratas 15/19,
penanda luar korpus benar 6/6** (varian adat substantif 4/4
terflag). Baseline yang sama pada korpus penyesuaian v1–v6
terhadap korpus diperkaya putaran 7: tepat-1 64/108, tiga
teratas 100/108, luar korpus benar 30/31 (X02 v6 dikeluarkan
dari denominator sesuai perlakuan yang dibekukan; X01 v3
tetap lolos ambang pada skor 0,420 persis, sama seperti
putaran 5–6).

Varian disetel berurutan hanya pada korpus penyesuaian dan
10 kueri kurasi. Varian pertama (frasa KHI-183/193/185-2,
POJK-22-2023-72-78, UU-3-2006-49; pembeda UU-1-1974-43-2
dan wasiat wajibah beda agama; pengurang adat 0,12 dengan
penanda substantif dan rezim jembatan) mencatat tepat-1
65/108, tiga teratas 102/108, luar korpus 30/31, tetapi
K03 v3/v4 regresi keluar tiga teratas karena frasa
pengaduan belum cocok berurutan. Varian kedua (frasa
pengaduan "tidak ada jawaban" dan sejenisnya, frasa
KHI-183/193 tambahan, KHI-209-2 masuk klaster wasiat
wajibah, pembeda KHI-201/195-2 dan UUD-1945-28B-2)
mencatat **tepat-1 72/108, tiga teratas 107/108, luar
korpus benar 30/31**, dengan X02 v6 teratas
MA-4766KPDT-1998 (skor 0,536) dan flag keliru kueri dalam
korpus 33/108 melawan 34/108 pada baseline. Kriteria
adopsi terpenuhi (tepat-1 naik 8, tiga teratas naik 7, luar
korpus tidak turun), jadi varian kedua diadopsi. Sisa
kegagalan penyesuaian: H03 v1 (KHI-209-2 teratas padahal
harapan beku v1 adalah KHI-209-1; secara substansi
KHI-209-2 adalah ayat yang menjawab anak angkat penerima
wasiat wajibah, jadi kegagalan ini adalah ketidaksesuaian
harapan v1, bukan salah peringkat) dan X01 v3 pada 0,420
persis.

Hasil akhir v7 dengan kode putaran 7: **tepat-1 13/19, tiga
teratas 17/19, penanda luar korpus benar 6/6**, melawan
baseline 10/19, 15/19, 6/6. Sasaran v7 yang dibekukan
terpenuhi seluruhnya: luar korpus 6/6 dengan 4 dari 4
varian waris adat substantif terflag (X01 awig-awig/purusa
0,169; X02 pusaka tinggi Minangkabau 0,251; X03 tanah
marga Batak 0,365; X04 musyawarah tetua adat Dayak 0,411 —
yang terakhir dekat ambang 0,42 dan dicatat apa adanya),
dua kueri jembatan waris adat tepat-1 (W01 pilihan hukum
-> UU-3-2006-49 dengan UU-3-2006-PENJUMUM kedua; W02
perempuan Bali -> MA-4766KPDT-1998), tepat-1 naik 3, dan
tiga teratas naik 2 dari baseline. Nasib varian Bali
putaran 6: X02 v6 yang lolos pada 0,474 kini dijawab
kaidah yurisprudensi MA-4766KPDT-1998 sebagai peringkat
pertama, dan varian Bali substantif v7 (X01 sentana rajeg)
tetap terflag di luar korpus.

Pembacaan jujur: dua kueri dalam korpus v7 belum masuk tiga
teratas — W03 (kesepakatan membagi rata -> KHI-183 ditarik
UU-2-2004-6-7 perjanjian bersama bipartit) dan K01 (SLIK
sesudah lunas ditarik konsep kontak darurat) — keduanya
bahan putaran 8 dan tidak disetel dari v7. Tepat-1
keseluruhan 13/19 (68%) pada kueri independen menegaskan
pencarian otak tetap alat bantu deteksi yang wajib
diverifikasi manusia terhadap teks resmi, bukan penetapan
otomatis. v7 berstatus data penyesuaian sesudah putaran
ini.
