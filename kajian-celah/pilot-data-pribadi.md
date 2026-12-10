# Pilot Kajian Celah — Data Pribadi

Status: kajian meja, bukan nasihat hukum. Disusun 6 Desember
2026 sebagai Pilot 4 program kajian celah (keputusan pengguna:
"kerjakan semua secara berurutan"), sesudah tiga pilot pertama
(waris/KHI, keuangan/pinjol, ketenagakerjaan). Register:
DIG-CELAH-01 sampai DIG-CELAH-07 dalam
`kajian-celah/temuan-celah.csv`. Dossier temuan terkuat:
`dossier-data-lembaga-pdp.md`. Pilot ini menaut temuan pinjol
KEU-CELAH-02 (kontak darurat) dan sub-isu taksonomi DIG-01-01
(kebocoran data pribadi; forum pengawasan transisi Komdigi).

## 1. Peta korpus dan hierarki

Korpus dibaca dari teks resmi dan analisis atas salinan resmi;
status tiap instrumen per 6 Desember 2026:

| Instrumen | Kedudukan dan status | Pasal kunci untuk pilot ini |
|---|---|---|
| UUD 1945 | Batu uji MK | Pasal 28D ayat (1) (kepastian hukum), Pasal 28F, Pasal 28G ayat (1) (perlindungan diri pribadi), Pasal 28J ayat (2) |
| UU 27/2022 tentang Pelindungan Data Pribadi (LN 2022 No. 196) | Berlaku sejak diundangkan 17 Oktober 2022 (Pasal 76); masa penyesuaian Pasal 74 berakhir 17 Oktober 2024 | Pasal 4, 5–15 (hak subjek), 16 (prinsip; pemerolehan = pemrosesan), 20–24 (dasar pemrosesan & persetujuan), 34 (penilaian dampak), 40–46 (penghentian, penghapusan, notifikasi 3×24 jam), 49–50, 53–54 (PPDP), 56 (transfer), 57 (sanksi administratif), 58–61 (kelembagaan), 64 (sengketa), 65–73 (larangan & pidana), 74–76 |
| PP 33/2026 tentang Peraturan Pelaksanaan UU PDP (LN 2026 No. 88) | Ditetapkan/diundangkan 16 Juli 2026, 12 bab 225 pasal; **mulai berlaku 16 Januari 2027** (Pasal 225) | Pasal 30 (dasar pemrosesan wajib sebelum pemrosesan), Pasal 53–54 (analisis kepentingan sah), Pasal 62–65 (pemberitahuan privasi incl. pengumpulan tidak langsung 30 hari kerja), Pasal 74 (ROPA), Pasal 114–119 (notifikasi kegagalan), Pasal 120–122 (DPIA), Pasal 142–146 (PPDP), Pasal 162–167 (transfer), Pasal 184–195 (sanksi), Pasal 223–225 (peralihan & berlaku) |
| PP 71/2019 tentang Penyelenggaraan Sistem dan Transaksi Elektronik (LN 2019 No. 185) | Berlaku; dasar pengawasan transisi Komdigi atas PSE | Pasal 14 (prinsip pelindungan data pribadi PSE; ayat (5) pemberitahuan kegagalan), Pasal 15–18 (penghapusan & delisting), Pasal 24 ayat (3) (lapor kegagalan sistem berdampak serius) |
| Permenkominfo 20/2016 tentang Perlindungan Data Pribadi dalam Sistem Elektronik | Belum dicabut tegas; dipertahankan klausul "sepanjang tidak bertentangan" (UU PDP Pasal 75; PP 33/2026 Pasal 224) | Pasal 28 huruf c (pemberitahuan tertulis kegagalan paling lambat 14 hari) |
| UU 1/2024 (perubahan kedua UU ITE) | Berlaku; Pasal 26 dipertahankan | Pasal 26 ayat (1)–(4) (persetujuan penggunaan data pribadi, gugatan, penghapusan informasi tidak relevan via penetapan pengadilan) |
| Putusan MK 5/PUU-VIII/2010 | Negara wajib menjamin perlindungan efektif data pribadi | Pertimbangan Pasal 28G ayat (1) |
| Putusan MK 151/PUU-XXII/2024 (30 Juli 2025) | Pasal 53 ayat (1) UU PDP inkonstitusional bersyarat kecuali "dan" dimaknai "dan/atau" | Pertimbangan: data pribadi wajib dilindungi maksimal (Pasal 28G ayat (1)) |
| Perpres Lembaga PDP | **Belum ditetapkan.** Rancangan final diajukan ke Presiden melalui Kemensetneg 4 November 2026 (pernyataan Komdigi); harmonisasi selesai, paraf antarkementerian berjalan | Amanat UU PDP Pasal 58 ayat (3)–(5) |
| SEOJK 19/SEOJK.06/2025 & POJK 22/2023 | Berlaku; korpus pinjol Pilot 2 | SEOJK Bagian VIII & XI (kontak darurat); POJK 22/2023 Pasal 62 ayat (2) huruf c, Pasal 72–78 (pengaduan) |

Daftar eksplisit untuk indeks korpus `otak/`: UU 27/2022
Pasal 4, 5, 8, 12, 15, 16, 20, 21, 22, 23, 24, 34, 40, 43,
44, 46, 49, 50, 53, 54, 56, 57, 58, 59, 60, 61, 64, 65, 67,
74, 75, 76; PP 33/2026 Pasal 30, 53, 54, 62–65, 74, 114,
115, 119, 120–122, 142, 165, 167, 184, 185, 195, 223, 224,
225; PP 71/2019 Pasal 14, 15, 16, 17, 18, 24; Permenkominfo
20/2016 Pasal 28; UU 1/2024 Pasal 26; Putusan MK
5/PUU-VIII/2010 dan 151/PUU-XXII/2024.

Linimasa yang menentukan penilaian pilot ini: UU PDP berlaku
17 Oktober 2022 → masa penyesuaian berakhir 17 Oktober 2024 →
PP 33/2026 terbit 16 Juli 2026 → RPerpres Lembaga PDP final
4 November 2026 → PP berlaku 16 Januari 2027. Pada tanggal
pilot ini disusun, kewajiban UU sudah mengikat penuh lebih
dari dua tahun, PP pelaksana sudah ada tetapi belum berlaku,
dan lembaga penegaknya belum terbentuk.

## 2. Metode deteksi pada pilot ini

Kandidat dihasilkan dari empat arah: (a) kewajiban UU yang
alamat kelembagaannya belum ada (Pasal 46 ayat (1) huruf b,
Pasal 49, Pasal 57 ayat (4), Pasal 60); (b) delegasi UU/PP
yang lapis berikutnya belum terbit (Perpres Pasal 58 ayat
(5); Peraturan Lembaga dalam PP 33/2026); (c) perbandingan
antarrezim yang mengatur hal sama (notifikasi kegagalan:
Permenkominfo 20/2016, PP 71/2019, UU PDP, PP 33/2026;
pengaduan: POJK 22/2023 vs UU PDP Pasal 60); (d) penautan
temuan pilot sebelumnya (KEU-CELAH-02) dengan norma PDP
terbaru (PP 33/2026 Pasal 30 ayat (2), Pasal 53–54,
pemberitahuan pengumpulan tidak langsung). Setiap kandidat
diuji adversarial: apakah celah masih ada sesudah PP 33/2026,
apakah jalur pengujian benar-benar tersedia, dan apakah
pertentangan hanya soal penerapan.

## 3. Temuan terverifikasi

### DIG-CELAH-01 — Lembaga PDP belum terbentuk; sanksi administratif dan pengaduan tanpa penegak (C4, jalur harmonisasi; MK cadangan lemah)

UU PDP merancang penegakan administratif yang seluruhnya
bertumpu pada satu lembaga: sanksi administratif "diberikan
oleh lembaga" (Pasal 57 ayat (4)); pengendali/prosesor wajib
melaksanakan perintah lembaga (Pasal 49); lembaga berwenang
menerima aduan, memeriksa, memanggil, meminta dokumen,
menilai transfer, dan menjatuhkan sanksi (Pasal 60);
pemberitahuan kegagalan pelindungan data wajib disampaikan
kepada subjek data **dan lembaga** paling lambat 3×24 jam
(Pasal 46 ayat (1)). Lembaga itu "ditetapkan oleh Presiden"
dan rincian kelembagaannya diatur Peraturan Presiden (Pasal
58 ayat (3)–(5)). Sampai 6 Desember 2026 Perpres itu belum
ditetapkan: Komdigi menyatakan rancangannya final dan
diajukan kepada Presiden melalui Kemensetneg pada
4 November 2026, dengan satuan tugas transisi menjalankan
fungsi PDP sementara.

Akibatnya terukur. Komdigi mencatat 294 laporan pelanggaran
atau kegagalan pelindungan data pribadi sejak 2019, tetapi
perannya terbatas pada pemantauan PSE berdasarkan PP
71/2019, dengan tindak lanjut berupa peringatan tertulis dan
rekomendasi — bukan denda administratif sampai 2% pendapatan
tahunan Pasal 57 ayat (3), bukan penghentian pemrosesan,
bukan perintah Pasal 49. PP 33/2026 memperdalam sekaligus
memperjelas kekosongan ini: tata cara pengaduan, pemeriksaan
(3 hari pemeriksaan dokumen; 14+60 hari pemeriksaan dan
penelusuran), keputusan sanksi 30 hari yang diumumkan, dan
keberatan 14 hari kini rinci (Pasal 184–195), tetapi seluruh
alur itu dimulai dan diputus oleh Lembaga yang belum ada.
Pasal 223 PP hanya menegaskan pemrosesan tetap tunduk pada
PP sebelum Peraturan Lembaga terbit; pasal itu tidak mengisi
penegakan.

Verifikasi adversarial — tiga dalih lawan dan jawabannya:

1. *"UU tidak menetapkan tenggat pembentukan lembaga."*
   Benar, dan pilot ini tidak mengklaim tenggat yang
   dilanggar Presiden. Pasal 74 hanya mewajibkan pengendali,
   prosesor, dan pihak terkait menyesuaikan diri paling lama
   2 tahun sejak diundangkan (berakhir 17 Oktober 2024).
   Temuannya adalah **asimetri**: pihak yang diatur sudah
   wajib patuh penuh sejak 17 Oktober 2024, sedangkan negara
   belum menyediakan penegak yang oleh UU sendiri dijadikan
   satu-satunya penjatuh sanksi administratif. Asimetri itu
   melemahkan kepastian hukum (Pasal 3 UU PDP; Pasal 28D
   ayat (1) UUD 1945) dan kewajiban perlindungan efektif
   (Putusan MK 5/PUU-VIII/2010; Putusan MK 151/PUU-XXII/2024:
   data pribadi "wajib dilindungi secara maksimal").
2. *"Ketiadaan lembaga tidak dapat diuji; MK menguji norma,
   bukan kelalaian eksekutif."* Sebagian benar dan menjadi
   alasan jalur utama temuan ini harmonisasi, bukan MK.
   Objek yang dapat diuji di MK hanyalah norma delegasi
   Pasal 58 ayat (3)–(5) yang menyerahkan pembentukan
   lembaga ke Peraturan Presiden tanpa tenggat dan tanpa
   jaminan independensi, dengan petitum konstitusional
   bersyarat (norma dinyatakan bertentangan dengan Pasal
   28G ayat (1) dan Pasal 28D ayat (1) UUD 1945 sepanjang
   tidak dimaknai mewajibkan pembentukan dalam tenggat
   tertentu). Preseden bentuk putusan bersyarat bertenggat
   ada (Putusan MK 91/PUU-XVIII/2020) dan MK sudah pernah
   mengabulkan pengujian norma UU PDP secara bersyarat
   (151/PUU-XXII/2024). Tetapi majelis dapat menilai
   persoalannya adalah pelaksanaan, bukan norma — sehingga
   kekuatan jalur MK dinilai 2–3 dari 5 dan ditempatkan
   sebagai cadangan. Gugatan PTUN atas "tidak bertindak"
   juga lemah: penetapan Perpres adalah pembentukan
   peraturan yang diskresioner, bukan keputusan tata usaha
   negara individual, dan mekanisme fiktif positif UU
   30/2014 tidak dirancang untuk memaksa penerbitan
   peraturan.
3. *"PP 33/2026 sudah mengisi kekosongan."* PP mengisi tata
   cara, bukan penegak. Denda Pasal 185, pengumuman sanksi
   Pasal 195, daftar negara adequacy dan SCC Pasal 165–167,
   persetujuan BCR, dan metodologi DPIA semuanya menunjuk
   Lembaga. PP yang berlaku 16 Januari 2027 tanpa Lembaga
   membuat kewajiban teknis dapat dituntut dari pengendali
   (termasuk lewat gugatan perdata Pasal 12 UU PDP jo.
   Pasal 105–110 PP), tetapi penegakan administratifnya
   tetap kosong.

Penilaian: C4 (kekosongan kelembagaan), kekuatan bukti 4,
jalur harmonisasi (penetapan Perpres dengan tenggat
operasional dan jaminan independensi; penguatan fungsi
transisi Komdigi secara tertulis sampai Lembaga beroperasi)
dengan MK sebagai cadangan berkekuatan lemah. Dossier:
`dossier-data-lembaga-pdp.md`.

### DIG-CELAH-02 — Pemerolehan data kontak darurat mendahului dasar pemrosesan terhadap pemiliknya (C1, jalur MA)

Temuan ini adalah sisi PDP dari KEU-CELAH-02 (Pilot 2) dan
menguat sesudah PP 33/2026. Rangkaian normanya: pemerolehan
dan pengumpulan adalah pemrosesan (UU PDP Pasal 16 ayat (1)
huruf a); pengendali wajib memiliki dasar pemrosesan (Pasal
20 ayat (1)); persetujuan harus sah secara eksplisit dan
didahului informasi Pasal 21, dinyatakan batal demi hukum
bila tidak memenuhi Pasal 22 ayat (1) dan (4) (Pasal 22 ayat
(5)); klausul perjanjian yang memuat permintaan pemrosesan
data pribadi tanpa persetujuan eksplisit subjek data
dinyatakan batal demi hukum (Pasal 23); data yang diperoleh
dengan cara melawan hukum wajib dihapus/dimusnahkan (Pasal
43 ayat (1) huruf d, Pasal 44 ayat (1) huruf d). PP 33/2026
menegaskan urutannya: kewajiban memiliki dasar pemrosesan
dilaksanakan **sebelum** pengendali melakukan pemrosesan
(Pasal 30 ayat (2)).

SEOJK 19/2025 mengatur urutan yang berlawanan untuk kontak
darurat: data kontak darurat diperoleh penyelenggara dari
penerima dana pada tahap pendaftaran/analisis identitas
(Bagian XI memuat "kontak darurat, jika ada"), sedangkan
konfirmasi dan persetujuan pemilik kontak diminta sesudahnya
(Bagian VIII). Pada saat pemerolehan, tidak ada dasar Pasal
20 ayat (2) terhadap pemilik kontak: ia bukan pihak dalam
perjanjian pinjol (huruf b gugur), tidak ada kewajiban hukum
yang memerintahkan pemerolehan data pihak ketiga itu (huruf
c), bukan kepentingan vital pemilik kontak (huruf d), dan
bukan tugas kepentingan umum penyelenggara swasta (huruf e).
Tersisa huruf f (kepentingan yang sah), yang sejak PP
33/2026 Pasal 53–54 wajib dibuktikan dengan analisis
keseimbangan terdokumentasi (kebutuhan, tujuan, keseimbangan
dengan hak subjek, mitigasi) — analisis yang untuk data
pihak ketiga yang diperoleh sebelum hubungan apa pun dengan
pemiliknya sulit memenuhi uji kebutuhan, karena tujuan
"konfirmasi keberadaan" baru relevan bila penerima dana
gagal bayar, sedangkan data sudah dikumpulkan dari semua
pendaftar sejak awal.

Verifikasi adversarial: PP 33/2026 menyempitkan celah ini
dalam dua hal. Pertama, kepentingan yang sah kini mempunyai
kriteria dan kewajiban dokumentasi (Pasal 53–54), sehingga
dugaan "dasar kepentingan sah tanpa kriteria" gugur (lihat
DIG-CELAH-05). Kedua, PP mewajibkan pemberitahuan kepada
subjek data yang datanya dikumpulkan secara tidak langsung
paling lambat 30 hari kerja sejak pengumpulan (Pasal 62–65),
sehingga pengumpulan tidak langsung diakui sebagai pola yang
diatur. Yang tersisa sesudah penyempitan itu tetap nyata:
(a) pemberitahuan 30 hari kerja adalah kewajiban sesudah
pengumpulan, bukan dasar pemrosesan sebelum pengumpulan
sebagaimana Pasal 30 ayat (2); (b) penggunaan "konfirmasi
keberadaan" Bagian VIII dapat terjadi sebelum pemilik kontak
mengetahui datanya dipegang, dan frekuensi/durasinya tidak
dibatasi; (c) Pasal 23 UU PDP membatalkan klausul perjanjian
pinjol yang meminta data pihak ketiga tanpa persetujuan
eksplisit pemiliknya, sedangkan SEOJK tetap menempatkan
kontak darurat dalam analisis pendaftaran. Karena itu
pertentangannya berpindah dari "ketiadaan aturan" menjadi
"urutan dan dasar": SEOJK membolehkan pemerolehan mendahului
dasar, UU+PP mensyaratkan dasar mendahului pemerolehan.

Penilaian: C1, kekuatan bukti 3 (turun dari penilaian awal
Pilot 2 karena PP 33/2026 menyediakan jalur kepatuhan LIA +
pemberitahuan tidak langsung), jalur MA dengan objek SEOJK
19/2025 Bagian VIII jo. Bagian XI dan batu uji UU PDP Pasal
16, 20, 22, 23 jo. PP 33/2026 Pasal 30 ayat (2) dan Pasal
53–54; alternatif harmonisasi: OJK mengubah urutan menjadi
konfirmasi-persetujuan sebelum pemerolehan atau membatasi
pemerolehan pada data yang pemiliknya telah menyetujui
melalui kanal penyelenggara. Temuan ini layak menjadi
dossier gabungan dengan KEU-CELAH-02; sitasi register
KEU-CELAH-02 yang menyebut "Pasal 26" dikoreksi menjadi
Pasal 21–24 (Pasal 26 UU PDP mengatur penyandang
disabilitas).

### DIG-CELAH-03 — Delegasi berlapis PP 33/2026 ke Peraturan Lembaga yang belum dapat terbit (C4, jalur harmonisasi)

PP 33/2026 melaksanakan sepuluh delegasi UU PDP (antara lain
Pasal 10 ayat (2), 12 ayat (2), 13 ayat (3), 16 ayat (3), 34
ayat (3), 48 ayat (5), 54 ayat (3), 56 ayat (5), 57 ayat
(5), 61), tetapi meneruskan sekitar 20–30 ketentuan teknis
ke Peraturan Lembaga: rincian notifikasi insiden (Pasal
119), pemrosesan otomatis (Pasal 96), kompetensi PPDP (Pasal
143 ayat (2)), penilaian kesetaraan negara tujuan transfer
(Pasal 167) beserta daftar adequacy dan SCC (Pasal 165),
pedoman DPIA, serta tata cara sanksi dan mediasi. Peraturan
Lembaga tidak dapat terbit sebelum Lembaga terbentuk,
sedangkan PP berlaku 16 Januari 2027.

Dampaknya paling tajam pada transfer data ke luar negeri:
tanpa daftar adequacy dan SCC Lembaga, pengendali hanya
menyisakan jalur persetujuan subjek data dengan syarat ketat
(transfer tidak berulang, subjek terbatas, penilaian risiko,
pemberitahuan ke Lembaga — yang juga belum ada). Pasal 223
PP menyatakan pemrosesan sebelum Peraturan Lembaga terbit
tetap tunduk pada PP, tetapi pasal peralihan itu tidak
mengisi rincian yang didelegasikan.

Verifikasi adversarial: delegasi berlapis adalah teknik
perundang-undangan yang lazim dan Pasal 223 menjaga
keberlakuan kewajiban inti, sehingga temuan ini bukan
pertentangan norma (bukan C1) melainkan kekosongan lapis
ketiga yang waktunya bergantung penuh pada DIG-CELAH-01.
Penilaian: C4, kekuatan bukti 3, jalur harmonisasi
(prioritas Peraturan Lembaga pertama: notifikasi, DPIA,
adequacy/SCC, kompetensi PPDP; tenggat penerbitan dalam
Perpres pembentukan Lembaga).

### DIG-CELAH-04 — Rezim notifikasi kegagalan dan pengaduan berjalan ganda tanpa koordinasi operasional (C2, jalur harmonisasi)

Dua rezim notifikasi kegagalan pelindungan data berlaku
bersamaan. Rezim lama: PSE wajib memberitahukan kegagalan
secara tertulis kepada pemilik data (PP 71/2019 Pasal 14
ayat (5)) dengan tenggat paling lambat 14 hari sejak
diketahui (Permenkominfo 20/2016 Pasal 28 huruf c), dan
wajib segera melaporkan kegagalan/gangguan sistem berdampak
serius akibat perbuatan pihak lain kepada aparat penegak
hukum dan kementerian/lembaga terkait "dalam kesempatan
pertama" (PP 71/2019 Pasal 24 ayat (3)). Rezim PDP:
pemberitahuan tertulis paling lambat 3×24 jam kepada subjek
data dan Lembaga (UU PDP Pasal 46 ayat (1); PP 33/2026 Pasal
114–115), dengan jam mulai berjalan sesudah kegagalan
dinyatakan pasti, patut, dan wajar berdasarkan dokumentasi.
Permenkominfo 20/2016 belum dicabut tegas; UU PDP Pasal 75
dan PP 33/2026 Pasal 224 hanya menyatakan peraturan lama
tetap berlaku sepanjang tidak bertentangan, sehingga PSE
menghadapi dua tenggat (14 hari vs 3×24 jam), dua alamat
(pemilik data + kementerian vs subjek data + Lembaga yang
belum ada), dan ketidakpastian jam mulai.

Pada sisi pengaduan, konsumen jasa keuangan mengadu melalui
kanal OJK (POJK 22/2023, termasuk tenggat penanganan Pasal
72–78), sedangkan aduan pelanggaran PDP ditujukan ke Lembaga
(UU PDP Pasal 60). Pengaduan kontak darurat pinjol adalah
contoh irisan: substansinya pelanggaran PDP, kanalnya
pengaduan konsumen OJK, dan tidak ada aturan rujukan
operasional di antara keduanya.

Verifikasi adversarial: tumpang tindih kewenangan pengawasan
sebenarnya diakui dan dibatasi UU PDP sendiri — Pasal 15
ayat (1) huruf d dan Pasal 50 huruf d mengecualikan hak
subjek dan kewajiban pengendali tertentu untuk kepentingan
pengawasan sektor jasa keuangan, dan Pasal 61 menyerahkan
tata cara wewenang Lembaga ke PP. Jadi temuan ini bukan
"dua otoritas berebut kewenangan" secara umum, melainkan
ketiadaan koordinasi operasional pada dua titik konkret:
alamat dan jam notifikasi insiden, dan rujukan pengaduan
irisan OJK–PDP. Penilaian: C2, kekuatan bukti 3, jalur
harmonisasi (pencabutan/penyelarasan Permenkominfo 20/2016
Pasal 28, penetapan Komdigi sebagai alamat notifikasi
transisi secara tertulis, dan protokol rujukan pengaduan
OJK–Lembaga PDP); MA terhadap Permenkominfo 20/2016 Pasal 28
huruf c tersedia sebagai cadangan karena peraturan menteri
berada di bawah UU.

## 4. Kandidat yang gugur pada verifikasi adversarial

- **DIG-CELAH-05 — "Kepentingan yang sah" tanpa kriteria
  (dugaan C3): gugur.** UU PDP Pasal 20 ayat (2) huruf f
  memang hanya menyebut tujuan, kebutuhan, dan keseimbangan,
  tetapi PP 33/2026 Pasal 53–54 kini mewajibkan analisis
  keseimbangan terdokumentasi (kebutuhan, tujuan,
  keseimbangan dengan hak subjek, langkah penanggulangan,
  pembaruan saat metode berubah). Persoalan yang tersisa
  adalah penerapan analisis itu pada kontak darurat, yang
  masuk DIG-CELAH-02, bukan kekaburan norma.
- **DIG-CELAH-06 — Pertentangan UU ITE Pasal 26 dengan UU
  PDP (dugaan C2): gugur.** Pasal 26 UU ITE sebagaimana
  dipertahankan UU 1/2024 mengatur persetujuan penggunaan
  data pribadi (ayat (1)), gugatan (ayat (2)), dan
  penghapusan informasi elektronik tidak relevan berdasarkan
  penetapan pengadilan (ayat (3)–(4)). UU PDP Pasal 8 dan
  Pasal 43 memberi hak penghapusan data pribadi langsung
  kepada pengendali tanpa penetapan pengadilan, sedangkan
  PP 71/2019 Pasal 15–18 menjembatani penghapusan dan
  pengeluaran dari daftar mesin pencari. Objeknya berbeda
  (data pribadi vs informasi tidak relevan/delisting) dan
  jalurnya saling melengkapi, bukan bertentangan.
- **DIG-CELAH-07 — UU PDP belum berlaku efektif karena PP
  baru terbit 2026 (dugaan C4): gugur.** UU PDP berlaku
  sejak diundangkan (Pasal 76) dan masa penyesuaian Pasal 74
  berakhir 17 Oktober 2024; PP 33/2026 merinci pelaksanaan,
  bukan memulai keberlakuan. Yang kosong adalah penegakan
  administratifnya (DIG-CELAH-01), bukan keberlakuan
  kewajibannya.

## 5. Penilaian jalur dan rekomendasi

| Temuan | Jenis | Jalur | Kekuatan | Langkah berikut |
|---|---|---|---|---|
| DIG-CELAH-01 | C4 | harmonisasi (MK cadangan) | 4 | Dossier selesai (`dossier-data-lembaga-pdp.md`); pantau penetapan Perpres; siapkan draf permohonan MK cadangan hanya bila pemohon ber-standing muncul |
| DIG-CELAH-02 | C1 | MA | 3 | Dossier gabungan dengan KEU-CELAH-02; objek SEOJK 19/2025 Bagian VIII jo. XI; nilai ulang sesudah PP berlaku 16 Januari 2027 |
| DIG-CELAH-03 | C4 | harmonisasi | 3 | Pantau Peraturan Lembaga pertama; masukkan ke pemantauan Fase 4 |
| DIG-CELAH-04 | C2 | harmonisasi (MA cadangan) | 3 | Usulan pencabutan/penyelarasan Permenkominfo 20/2016 Pasal 28; protokol rujukan OJK–PDP |

Kesimpulan pilot: bidang data pribadi berbeda dari tiga
pilot sebelumnya. Norma UU-nya relatif lengkap dan PP
pelaksananya sudah terbit, sehingga celah dominannya bukan
pertentangan teks (C1 hanya satu, dan menyempit), melainkan
kekosongan kelembagaan dan lapis pelaksana (C4) serta
koordinasi antarrezim (C2). Konsekuensinya, jalur pengujian
hanya kuat pada DIG-CELAH-02; temuan terkuat secara faktual
(DIG-CELAH-01) justru paling lemah jalur pengujiannya dan
paling tepat didorong sebagai harmonisasi. Pemantauan Fase 4
untuk bidang ini bertumpu pada tiga titik: penetapan Perpres
Lembaga PDP, keberlakuan PP 33/2026 pada 16 Januari 2027, dan
Peraturan Lembaga pertama.

## 6. Batas verifikasi pilot ini

- Teks UU 27/2022 dibaca dari salinan resmi (LN 2022
  No. 196, JDIH BPK peraturan.bpk.go.id/Details/229798).
- PP 33/2026: keberadaan, nomor LN 2026 No. 88, TLN 7190,
  dan tanggal berlaku terkonfirmasi beberapa sumber
  independen; bunyi pasal dibaca dari analisis atas salinan
  resmi (KRES.ID, SIP Law Firm, Frans Training, Mekari, EY
  Tax Alert September 2026) karena salinan resmi dari JDIH
  Komdigi/peraturan.go.id belum berhasil ditarik pada
  penelusuran ini. Nomor pasal PP yang dikutip (30, 53–54,
  62–65, 74, 114–119, 142, 165, 167, 184–195, 223–225)
  konsisten antar-sumber, tetapi **salinan resmi PP wajib
  ditarik dan dicocokkan sebelum dossier DIG-CELAH-02
  diajukan**.
- Status Perpres Lembaga PDP berdasarkan pernyataan Komdigi
  4 November 2026 (Katadata/ANTARA) dan diskusi ELSAM
  13 Oktober 2026; tidak ditemukan pengumuman penetapan
  sampai 6 Desember 2026. Angka 294 laporan berasal dari
  pernyataan Komdigi pada diskusi tersebut.
- Teks SEOJK 19/2025 Bagian VIII dan XI mengikuti verifikasi
  Pilot 2 (teks resmi OJK).
- Pilot ini tidak menilai RPerpres yang belum terbit
  isinya; jaminan independensi lembaga dinilai dari desain
  UU (bertanggung jawab kepada Presiden, Pasal 58 ayat (4))
  dan perbedaan keterangan pejabat soal jalur pelaporan,
  bukan dari naskah rancangan.

## Rujukan utama

- UU 27/2022 (LN 2022 No. 196): https://peraturan.bpk.go.id/Details/229798
- PP 71/2019 (JDIH Komdigi): https://jdih.komdigi.go.id/produk_hukum/view/id/695/t/peraturan+pemerintah+nomor+71+tahun+2019
- Putusan MK 151/PUU-XXII/2024 (Humas MK): https://www.mkri.id/berita/mk:-data-pribadi-warga-wajib-dilindungi-negara-secara-maksimal-23553
- PP 33/2026, analisis salinan resmi: https://www.kres.id/pp-33-2026-aturan-pelaksana-uu-pdp ; https://siplawfirm.id/resources/pp-33-2026-pelindungan-data-pribadi ; EY Tax Alert September 2026: https://www.ey.com/content/dam/ey-unified-site/ey-com/en-id/technical/tax/documents/2026/eyid-tax-alert-indonesia-issues-implementing-regulation-for-the-personal-data-protection-law.pdf
- Status Lembaga PDP: https://elsam.or.id/kebebasan-dasar/otoritas-pdp-belum-terbentuk--siapa-awasi-kebocoran-data-pribadi- ; Komdigi via Katadata 5 November 2026 (diringkas https://www.b2btechasia.com/review/perpres-lembaga-pdp-menunggu-keputusan-presiden-kesiapan-perusahaan)
- Pilot 2 pinjol: `kajian-celah/pilot-keuangan-pinjol.md` (KEU-CELAH-02); program: `riset/program-kajian-celah-uji-materiil.md`.

## Catatan perkembangan 10 Desember 2026 — DIG-CELAH-08

Kandidat DIG-CELAH-08 (transisi pencemaran nama baik UU
ITE ke KUHP) yang lahir dari korpus second brain sesudah
pilot ini dinilai menjadi dossier selesai dalam rumusan
yang dipersempit: suksesi norma terjawab Pasal II UU
1/2024 jo. Pasal 3 dan 618 KUHP serta SEMA 1/2026, dan
celah yang tersisa adalah ketidakselarasan daftar
Pasal 622 KUHP (C2;C3, kekuatan 3, harmonisasi). Lihat
`dossier-dig-transisi-pencemaran.md`.
