# Kaidah Kalkulator Faraid v0.1

Dokumen ini adalah spesifikasi kaidah untuk modul kalkulator waris farā'iḍ Lab Legal Tech (repo kesenenlegi). Implementasi referensinya ada di
[`tests/faraid/faraid_reference.py`](../../tests/faraid/faraid_reference.py) dan
kasus ujinya di [`tests/faraid/kasus-uji.json`](../../tests/faraid/kasus-uji.json)
(103 kasus — 22 mode Abu Hanifah, 12 mode muqasamah Syafi'i, 28 mode KHI, 6 kasus radd,
9 kasus saudara seayah, 6 kasus paman, dan 20 kasus anak paman — semuanya lulus
terhadap implementasi referensi dan wawancara).

> Status: draf spesifikasi. Hasil kalkulator adalah alat bantu hitung, bukan
> nasihat hukum dan bukan fatwa. Pembagian nyata tetap memerlukan verifikasi
> ahli waris, harta, utang, wasiat, dan bila perlu penetapan pengadilan.

## Urutan penyelesaian harta

Sebelum faraid dihitung, harta pewaris diselesaikan berurutan:

1. Biaya pengurusan jenazah.
2. Pelunasan utang pewaris.
3. Wasiat, maksimal sepertiga harta bersih dan tidak untuk ahli waris
   (kecuali disetujui ahli waris lain).
4. Sisanya adalah harta warisan yang dibagi dengan kaidah di bawah.

Kalkulator menerima **harta warisan bersih** sebagai masukan; tiga tahap
pertama ditampilkan sebagai pengingat, bukan dihitung otomatis pada v0.1.

## Ahli waris dalam cakupan v0.1

| Kelompok | Kunci masukan | Catatan |
| --- | --- | --- |
| Suami | `suami` | 0/1 |
| Istri | `istri` | 0–4, berbagi rata bagian istri |
| Ayah | `ayah` | 0/1 |
| Ibu | `ibu` | 0/1 |
| Anak laki-laki | `anak_laki` | jumlah |
| Anak perempuan | `anak_perempuan` | jumlah |
| Kakek (ayahnya ayah) | `kakek` | 0/1, menggantikan ayah |
| Nenek dari ibu | `nenek_ibu` | 0/1 |
| Nenek dari ayah | `nenek_ayah` | 0/1 |
| Saudara laki-laki kandung | `saudara_laki_kandung` | jumlah |
| Saudara perempuan kandung | `saudara_perempuan_kandung` | jumlah |
| Saudara laki-laki seayah | `saudara_laki_seayah` | jumlah |
| Saudara perempuan seayah | `saudara_perempuan_seayah` | jumlah |
| Saudara seibu | `saudara_seibu` | jumlah, laki-laki dan perempuan sama |
| Paman kandung | `paman_kandung` | jumlah, saudara laki-laki kandung ayah |
| Paman seayah | `paman_seayah` | jumlah, saudara laki-laki seayah ayah |
| Anak laki-laki paman kandung | `anak_paman_kandung` | jumlah, anak laki-laki paman kandung |
| Anak laki-laki paman seayah | `anak_paman_seayah` | jumlah, anak laki-laki paman seayah |

Di luar cakupan: cucu laki-laki dan perempuan sebagai ahli waris
langsung (di luar jalur ahli waris pengganti KHI), anak saudara di
luar jalur SEMA 3/2015, anak perempuan paman (dzawil arham), dan
keturunan anak paman. Cucu sebagai ahli
waris pengganti menurut Kompilasi Hukum Islam (KHI) sudah dihitung
pada mode KHI v0.2 (lihat di bawah).

## Bagian tetap (furūḍ)

| Ahli waris | Bagian | Syarat |
| --- | --- | --- |
| Suami | 1/2 | tidak ada anak |
| Suami | 1/4 | ada anak |
| Istri (bersama) | 1/4 | tidak ada anak |
| Istri (bersama) | 1/8 | ada anak |
| Ibu | 1/3 | tidak ada anak dan saudara kurang dari dua |
| Ibu | 1/6 | ada anak, atau saudara dua atau lebih |
| Ibu | 1/3 dari sisa | kasus ʿumariyyah (lihat kasus khusus) |
| Ayah | 1/6 | ada anak; ditambah sisa bila hanya anak perempuan |
| Kakek | seperti ayah | ayah tidak ada |
| Nenek (bersama) | 1/6 | ibu tidak ada; nenek ayah juga mensyaratkan ayah tidak ada |
| Anak perempuan | 1/2 | satu orang, tanpa anak laki-laki |
| Anak perempuan | 2/3 bersama | dua orang atau lebih, tanpa anak laki-laki |
| Saudara perempuan kandung | 1/2 | satu orang, tanpa saudara laki-laki kandung dan tanpa anak |
| Saudara perempuan kandung | 2/3 bersama | dua orang atau lebih, syarat sama |
| Saudara perempuan seayah | 1/2 | satu orang, tanpa saudara laki-laki seayah, tanpa anak, dan tanpa saudara kandung |
| Saudara perempuan seayah | 2/3 bersama | dua orang atau lebih, syarat sama |
| Saudara perempuan seayah | 1/6 bersama (takmilah) | bersama tepat satu saudara perempuan kandung; bersama dua atau lebih tidak mendapat fard |
| Saudara seibu | 1/6 | satu orang |
| Saudara seibu | 1/3 bersama | dua orang atau lebih, dibagi sama rata |

"Anak" pada v0.1 berarti anak laki-laki atau anak perempuan pewaris.

## Penghalangan (ḥijāb)

- Ayah menghalangi: kakek, nenek dari ayah, saudara kandung, saudara seibu.
- Kakek (menggantikan ayah) menghalangi saudara seibu. Terhadap saudara
  kandung, kakek mengikuti mode pendapat yang dipilih (lihat bagian
  kakek bersama saudara).
- Anak laki-laki menghalangi: saudara kandung, saudara seibu, saudara seayah.
- Anak perempuan menghalangi: saudara seibu.
- Saudara laki-laki kandung menghalangi: saudara seayah.
- Saudara perempuan kandung yang menjadi ʿaṣabah bersama anak
  perempuan menghalangi saudara seayah (kedudukannya seperti saudara
  laki-laki kandung).
- Kakek pendapat Abu Hanifah menghalangi saudara seayah seperti
  saudara kandung.
- Paman terhalang oleh urutan ʿaṣabah yang lebih dekat (anak
  laki-laki, ayah, kakek, saudara kandung, saudara seayah, anak
  laki-laki saudara kandung); paman seayah juga terhalang paman
  kandung.
- Anak laki-laki paman terhalang oleh urutan ʿaṣabah yang lebih
  dekat (anak laki-laki, ayah, kakek — termasuk muqāsamah Syafi'i
  bersama saudara — saudara kandung dan seayah termasuk saudara
  perempuan yang menjadi ʿaṣabah maʿa al-ghayr, anak laki-laki
  saudara kandung, dan paman kandung maupun seayah); anak paman
  seayah juga terhalang anak paman kandung. Anak paman tidak
  menghalangi saudara seibu dan tidak menurunkan bagian ibu ke
  1/6 (ia bukan saudara pewaris).
- Ibu menghalangi: kedua nenek.
- Ibu tetap turun ke 1/6 oleh dua saudara atau lebih **termasuk** saudara
  yang terhalang oleh ayah/kakek (pendapat jumhur).

## Sisa harta (ʿaṣabah)

Sisa setelah bagian tetap diberikan berurutan:

1. Anak laki-laki, bersama anak perempuan dengan perbandingan 2:1.
2. Ayah (ditambah bagian 1/6 bila ada anak perempuan).
3. Kakek (kedudukan sama dengan ayah).
4. Saudara laki-laki kandung, bersama saudara perempuan kandung 2:1.
5. Saudara perempuan kandung bersama anak perempuan
   (ʿaṣabah maʿa al-ghayr).
6. Saudara laki-laki seayah, bersama saudara perempuan seayah 2:1.
7. Saudara perempuan seayah bersama anak perempuan
   (ʿaṣabah maʿa al-ghayr, bila tidak ada saudara perempuan kandung).
8. Anak laki-laki saudara kandung (keponakan, jalur SEMA 3/2015
   pada mode KHI).
9. Paman kandung (ʿaṣabah bi nafsih).
10. Paman seayah (ʿaṣabah bi nafsih).
11. Anak laki-laki paman kandung (ʿaṣabah bi nafsih).
12. Anak laki-laki paman seayah (ʿaṣabah bi nafsih).

Bila beberapa anak paman sekelompok menerima sisa, sisa dibagi rata
per orang (semuanya laki-laki). Anak perempuan paman bukan ʿaṣabah
dan tidak menerima sisa; kedudukannya dzawil arham di luar model.

## ʿAul dan radd

- **ʿAul**: bila jumlah bagian tetap melebihi harta, asal masalah dinaikkan
  dan setiap bagian dikurangi sebanding. Contoh kasus F04 dan F16.
- **Radd**: bila ada sisa dan tidak ada ʿaṣabah, sisa dikembalikan kepada
  ahli waris bagian tetap sebanding bagian mereka. Perlakuan terhadap
  pasangan mengikuti keputusan lab 5 Desember 2026: mode fikih mengikuti
  jumhur (pasangan tidak menerima radd; sisa ke baitul mal bila hanya
  pasangan yang tersisa), mode KHI mengikuti Pasal 193 KHI (pasangan
  ikut berbagi sisa berimbang). Rincian dan kasus ujinya (R01–R05) ada
  di bagian "Radd dan pasangan" di bawah.

## Kasus khusus

- **ʿUmariyyah (gharrawain)**: pasangan + ibu + ayah tanpa ahli waris lain.
  Ibu mendapat sepertiga **dari sisa** setelah bagian pasangan, agar ayah
  tidak mendapat lebih kecil dari ibu. Kasus F02 dan F03.
- **Musytarakah (ḥimāriyyah)**: suami + ibu/nenek + saudara seibu dua atau
  lebih + saudara laki-laki kandung. Saudara kandung ikut berbagi sepertiga
  saudara seibu sama rata (Syafi'i dan Maliki). Kasus F13.
## Kakek bersama saudara kandung (dua mode pendapat)

Wawancara menanyakan pendapat yang dipakai; bawaan wawancara adalah
Syafi'i, implementasi referensi menerima parameter `mode_kakek`.

**Mode Abu Hanifah (`hanafi`)**: kakek seperti ayah — menghalangi saudara
kandung dan mengambil kedudukan ayah penuh (kasus F22).

**Mode Syafi'i (`syafii`, muqāsamah)**: kakek tidak menghalangi saudara
kandung. Saudara perempuan dihitung setengah unit saudara laki-laki.
Kakek mengambil yang terbesar dari:

- tanpa ahli waris fard lain: muqāsamah (berbagi sebagai saudara
  laki-laki) atau sepertiga harta;
- dengan ahli waris fard lain: muqāsamah atas sisa, sepertiga sisa,
  atau 1/6 harta.

Sisa setelah bagian kakek dibagi ke saudara kandung dengan perbandingan
2:1; bersama anak perempuan, saudara perempuan mengambilnya sebagai
ʿaṣabah maʿa al-ghayr. Bila batas 1/6 melebihi sisa, terjadi ʿaul dan
saudara tidak kebagian. Pendapat ini juga dipegang Maliki dan Hanbali.

**Saudara seayah bersama kakek**: pada pendapat Abu Hanifah kakek
menghalangi saudara seayah seperti saudara kandung (kasus Y06). Pada
mode muqāsamah Syafi'i, bila tidak ada saudara kandung, saudara seayah
diperlakukan seperti kandung dalam muqāsamah (kasus Y07) — keputusan
desain menunggu validasi praktisi. Akdariyyah tidak berubah: prosedur
akdariyyah hanya diterapkan pada saudara perempuan kandung; analog
akdariyyah untuk saudara perempuan seayah tidak diterapkan dan
ditandai sebagai pertanyaan terbuka untuk validator.

**Akdariyyah** (dalam mode Syafi'i): saudara perempuan tanpa saudara
laki-laki, tanpa anak, dan sisa setelah fard lain tidak melebihi 1/6.
Saudara perempuan diberi fardnya (1/2 atau 2/3) dan kakek 1/6, terjadi
ʿaul, lalu bagian kakek dan saudara perempuan digabung dan dibagi 2:1.
Kasus klasiknya suami + ibu + kakek + saudara perempuan menghasilkan
asal masalah 27 (kasus S07).

Kasus uji mode Syafi'i: S01–S12.

## Keputusan terbuka (perlu ketetapan lab)

1. **Radd kepada pasangan** — diputuskan 5 Desember 2026 (lihat
   bagian Radd di bawah): mode fikih mengikuti jumhur (pasangan tidak
   menerima radd; sisa ke baitul mal bila hanya pasangan tersisa),
   mode KHI mengikuti Pasal 193 KHI (pasangan ikut berbagi sisa
   berimbang).
2. **Rincian mode KHI yang menunggu praktisi:** pilihan final
   mekanika batas Pasal 185 ayat (2) di antara tiga bacaan,
   besaran wasiat wajibah per kasus, dan akibat kewarisan Putusan
   MK 46/PUU-VIII/2010. Pembagian internal stirps 2:1 dan bacaan
   tekstual radd Pasal 193 dipertahankan dengan catatan perbedaan
   putusan.
3. **Saudara seayah bersama kakek (muqāsamah):** perlakuan saudara
   seayah seperti kandung bila tidak ada saudara kandung, dan
   tidak diterapkannya analog akdariyyah untuk saudara perempuan
   seayah, adalah keputusan desain menunggu validasi praktisi.
4. **Anak laki-laki paman:** Pasal 174 KHI menyebut anak laki-laki
   paman kandung dan seayah tanpa besaran. Urutan rinci yang
   dipakai kalkulator — sesudah paman kandung dan seayah, anak
   paman kandung mendahului anak paman seayah, sisa dibagi rata
   per orang — adalah pinjaman fikih dan keputusan desain
   menunggu validasi praktisi.

## Jembatan hukum positif Indonesia (KHI)

Lapisan KHI ditampilkan terpisah dari hitungan fikih, tidak dicampur:

- **Harta bersama** (Pasal 96 ayat (1) untuk cerai mati; Pasal 97 untuk cerai hidup): separuh harta bersama adalah hak
  pasangan yang hidup lebih lama dan dikeluarkan **sebelum** faraid.
- **Kelompok ahli waris dan bagian** (Pasal 174, 176–182) pada dasarnya
  sejalan dengan kaidah fikih di atas.
- **Perdamaian pembagian** (Pasal 183): ahli waris boleh sepakat membagi
  secara damai setelah mengetahui bagian masing-masing; kalkulator
  menyediakan angka dasarnya.
- **Ahli waris pengganti** (Pasal 185), **wasiat wajibah** (Pasal 209),
  dan **anak luar kawin** (Pasal 186): dihitung pada mode KHI v0.2
  (lihat bagian Mode KHI di bawah).

## Mode KHI (v0.3)

Mode KHI adalah sakelar pada wawancara dan parameter `mode_khi` pada
implementasi referensi. Bila aktif, ketentuan KHI di bawah diterapkan
di atas kaidah faraid inti. Mode kakek (Syafi'i/Abu Hanifah) tetap
berlaku di dalamnya sebagai **pinjaman fikih**: KHI tidak menentukan
besaran kakek dan nenek, sehingga pilihan muqasamah adalah pengisi
kekosongan, bukan ketentuan KHI. Pasal 177 KHI (bagian ayah) dibaca
bersama SEMA 2/1994 — ayah sepertiga bila pewaris tanpa anak tetapi
meninggalkan pasangan dan ibu, seperenam bila ada anak — yang pada
konfigurasi gharrawain berimpit dengan kaidah asabah lab. Saudara
seayah dihitung menurut Pasal 182 KHI dan paman menurut Pasal 174
KHI dengan besaran pinjaman fikih (lihat sub-bagian di bawah).

Urutan penyelesaian mengikuti Pasal 171 huruf e: pisah harta bersama
(Pasal 96 ayat (1); poligami per rumah tangga menurut Pasal 190),
lalu keperluan pewaris selama sakit, biaya jenazah, utang, dan
pemberian untuk kerabat; kemudian wasiat dan wasiat wajibah; terakhir
faraid. Hibah orang tua kepada anak (Pasal 211) hanya memicu
peringatan, bukan hitungan otomatis.

### Ahli waris pengganti (Pasal 185)

Anak pewaris yang meninggal lebih dulu digantikan kedudukannya oleh
anak-anaknya (cucu pewaris), kecuali anak yang terhalang Pasal 173.
Kaidah hitung:

1. Anak yang meninggal lebih dulu **dianggap hidup** dalam hitungan
   inti, termasuk akibat hijabnya (misalnya menghalangi saudara
   kandung) dan pengaruhnya pada bagian pasangan serta ibu.
2. Stirps (kelompok cucu dari satu anak yang meninggal) menerima
   bagian **per orang** anak yang diganti.
3. **Batas Pasal 185 ayat (2)** — "tidak boleh melebihi bagian ahli
   waris yang sederajat dengan yang diganti" — dibaca tiga cara dalam
   putusan, dan kalkulator menyediakan ketiganya (`mode_batas185`):
   - `terkecil` (bawaan): stirps dibatasi bagian per orang terkecil
     di antara anak kandung yang hidup; kelebihan dibagikan
     sebanding kepada ahli waris lain (kasus K02, K22).
   - `hitung_ulang`: stirps dihitung sebagai satu satuan anak
     perempuan dalam pembagian (pola PA Manado 172/Pdt.G/2015;
     kasus K02b).
   - `derajat_diganti`: "sederajat" mengikuti derajat anak yang
     diganti, sehingga stirps menerima bagian penuh anak itu
     (kasus K02c).
   Bila tidak ada anak kandung yang hidup, batas tidak berlaku.
   Pilihan final menunggu validasi praktisi Pengadilan Agama.
4. Di dalam stirps, cucu laki-laki dan perempuan berbagi **2:1**
   (analogi Pasal 176); bila hanya cucu perempuan, dibagi rata.
   Pembagian sama rata dalam satu putusan Mahkamah Syar'iyah telah
   dikritik karena bertentangan dengan Pasal 176, sehingga 2:1
   adalah bacaan terkuat.

Wawancara menampung maksimal tiga anak yang meninggal lebih dulu
untuk tiap jenis kelamin (batas wawancara, bukan kaidah KHI).

### Saringan ahli waris (Pasal 171 huruf c dan 173)

Ahli waris harus beragama Islam dan tidak terhalang karena hukum.
Mode KHI menyaring:

- **Anak dan pasangan non-Muslim** bukan ahli waris; mereka diarahkan
  ke wasiat wajibah beda agama setara ahli waris sederajat yang
  Muslim, total maksimal sepertiga (Putusan MA 368 K/AG/1995,
  51 K/AG/1999, 16 K/AG/2010, 721 K/AG/2015; kasus K15).
- **Ahli waris terhalang Pasal 173** (dihukum berkekuatan tetap
  karena membunuh/mencoba membunuh/menganiaya berat pewaris atau
  memfitnah dengan pengaduan kejahatan berancaman lima tahun atau
  lebih) dikeluarkan dari hitungan; anak yang terhalang tidak dapat
  digantikan (kasus K16).

### Wasiat wajibah (Pasal 209) dan wasiat (Pasal 195, 201)

Penerima wasiat wajibah pada mode KHI: anak angkat dan orang tua
angkat (Pasal 209), keluarga beda agama (yurisprudensi di atas),
anak nikah siri (SEMA 3/2023), anak hasil zina melalui jalur wasiat
wajibah (Fatwa MUI 11/2012), dan keponakan perempuan (SEMA 3/2015).
Besaran usulan kalkulator adalah **bagian setara ahli waris
sederajat** (seandainya penerima adalah anak kandung, orang tua,
pasangan, atau saudara perempuan), dibatasi total wasiat wajibah
sepertiga; besaran akhir adalah diskresi hakim. Pilihan fraksi manual
(1/3, 1/4, 1/6, 1/8) tetap tersedia.

Gabungan wasiat biasa dan wasiat wajibah dibatasi sepertiga kecuali
semua ahli waris menyetujui kelebihan (Pasal 195 ayat (2)); tanpa
persetujuan, wasiat dilaksanakan sampai sepertiga (Pasal 201) dan
wasiat wajibah diskalakan ke sisa plafon (kasus K18–K19). Bila
penerima sudah menerima wasiat biasa, bacaan harfiah Pasal 209
("yang tidak menerima wasiat") menggugurkan wasiat wajibah; bacaan
top-up tersedia sebagai pilihan dan ditandai belum terverifikasi.

### Anak luar kawin (Pasal 186 dan cabang-cabangnya)

Dari pewaris perempuan, anak luar kawin selalu dihitung sebagai anak
(Pasal 186). Dari pewaris laki-laki, status perkawinan orang tua
menentukan cabang:

- Perkawinan tercatat atau sudah isbat nikah: anak sah, ahli waris
  penuh (kasus K13).
- Nikah siri tanpa isbat: penerima wasiat wajibah (SEMA 3/2023;
  kasus K11).
- Di luar perkawinan (zina): bukan ahli waris ayah; jalur wasiat
  wajibah menurut Fatwa MUI 11/2012 (kasus K12).
- Hubungan darah terbukti (DNA/pengakuan): Putusan MK
  46/PUU-VIII/2010 mengakui hubungan perdata dengan ayah biologis,
  tetapi akibat kewarisannya belum seragam di Pengadilan Agama;
  kalkulator tidak menghitung dan menandai perlu penetapan
  Pengadilan Agama (kasus K14).

### Saudara seayah (Pasal 182), paman dan anak paman (Pasal 174)

Pasal 182 KHI mengatur saudara perempuan kandung atau seayah:
seperdua bila sendiri, dua pertiga bersama bila dua orang atau
lebih, dan bersama saudara laki-laki berbagi 2:1 sebagai asabah.
Kalkulator menerapkan kaidah lengkapnya: saudara perempuan seayah
mendapat takmilah 1/6 bersama tepat satu saudara perempuan kandung
(kasus Y04, Y09), tidak mendapat fard bersama dua saudara perempuan
kandung atau lebih, dan terhalang oleh ayah, anak laki-laki, saudara
laki-laki kandung, serta saudara perempuan kandung yang menjadi
asabah bersama anak perempuan (kasus Y05). Kaidah takmilah ini
sejalan dengan kitab Syafi'i Kifayatul Akhyar (saudara perempuan
seayah bersama saudara perempuan kandung mendapat seperenam).

Paman tercantum dalam kelompok ahli waris Pasal 174 KHI tanpa
besaran. Besarannya diisi kaidah fikih sebagai asabah bi nafsih
sesudah urutan asabah yang lebih dekat — paman kandung mendahului
paman seayah (kasus P01–P06, K26) — dan dilabeli **pinjaman
fikih** pada hasil mode KHI.

Anak laki-laki paman kandung dan anak laki-laki paman seayah juga
tercantum Pasal 174 KHI tanpa besaran. Kalkulator mengisi
besarannya dengan kaidah fikih sebagai asabah bi nafsih sesudah
paman: anak paman kandung mendahului anak paman seayah, paman
seayah tetap mendahului anak paman kandung, dan sisa dibagi rata
per orang dalam satu kelompok (kasus A01–A20). Urutan rinci ini
dilabeli **pinjaman fikih** dan merupakan keputusan desain
menunggu validasi praktisi. Anak perempuan paman adalah dzawil
arham: bukan asabah, tidak menerima sisa dalam model ini, dan
dinyatakan eksplisit pada hasil wawancara dan halaman publik.

### Penegas munasakhah

Wawancara menanyakan urutan kematian anak secara eksplisit. Anak
yang meninggal **lebih dulu** dari pewaris masuk jalur ahli waris
pengganti Pasal 185; anak yang meninggal **sesudah** pewaris
(munasakhah) dihitung sebagai ahli waris yang hidup pada pembagian
ini, dan bagiannya menjadi warisan tersendiri bagi anak-anaknya
(kasus K25). Kalkulator tidak diam-diam memasukkan anak
munasakhah sebagai pengganti.

### Keponakan (SEMA 3/2015)

Bila pewaris tidak mempunyai anak dan saudara kandung meninggal lebih
dulu, anak laki-laki saudara kandung menjadi ahli waris asabah dan
anak perempuannya menerima wasiat wajibah setara saudara perempuan
(kasus K17). Pengganti dibatasi sampai derajat cucu.

### Radd dan pasangan (keputusan 5 Desember 2026)

Radd adalah pengembalian sisa harta kepada ahli waris bagian tetap
(dzawil furud) sebanding bagian mereka, bila jumlah fard kurang dari
satu dan tidak ada asabah. Persoalan klasiknya: apakah suami/istri
ikut menerima radd?

- **Mode fikih — jumhur:** pasangan **tidak** menerima radd, karena
  hubungan perkawinan terputus oleh kematian dan radd adalah hak
  kerabat nasab. Bila hanya pasangan yang tersisa sebagai dzawil
  furud, sisa harta masuk **baitul mal** dan tampil sebagai baris
  tersendiri pada hasil (kasus R01–R02). Ini menggantikan posisi v0.1
  yang mengembalikan sisa kepada pasangan. Dalam konteks KHI,
  penyerahan ke Baitul Mal dilakukan melalui putusan Pengadilan
  Agama bila tidak ada ahli waris atau tidak diketahui (Pasal 191).
- **Mode KHI — Pasal 193:** sisa dibagi berimbang di antara dzawil
  furud, termasuk pasangan, karena Pasal 193 KHI tidak mengecualikan
  suami/istri dari pembagian sisa (kasus R03–R06). Bacaan ini kuat
  secara tekstual, tetapi praktik Pengadilan Agama tidak seragam:
  sebagian putusan memberi radd ke pasangan (PA Sampang, PA Tanjung),
  sebagian tidak (PA Banjarmasin 230/Pdt.P/2013/PA.Bjm), dan praktik
  pasangan-tunggal (R04, R06) belum terverifikasi seragam. Hasil
  mode KHI menampilkan catatan perbedaan ini.

Perbandingan pasangan kasus yang sama pada dua mode (F06 vs R05,
F20 vs R03, R02 vs R04) menunjukkan perbedaan kedua pendapat secara
eksplisit pada hasil perhitungan.

Kasus uji mode KHI: K01–K26 (termasuk K02b dan K02c) dan R03–R06.
Kasus uji saudara seayah: Y01–Y09; kasus uji paman: P01–P06;
kasus uji anak paman: A01–A20 (A17–A20 mode KHI).

## Cara menjalankan kasus uji

```bash
python3 tests/faraid/run_kasus_uji.py
```

Setiap kasus memeriksa total bagian tepat 1 dan mencocokkan bagian kelompok
serta per orang terhadap nilai yang dihitung manual dari kaidah di atas.
