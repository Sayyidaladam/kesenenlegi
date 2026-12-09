# Dossier Kajian Celah — Batas Bagian Ahli Waris Pengganti Pasal 185 ayat (2) KHI

Kode temuan: WAR-CELAH-03 (register `temuan-celah.csv`).
Jenis celah: C3 (norma multitafsir). Jalur: harmonisasi.
Kekuatan bukti: 5 — satu-satunya temuan berkekuatan 5 dalam
register 27 temuan. Status: dossier masuk repo 10 Desember
2026; status register WAR-CELAH-03 tetap "temuan
terverifikasi" dan belum dinaikkan menjadi "dossier
selesai" — kenaikan menunggu pembacaan teks primer putusan
PA Banyuwangi 2659/Pdt.G/2016/PA.Bwi (lihat bagian 8).
Disusun 9 Desember 2026. Dossier ini adalah kajian meja,
bukan nasihat hukum dan bukan permohonan yang sudah
diajukan; tidak ada kontak eksternal dalam penyusunannya.
Dossier ini tidak memilih mekanika batas final: ketiga
mekanika tetap berlabel keputusan desain menunggu validasi
praktisi (titik keputusan KHI-1).

## 1. Identitas peraturan objek

- **Kompilasi Hukum Islam (KHI)**, disebarluaskan dengan
  Instruksi Presiden Nomor 1 Tahun 1991. Status formal KHI
  sebagai Inpres adalah objek WAR-CELAH-01 (kekuatan 4,
  jalur harmonisasi); dossier ini memusatkan diri pada
  frasa batasnya, bukan status formalnya.
- Pasal yang dipersoalkan, Pasal 185 KHI:

  > (1) Ahli waris yang meninggal lebih dahulu daripada si
  > pewaris maka kedudukannya dapat digantikan oleh
  > anaknya, kecuali mereka yang tersebut dalam Pasal 173.
  >
  > (2) Bagian ahli waris pengganti tidak boleh melebihi
  > bagian ahli waris yang sederajat dengan yang diganti.

  Bunyi ayat (2) terkonfirmasi kata demi kata pada baris
  korpus `KHI-185-2` (`pasal.csv`); bunyi ayat (1)
  terkonfirmasi dari kutipan teks Pasal 185 dalam artikel
  hakim PA Kudus (Nurman Syarif, "Interpretasi Kedudukan
  dan Bagian Ahli Waris Pengganti", pa-kudus.go.id) dan
  konsisten dengan kajian-kajian lain yang dikutip di
  bawah. Verifikasi ulang terhadap teks resmi Inpres
  1/1991 tetap dilakukan pada tahap ingest repo.
- Konteks: Pasal 174 (golongan ahli waris), Pasal 176
  (bagian anak, perbandingan 2:1), Pasal 173 (penghalang
  kewarisan yang dikecualikan ayat (1)), Pasal 171 huruf c
  (pengertian ahli waris). Subjek ahli waris pengganti
  diperjelas SEMA 3 Tahun 2015 (hasil Rekernas 2010
  Balikpapan), tetapi SEMA itu tidak mengatur mekanika
  hitung batas ayat (2).

## 2. Batu uji

- Jalur: harmonisasi. Objeknya frasa dalam KHI yang
  berstatus Inpres, sehingga pengujian MK/MA bukan jalur
  utama; celahnya adalah kekaburan norma yang dapat
  diselesaikan penjelas otoritatif (SEMA/pedoman teknis
  MA atau revisi KHI dalam RUU Hukum Materiil Peradilan
  Agama).
- Asas pembanding: kepastian hukum Pasal 28D ayat (1)
  UUD 1945 (sebagai asas, sesuai register).
- Pembanding internal: frasa "yang sederajat dengan yang
  diganti" pada ayat yang sama — seluruh persoalan
  terletak pada siapa pembanding "sederajat" itu dan
  bagaimana batasnya dihitung.

## 3. Jenis celah dan uraian pertentangan

Jenis celah C3: satu frasa norma menghasilkan lebih dari
satu pembagian yang sah menurut bacaan yang sama-sama
dapat dipertahankan, tanpa penafsir otoritatif tunggal
yang menetapkan mekanikanya.

Kata "sederajat" adalah salah satu dari tiga kata Pasal
185 yang diperselisihkan maknanya dalam literatur hakim
sendiri (Nurman Syarif, PA Kudus). Tiga bacaan yang hidup
dalam praktik dan literatur:

1. **Pembanding terkecil** — batas stirps adalah bagian
   ahli waris sederajat yang terkecil bagiannya yang
   benar-benar hidup. Bila yang diganti anak laki-laki
   dan ahli waris sederajat yang hidup adalah anak
   perempuan, batasnya adalah bagian anak perempuan
   menurut hitungan awal; kelebihan stirps dialihkan
   kepada ahli waris lain.
2. **Hitung ulang** — batas diterapkan lalu pembagian
   dihitung ulang dengan stirps diperlakukan setara
   pembandingnya, sehingga stirps dan pembanding
   menerima bagian yang sama. Pola ini dirujuk catatan
   kasus K02b kalkulator lab sebagai pola PA Manado.
3. **Derajat yang diganti** — pembandingnya adalah
   bagian hipotetis ahli waris yang diganti itu sendiri
   (anak laki-laki menerima dua bagian), sehingga batas
   tidak pernah mengikat bila yang diganti anak
   laki-laki dan stirps menerima bagian penuh orang
   tuanya.

### Bukti terhitung (kalkulator faraid lab, pecahan eksak)

Keluarga K02: pewaris meninggalkan 1 anak perempuan
hidup dan stirps anak laki-laki yang meninggal lebih
dulu (2 cucu laki-laki). Suite `tests/faraid/kasus-uji.json`
pada main (83/83):

| Mekanika | Kasus | Anak perempuan | Stirps | Per cucu |
|---|---|---|---|---|
| Pembanding terkecil | K02 | 2/3 | 1/3 | 1/6 |
| Hitung ulang | K02b | 1/2 | 1/2 | 1/4 |
| Derajat yang diganti | K02c | 1/3 | 2/3 | 1/3 |

Pada harta Rp600 juta stirps menerima Rp200 juta vs
Rp300 juta vs Rp400 juta — selisih Rp200 juta, bagian
stirps berlipat dua, dari satu frasa yang sama. Kasus K02
(1/3) terverifikasi ulang lokal 9 Desember 2026 dengan
suite referensi (49/49 pada salinan lokal; 83/83 pada
main).

Divergensi bukan kekhasan satu keluarga. Keluarga kedua
(1 anak laki-laki hidup, 1 anak perempuan hidup, stirps
anak laki-laki yang meninggal lebih dulu), dihitung
dengan pecahan eksak 9 Desember 2026:

| Mekanika | Anak laki-laki | Anak perempuan | Stirps |
|---|---|---|---|
| Pembanding terkecil | 8/15 | 4/15 | 1/5 |
| Hitung ulang | 1/2 | 1/4 | 1/4 |
| Derajat yang diganti | 2/5 | 1/5 | 2/5 |

Pada harta Rp600 juta stirps menerima Rp120 juta vs
Rp150 juta vs Rp240 juta. Divergensi hanya hilang bila
tidak ada ahli waris sederajat berbagian lebih kecil
(misalnya hanya anak laki-laki yang hidup): pada
keadaan itu ketiga mekanika bertemu pada 1/2.

### Peta praktik peradilan agama

Bukti praktik berikut berasal dari kajian akademik atas
putusan-putusan tersebut. Penelusuran salinan resmi di
Direktori Putusan MA pada 9 Desember 2026 (lampiran:
`lampiran-verifikasi-war-celah-03.md`) mengonfirmasi
keberadaan perkara PA Banyuwangi dan PA Sungguminasa,
tetapi belum ada amar yang terbaca dari teks putusan
primer karena akses langsung ke Direktori dari rute
jaringan lab tertolak perlindungan situs — status itu
ditandai apa adanya, mengikuti kebiasaan lab.

- **PA Cimahi 0560/Pdt.G/2008/PA.Cmi** — pola keluarga
  yang nyaris sama dengan K02: cucu perempuan dari anak
  laki-laki (WK) melawan anak perempuan pewaris (TT)
  atas tanah 3.107 m². Amar yang dikutip studi
  dokumenter atas berkas perkaranya: WK mendapat 2/3
  bagian, TT 1/3 bagian, berdasar Pasal 176 KHI dan
  An-Nisa ayat 11 dengan menurunkan langsung bagian
  anak laki-laki kepada anaknya; kajian itu mencatat
  majelis tidak memperhatikan batas Pasal 185 ayat (2).
  Hasil 2/3 itu sama dengan mekanika derajat yang
  diganti (K02c), dan berlawanan dengan mekanika
  pembanding terkecil (K02) pada keluarga yang sama
  strukturnya. (Kajian: digilib.uinsgd.ac.id/593,
  termasuk bab I yang mengutip amar.)
- **PA Banyuwangi 2659/Pdt.G/2016/PA.Bwi** — hakim
  menyatakan bagian ahli waris pengganti tidak melebihi
  bagian yang digantikan atau yang sederajat dengannya
  (contoh yang diberikan: bila bagian pembanding 1/4,
  pengganti tidak boleh melebihi 1/4), dan menerapkan
  penggantian juga pada jalur menyamping (keponakan).
  (Kajian: journal.ibrahimy.ac.id, Al-Hukmi 2020.)
- **PA Sungguminasa 1173/Pdt.G/2021/PA.Sgm** — cucu
  menggantikan ayahnya yang wafat lebih dulu; majelis
  menerapkan Pasal 185 secara sistematis. Kajian 2025
  atas putusan ini menegaskan Pasal 185 ayat (2) sebagai
  dasar hukum penting perkara malwaris. (Journal Lex
  Philosophy, pasca-umi.ac.id.)
- **Hakim PA Yogyakarta** (penelitian lapangan UIN Sunan
  Kalijaga) — para hakim sepakat bagian pengganti yang
  melebihi bagian sederajat menyalahi KHI, dan penelitian
  itu sendiri mengangkat pertanyaan persis pada titik
  kaburnya: bila yang diganti laki-laki dan saudara yang
  hidup perempuan, berapa bagian pengganti dengan
  perbandingan 2:1. (digilib.uin-suka.ac.id, eprint
  37538.)
- **Literatur rekonstruksi** — Al-Usariyah (Juli 2024)
  menyimpulkan Pasal 185 "menyisakan kekaburan hukum
  (vague norm)" dan mengusulkan rekonstruksi, termasuk
  pedoman perhitungan bagian ahli waris pengganti.
  (ejournal.stdiis.ac.id.)

### Hasil verifikasi adversarial

Argumentasi lawan yang mungkin diajukan: "sederajat"
berarti derajat yang sama dengan yang diganti, sehingga
mekanika ketiga adalah satu-satunya bacaan yang benar
dan tidak ada kekaburan. Jawabannya: anak perempuan dan
anak laki-laki sama-sama ahli waris derajat anak, tetapi
bagiannya berbeda (2:1 menurut Pasal 176), sehingga
"sederajat" tidak menunjuk satu angka yang unik bila
ahli waris sederajat yang hidup berjenis kelamin berbeda
dengan yang diganti — persis pertanyaan yang diangkat
penelitian PA Yogyakarta. Praktik PA Cimahi 2008 dan
pola hitung ulang menunjukkan pengadilan sendiri tidak
bertemu pada satu mekanika. Kekaburannya nyata dan
material, bukan sekadar perbedaan pendapat akademik.

## 4. Dampak dan kerugian

- Kelompok terdampak: cucu (dan keturunan lebih jauh)
  yang menggantikan orang tua yang meninggal lebih dulu
  daripada pewaris, serta anak kandung pewaris yang
  hidup — terutama keluarga dengan anak perempuan hidup
  dan stirps dari anak laki-laki, konfigurasi yang
  paling umum memicu divergensi.
- Bukti dampak: tabel terhitung di atas (selisih sampai
  Rp200 juta pada harta Rp600 juta, bagian stirps
  berlipat dua) dan putusan PA Cimahi 2008 yang
  menghasilkan ujung 2/3 pada struktur keluarga yang
  sama dengan K02.
- Lima syarat kerugian (untuk jalur harmonisasi,
  dicatat sebagai kerangka): hak atas kepastian hukum
  Pasal 28D ayat (1); kerugian oleh frasa objek berupa
  hasil pembagian yang bergantung tafsir; sifatnya
  aktual pada setiap perkara malwaris dengan ahli waris
  pengganti dan ahli waris sederajat berbagian lebih
  kecil; hubungan sebab-akibat langsung antara frasa
  dan divergensi angka; kerugian hilang bila mekanika
  ditetapkan penjelas otoritatif.

## 5. Kedudukan hukum calon pemohon

Jalur harmonisasi tidak memerlukan pemohon pengujian.
Calon penggerak penjelas: Mahkamah Agung (SEMA/pedoman
teknis peradilan agama) dan pembentuk RUU Hukum
Materiil Peradilan Agama. Peran lab terbatas pada kajian
publik dan bahan meja; tidak ada pengajuan dan tidak
ada kontak eksternal dalam dossier ini.

## 6. Preseden dan bahan pendukung

- SEMA 3 Tahun 2015 — memperjelas subjek ahli waris
  pengganti (termasuk keponakan), tidak mengatur
  mekanika batas ayat (2).
- Putusan PA Cimahi 0560/Pdt.G/2008/PA.Cmi; PA
  Banyuwangi 2659/Pdt.G/2016/PA.Bwi; PA Sungguminasa
  1173/Pdt.G/2021/PA.Sgm — sebagaimana dikaji sumber
  akademik di atas; salinan resmi Direktori Putusan MA
  menunggu verifikasi.
- Nurman Syarif (PA Kudus), "Interpretasi Kedudukan dan
  Bagian Ahli Waris Pengganti" — "sederajat" sebagai
  kata yang diperselisihkan.
- Al-Usariyah Vol. 2 No. 2 (Juli 2024), rekonstruksi
  Pasal 185 — kekaburan norma dan usulan pedoman hitung.
- Kalkulator faraid lab, kasus K02/K02b/K02c (83/83 pada
  main) — bukti terhitung tiga mekanika.

## 7. Petitum usulan (harmonisasi)

Usulan rumusan penjelas untuk SEMA/pedoman teknis atau
revisi KHI, dengan tiga opsi mekanika dan konsekuensi
angkanya pada keluarga K02 (harta Rp600 juta):

- Opsi A (pembanding terkecil): stirps Rp200 juta, anak
  perempuan Rp400 juta. Batas paling melindungi ahli
  waris sederajat yang hidup.
- Opsi B (hitung ulang): stirps Rp300 juta, anak
  perempuan Rp300 juta. Stirps disetarakan dengan
  pembanding terkecil yang hidup.
- Opsi C (derajat yang diganti): stirps Rp400 juta,
  anak perempuan Rp200 juta. Stirps menerima bagian
  penuh orang tuanya; batas ayat (2) praktis tidak
  mengikat untuk stirps anak laki-laki.

Dossier ini tidak memilih opsi; pilihan adalah keputusan
pembentuk penjelas dan, bagi lab, titik validasi KHI-1
yang tetap menunggu praktisi. Masa transisi yang
diusulkan: penjelas berlaku untuk perkara yang belum
berkekuatan hukum tetap, tanpa membuka kembali
pembagian yang sudah selesai.

## 8. Skor prioritas dan keputusan

- Kekuatan bukti 5: teks norma jelas, divergensi
  terhitung dengan pecahan eksak pada dua keluarga,
  praktik pengadilan menunjukkan hasil yang berbeda
  pada struktur yang sama, dan literatur hakim sendiri
  mengakui kekaburannya.
- Keputusan yang dijalankan: dossier masuk repo bersama
  lampiran verifikasinya dan ingest korpus (baris pasal
  KHI-185-1, pembaruan konsep ahli-waris-pengganti-185),
  tetapi status register WAR-CELAH-03 TIDAK dinaikkan
  menjadi "dossier selesai" pada PR ini. Kenaikan status
  menunggu pembacaan teks primer putusan PA Banyuwangi
  2659/Pdt.G/2016/PA.Bwi dari Direktori Putusan MA;
  sesudah teks primer terbaca, status naik dan cermin
  Notion disinkronkan ulang.
- Belum terverifikasi utuh dan ditandai jujur: bukti
  praktik di atas bertumpu pada kajian akademik, dengan
  amar PA Cimahi dikutip studi dokumenter berkas
  perkaranya. Penelusuran salinan resmi 9 Desember 2026
  (rincian: `lampiran-verifikasi-war-celah-03.md` di folder
  yang sama) menemukan PA Banyuwangi
  2659/Pdt.G/2016/PA.Bwi terdaftar di Direktori Putusan
  (register 2016, amar KABUL, kategori Harta Bersama,
  tanggal 29 Desember 2016), perkara PA Sungguminasa
  1173/Pdt.G/2021/PA.Sgm terkonfirmasi nyata dari
  artikel resmi pengadilannya, dan PA Cimahi
  0560/Pdt.G/2008/PA.Cmi tidak terindeks di Direktori;
  akses langsung ke Direktori dari rute jaringan Muse
  tertolak perlindungan situs, sehingga belum ada amar
  yang terbaca dari teks putusan primer. Pola PA
  Manado pada catatan K02b belum ditelusuri ke nomor
  putusannya. Pembacaan teks primer 2659/2016 (dan
  1173/2021 bila dimuat) adalah langkah penutup
  verifikasi sebelum status register naik menjadi
  dossier selesai.
