# Kaidah Kalkulator Faraid v0.1

Dokumen ini adalah spesifikasi kaidah untuk modul kalkulator waris farā'iḍ Lab Legal Tech (repo kesenenlegi). Implementasi referensinya ada di
[`tests/faraid/faraid_reference.py`](../../tests/faraid/faraid_reference.py) dan
kasus ujinya di [`tests/faraid/kasus-uji.json`](../../tests/faraid/kasus-uji.json)
(49 kasus — 22 mode Abu Hanifah, 12 mode muqasamah Syafi'i, 10 mode KHI, dan 5 kasus radd — semuanya
lulus terhadap implementasi referensi dan wawancara).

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
| Saudara seibu | `saudara_seibu` | jumlah, laki-laki dan perempuan sama |

Di luar cakupan v0.1 (direncanakan v0.2): cucu laki-laki dan perempuan
sebagai ahli waris langsung, saudara seayah, anak saudara, dan paman.
Cucu sebagai ahli waris pengganti menurut Kompilasi Hukum Islam (KHI)
sudah dihitung pada mode KHI v0.2 (lihat di bawah).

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
| Saudara seibu | 1/6 | satu orang |
| Saudara seibu | 1/3 bersama | dua orang atau lebih, dibagi sama rata |

"Anak" pada v0.1 berarti anak laki-laki atau anak perempuan pewaris.

## Penghalangan (ḥijāb)

- Ayah menghalangi: kakek, nenek dari ayah, saudara kandung, saudara seibu.
- Kakek (menggantikan ayah) menghalangi saudara seibu. Terhadap saudara
  kandung, kakek mengikuti mode pendapat yang dipilih (lihat bagian
  kakek bersama saudara).
- Anak laki-laki menghalangi: saudara kandung, saudara seibu.
- Anak perempuan menghalangi: saudara seibu.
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
2. **Rincian mode KHI** (batas Pasal 185 ayat (2) dan pembagian di
   dalam stirps) mengikuti keputusan desain v0.2 di bawah dan menunggu
   validasi praktisi Pengadilan Agama.

## Jembatan hukum positif Indonesia (KHI)

Lapisan KHI ditampilkan terpisah dari hitungan fikih, tidak dicampur:

- **Harta bersama** (Pasal 96–97): separuh harta bersama adalah hak
  pasangan yang hidup lebih lama dan dikeluarkan **sebelum** faraid.
- **Kelompok ahli waris dan bagian** (Pasal 174, 176–182) pada dasarnya
  sejalan dengan kaidah fikih di atas.
- **Perdamaian pembagian** (Pasal 183): ahli waris boleh sepakat membagi
  secara damai setelah mengetahui bagian masing-masing; kalkulator
  menyediakan angka dasarnya.
- **Ahli waris pengganti** (Pasal 185), **wasiat wajibah** (Pasal 209),
  dan **anak luar kawin** (Pasal 186): dihitung pada mode KHI v0.2
  (lihat bagian Mode KHI di bawah).

## Mode KHI (v0.2)

Mode KHI adalah sakelar pada wawancara dan parameter `mode_khi` pada
implementasi referensi. Bila aktif, tiga ketentuan KHI diterapkan di
atas kaidah faraid inti; mode kakek (Syafi'i/Abu Hanifah) tetap berlaku
di dalamnya.

### Ahli waris pengganti (Pasal 185)

Anak pewaris yang meninggal lebih dulu digantikan kedudukannya oleh
anak-anaknya (cucu pewaris). Kaidah hitung v0.2:

1. Anak yang meninggal lebih dulu **dianggap hidup** dalam hitungan
   inti, termasuk akibat hijabnya (misalnya menghalangi saudara
   kandung) dan pengaruhnya pada bagian pasangan serta ibu.
2. Stirps (kelompok cucu dari satu anak yang meninggal) menerima
   bagian **per orang** anak yang diganti.
3. **Batas Pasal 185 ayat (2):** bagian stirps tidak boleh melebihi
   bagian per orang terkecil di antara anak kandung yang masih hidup.
   Kelebihan di atas batas dibagikan sebanding kepada ahli waris lain.
   Bila tidak ada anak kandung yang hidup, batas tidak berlaku dan
   stirps berdiri seperti anak yang diganti.
4. Di dalam stirps, cucu laki-laki dan perempuan berbagi **2:1**;
   bila hanya cucu perempuan, dibagi rata.

Butir 3 dan 4 adalah keputusan desain v0.2: Pasal 185 tidak merinci
pembanding batas maupun pembagian internal stirps, sehingga keduanya
menunggu validasi praktisi. Wawancara v0.2 menampung maksimal tiga
anak yang meninggal lebih dulu untuk tiap jenis kelamin.

### Wasiat wajibah (Pasal 209)

Anak angkat dan orang tua angkat yang tidak menerima wasiat berhak atas
wasiat wajibah maksimal sepertiga harta. Wawancara menanyakan ada
tidaknya penerima, jumlah penerima, dan pilihan bagian (1/3, 1/4, 1/6,
atau 1/8 dari harta bersih setelah biaya jenazah dan utang). Wasiat
wajibah bersama wasiat biasa tidak boleh melebihi sepertiga; wawancara
menolak kombinasi yang melampaui batas itu. Jumlahnya diambil sebelum
faraid dan tampil sebagai baris tersendiri pada hasil.

### Anak luar kawin (Pasal 186)

Anak luar kawin hanya bernasab dan berhubungan waris dengan ibu dan
keluarga ibu. Mode KHI menghitung anak luar kawin sebagai anak hanya
bila pewaris perempuan; bila pewaris laki-laki, anak luar kawin tidak
dihitung dan dicatat pada daftar terhalang beserta alasannya.

Kasus uji mode KHI: K01–K10.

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
  yang mengembalikan sisa kepada pasangan.
- **Mode KHI — Pasal 193:** sisa dibagi berimbang di antara dzawil
  furud, termasuk pasangan, karena Pasal 193 KHI tidak mengecualikan
  suami/istri dari pembagian sisa (kasus R03–R05).

Perbandingan pasangan kasus yang sama pada dua mode (F06 vs R05,
F20 vs R03, R02 vs R04) menunjukkan perbedaan kedua pendapat secara
eksplisit pada hasil perhitungan.

## Cara menjalankan kasus uji

```bash
python3 tests/faraid/run_kasus_uji.py
```

Setiap kasus memeriksa total bagian tepat 1 dan mencocokkan bagian kelompok
serta per orang terhadap nilai yang dihitung manual dari kaidah di atas.
