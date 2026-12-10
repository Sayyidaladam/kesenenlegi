# Pilot 1 — Kajian Celah Bidang Waris & Kompilasi Hukum Islam

Pilot pertama program kajian celah (rancangan:
[riset/program-kajian-celah-uji-materiil.md](../riset/program-kajian-celah-uji-materiil.md)).
Bidang ini dipilih sebagai pemanasan karena bahan lab paling dalam
di sini: kalkulator faraid mode KHI v0.3 (66/66 kasus uji) sudah
memetakan titik-titik tafsir KHI secara komputasional.

## Peta korpus dan hierarki

| Peraturan | Kedudukan | Relevansi waris |
|---|---|---|
| UUD 1945 Pasal 28B ayat (2), 28D ayat (1), 28E ayat (1), 29 | Konstitusi | Batu uji MK: hak anak, kepastian hukum, kebebasan beragama |
| UU 1/1974 tentang Perkawinan jo. UU 16/2019 | Undang-undang | Pasal 35–36 harta bersama; Pasal 43 kedudukan anak luar kawin; Pasal 2 pencatatan perkawinan |
| UU 7/1989 jo. UU 3/2006 jo. UU 50/2009 tentang Peradilan Agama | Undang-undang | Kewenangan PA atas perkawinan, kewarisan, wasiat, hibah bagi Muslim |
| PP 9/1975 | Peraturan pemerintah | Pelaksanaan UU Perkawinan (pencatatan, tata cara) |
| Instruksi Presiden 1/1991 + Keputusan Menteri Agama 154/1991 | Instruksi presiden (bukan jenis peraturan dalam hierarki Pasal 7 UU 12/2011) | Penyebarluasan KHI; KHI menjadi pedoman hukum materiil PA |
| Kompilasi Hukum Islam (229 pasal; Buku II kewarisan Pasal 171–214) | Pedoman hasil lokakarya ulama 1988 | Hukum materiil waris Islam terapan di PA |
| Putusan MK 46/PUU-VIII/2010 | Putusan pengujian undang-undang | Pasal 43 ayat (1) UU 1/1974 inkonstitusional bersyarat: hubungan perdata anak luar kawin dengan ayah biologis yang terbukti |
| SEMA dan yurisprudensi MA | Pedoman peradilan | Antara lain SEMA 3/2015 (keponakan), SEMA 3/2023 (anak nikah siri), wasiat wajibah beda agama |

Catatan hierarki yang menentukan jalur: Inpres tidak termasuk
jenis peraturan perundang-undangan dalam Pasal 7 UU 12/2011
jo. UU 13/2022, dan Kepmenag 154/1991 meminta instansi "sedapat
mungkin" menerapkan KHI. Karena itu KHI sendiri bukan objek
pengujian MK (bukan undang-undang) dan kedudukannya sebagai objek
hak uji materiil MA diperdebatkan; jalur yang bersih untuk celah
KHI adalah **harmonisasi dan penguatan dasar hukum**, sedangkan
jalur pengujian norma yang tersedia adalah terhadap undang-undang
induknya (UU 1/1974) di MK.

## Temuan terverifikasi

Register lengkap ada di `temuan-celah.csv` (kode WAR-CELAH-01
s.d. 06). Ringkasannya:

1. **WAR-CELAH-01 — Status formal KHI (C6/C4).** Hukum materiil
   waris bagi mayoritas warga Muslim bertumpu pada instrumen di
   luar hierarki peraturan perundang-undangan. Akibatnya kepastian
   hukum bergantung pada konsistensi yurisprudensi, bukan pada
   norma tertulis yang dapat diuji. Jalur: harmonisasi —
   penguatan dasar hukum KHI (misalnya pengangkatan materi KHI ke
   dalam undang-undang hukum keluarga atau peraturan pemerintah),
   bukan gugatan langsung.
2. **WAR-CELAH-02 — Pasal 186 KHI pasca Putusan MK 46/2010
   (C1/C4).** Pasal 186 menyatakan anak luar kawin hanya saling
   mewaris dengan ibu dan keluarga ibu. Putusan MK 46/2010
   menegaskan hubungan perdata anak luar kawin dengan ayah
   biologis yang terbukti secara ilmiah, tetapi tidak otomatis
   memberi hak waris; KHI dan pedoman PA belum menyesuaikan
   akibat kewarisannya secara tertulis. Ditambah Pasal 43 ayat (2)
   UU 1/1974 mendelegasikan pengaturan kedudukan anak luar kawin
   ke Peraturan Pemerintah yang sampai kini belum mengatur
   kewarisannya. Jalur: harmonisasi (PP Pasal 43 ayat (2) +
   penyesuaian KHI), dengan opsi MK terbatas. Dossier lengkap:
   `dossier-waris-pasal-186.md`.
3. **WAR-CELAH-03 — Batas ahli waris pengganti Pasal 185 ayat (2)
   (C3).** Frasa "tidak boleh melebihi bagian ahli waris yang
   sederajat" terbukti multitafsir secara komputasional: kalkulator
   lab harus menyediakan tiga mekanika batas berbeda (pembanding
   terkecil, hitung ulang, derajat yang diganti) karena teksnya
   tidak menentukan satu. Perbedaan mekanika mengubah hasil
   pembagian secara material. Jalur: harmonisasi — penegasan
   lewat SEMA/Perma atau perubahan KHI. Kekuatan bukti tertinggi
   di pilot ini karena dibuktikan dengan kasus uji berangka.
4. **WAR-CELAH-04 — Wasiat wajibah Pasal 209 (C3/C4).** Kata
   "dapat" dan ketiadaan parameter besaran membuat wasiat wajibah
   sepenuhnya diskresioner; yurisprudensi memperluas penerimanya
   (anak tiri, kerabat beda agama, anak nikah siri) tanpa dasar
   teks yang eksplisit. Jalur: harmonisasi — parameter besaran
   dan kriteria penerima ditegaskan tertulis.
5. **WAR-CELAH-05 — Perdamaian Pasal 183 (C3/C8).** Pembagian
   secara perdamaian dibolehkan sesudah tiap ahli waris menyadari
   bagiannya, tetapi tidak ada perlindungan prosedural bagi ahli
   waris lemah (anak di bawah umur, ahli waris yang tidak cakap)
   agar "menyadari" benar-benar terpenuhi. Jalur: harmonisasi
   prosedural di PA.
6. **WAR-CELAH-06 — Radd pasangan Pasal 193 (C3).** Teks Pasal 193
   tidak mengecualikan suami/istri dari pembagian sisa, berbeda
   dari jumhur fikih; praktik putusan PA belum seragam. Jalur:
   harmonisasi yurisprudensi.

## Yang gugur pada verifikasi adversarial

- Dugaan pertentangan Pasal 96–97 KHI (harta bersama separuh)
  dengan Pasal 35 UU 1/1974: **gugur**. Pasal 35 mengatur
  penggolongan harta bersama, Pasal 96 mengatur akibat putusnya
  perkawinan; keduanya konsisten sebagai norma umum dan norma
  pelaksanaan bagi Muslim.
- Dugaan Pasal 171 huruf c (ahli waris harus beragama Islam)
  bertentangan dengan Pasal 28E UUD 1945: **tidak dilanjutkan**
  sebagai temuan gugatan. KHI adalah hukum materiil bagi Muslim
  berdasarkan asas personalitas keislaman UU Peradilan Agama, dan
  jalur wasiat wajibah beda agama sudah menjadi katup yurisprudensi;
  argumentasi konstitusionalnya lemah dibanding temuan lain.
  Dicatat sebagai bahan kajian lanjutan, bukan temuan aktif.

## Kesimpulan pilot

Bidang waris/KHI kaya celah nyata, tetapi jalurnya dominan
**harmonisasi dan penguatan dasar hukum**, bukan gugatan
pengujian langsung — karena KHI bukan undang-undang dan bukan
peraturan dalam hierarki. Nilai pilot ini adalah membuktikan
metodologi: deteksi celah dengan bukti komputasional (WAR-CELAH-03)
dan pemetaan jalur yang jujur. Dossier gugatan pertama program
ini lebih tepat lahir dari bidang dengan objek peraturan yang
bersih untuk diuji (pilot keuangan/pinjol ke MA).

## Catatan perkembangan 10 Desember 2026 — tindak lanjut harmonisasi

WAR-CELAH-04 (wasiat wajibah Pasal 209) naik menjadi
dossier selesai lewat dossier ringkas
`dossier-waris-wasiat-wajibah.md` (parameter setara
sederajat, plafon gabungan 1/3, kriteria penerima
tertulis). WAR-CELAH-01, 05, dan 06 tetap temuan
terverifikasi dengan alasan kebutuhan bukti yang dicatat
pada bagian 5 dossier tersebut.
