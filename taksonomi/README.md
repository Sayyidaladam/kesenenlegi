# Taksonomi Masalah Hukum Indonesia

Taksonomi masalah hukum berbahasa Indonesia untuk *issue spotting*:
mengenali jenis masalah hukum dari cerita pengguna, lalu mengarahkannya ke
forum dan bantuan yang tepat. Taksonomi ini adalah data terbuka Lab Legal
Tech (CC BY 4.0) yang dapat dipakai ulang sebagai data.

Berkas data: [`taksonomi-masalah-hukum.csv`](taksonomi-masalah-hukum.csv)

## Struktur

Taksonomi tersusun tiga tingkat, mengikuti pola LIST (Legal Issues
Taxonomy) dari Stanford Legal Design Lab: kode hierarkis yang stabil,
label kanonis, definisi bahasa sederhana, dan contoh konkret, sehingga
dapat dipakai konsisten sebagai label oleh manusia maupun mesin.

| Tingkat | Isi | Contoh kode |
|---|---|---|
| 1 — Bidang | Rumpun besar masalah hukum untuk perutean awal | `KEL` |
| 2 — Kategori | Kelompok masalah dalam satu bidang | `KEL-01` |
| 3 — Sub-isu | Masalah spesifik yang dapat dikenali dari cerita pengguna | `KEL-01-02` |

Kolom CSV: `kode`, `level`, `kode_induk`, `label_id`, `label_en`,
`definisi_id`, `kata_kunci`, `forum_utama`, `contoh_masalah`, `rujukan`.

- `kata_kunci` berisi frasa bahasa sehari-hari (dipisah `;`) yang biasa
  dipakai warga saat menceritakan masalahnya — bahan pencocokan awal
  *issue spotting* berbasis kata kunci maupun pelabelan dataset.
- `forum_utama` adalah forum yang lazim menangani sub-isu tersebut.
- `rujukan` adalah dasar hukum utama, bukan nasihat hukum.

Versi 0.2 memuat 13 bidang, 59 kategori, dan 129 sub-isu (201 baris).
Versi 0.1 (184 baris) ditinjau AI secara adversarial pada 5 Desember
2026; temuan dan perbaikannya dicatat di
[`../riset/validasi-ai.md`](../riset/validasi-ai.md).

## Dasar penyusunan

- **LIST Stanford Legal Design Lab** — taksonomi masalah hukum yang
  berpusat pada pengguna dan dapat dibaca mesin, dengan kode hierarkis
  stabil, definisi bahasa sederhana, dan contoh; dipakai untuk pelabelan
  cerita masalah hukum pada proyek Learned Hands. Lihat
  [dataset LIST di JusticeBench](https://www.justicebench.org/dataset/LIST)
  dan [Better Legal Internet](https://betterinternet.law.stanford.edu/).
- **Klasifikasi perkara Indonesia** — empat lingkungan peradilan
  (umum, agama, tata usaha negara, militer) dan pengelompokan perkara
  Mahkamah Agung (perdata umum, perdata khusus, pidana umum, pidana
  khusus, perdata agama, pidana militer, TUN), lihat ringkasan di
  [jangkargroups.co.id](https://jangkargroups.co.id/mahkamah-agung-membawahi-4-peradilan-yaitu-pengertian/).
- **Kewenangan Pengadilan Agama** — sembilan bidang Pasal 49 UU 3/2006
  (perkawinan, waris, wasiat, hibah, wakaf, zakat, infak, sedekah, ekonomi
  syariah) beserta jenis perkara rincinya seperti cerai talak, cerai
  gugat, isbat nikah, dispensasi kawin, hadhanah, dan penetapan ahli
  waris. Lihat [FAQ Pengadilan Agama Salatiga](https://pa-salatiga.go.id/faq/)
  dan [InfoHukum](https://infohukum.com/artikel/pengadilan-agama-kewenangan-perkara-apa-saja).

Berbeda dari LIST yang disusun untuk yurisdiksi dan bahasa Amerika
Serikat, taksonomi ini dibangun dari kategori perkara dan praktik bantuan
hukum Indonesia, termasuk jembatan hukum positif dan hukum Islam
(waris faraid, wakaf, ekonomi syariah) yang menjadi kekhasan lab ini.

## Kaitan dengan wawancara intake

Pilihan **Kategori masalah** pada wawancara intake bantuan hukum
(`docassemble/kesenenlegi/data/questions/intake-bantuan-hukum.yml`) memakai label tingkat 1
taksonomi ini persis sama, ditambah pilihan "Lainnya". Pemeriksa CI
memvalidasi kesamaan itu, sehingga kategori intake dan taksonomi tidak
dapat menyimpang diam-diam. Langkah berikutnya yang direncanakan adalah
memakai kata kunci tingkat 3 untuk menyarankan sub-isu dari uraian
masalah yang ditulis pemohon.

## Pemakaian untuk issue spotting

Implementasi acuannya adalah [`issue_spotting.py`](issue_spotting.py),
diuji oleh `tests/taksonomi/test_spotting.py` (49 cerita: contoh dasar
lab, cerita adversarial berbahasa sehari-hari, dan kasus false
positive dari peninjauan AI) dan korpus hold-out kasus nyata di
`tests/taksonomi/uji_holdout.py`:

1. Normalisasi cerita pengguna menjadi huruf kecil.
2. Stemming sederhana bahasa Indonesia pada kata kunci dan teks
   (awalan/akhiran umum dilucuti), lalu cocokkan frasa `kata_kunci`
   setiap sub-isu sebagai frasa **berbatas kata**, bukan substring
   bebas (agar "rups" tidak cocok di dalam "korupsi").
3. Untuk satu sub-isu, frasa cocok terpanjang menang dan frasa yang
   tumpang tindih tidak dihitung lagi, mencegah penghitungan ganda
   frasa bersarang.
4. Skor sub-isu adalah jumlah bobot frasa: frasa khas 1,0, kata
   generik lintas bidang (ganti rugi, tersangka, mitra, bocor, ktp,
   kk, izin) 0,4. Seri diputus oleh total karakter frasa, lalu kode
   terkecil, agar deterministik. Bidang adalah awalan kode sub-isu
   teratas.
5. Keluaran bersifat **multi-label**: semua sub-isu yang cocok
   ditampilkan terurut. Pasangan tumpang tindih yang dikenal
   (misalnya KDRT pada KEL-05-01 dan PID-01-02) keduanya tampil,
   karena keduanya jalur yang sah.
6. Bila frasa penyalahgunaan identitas cocok pada DIG-01-02, sub-isu
   itu didahulukan atas KON-04-01 dan KEU-03-01: akar masalahnya
   adalah penyalahgunaan data, bukan penagihannya.
7. Tampilkan sub-isu teratas beserta `forum_utama` sebagai saran awal,
   bukan kesimpulan hukum.

Pencocokan kata kunci adalah garis dasar yang transparan. Ia tidak
menggantikan penilaian advokat, terutama untuk masalah yang tumpang
tindih antar bidang (misalnya KDRT yang juga pidana, atau pinjol yang
juga perlindungan konsumen).

## Status dan batasan

Taksonomi v0.1 adalah draf yang disusun dari sumber di atas dan lulus
pemeriksaan struktural lokal (kode unik, induk valid, kata kunci terisi,
dan uji pencocokan contoh cerita). Ia **belum divalidasi praktisi**
(advokat, LBH, atau panitera) dan belum diuji pada data cerita nyata.
Kode bersifat stabil: kode yang sudah terbit tidak dipakai ulang untuk
makna lain; perubahan makna dilakukan dengan menambah kode baru.

## Lisensi

Data taksonomi ini berlisensi CC BY 4.0 — lihat `LICENSE` di akar repo.
Atribusi: Ahmad Sayyid Al Adam, Lab Legal Tech.
