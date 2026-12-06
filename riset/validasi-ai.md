# Peninjauan AI Putaran 1 — Taksonomi & Mode KHI (5 Desember 2026)

Dokumen ini mencatat peninjauan adversarial oleh AI terhadap dua
karya draf lab sebelum validasi praktisi. Peninjauan AI menaikkan
kualitas dan menyusutkan daftar pertanyaan untuk praktisi, tetapi
**bukan** validasi praktisi: status kedua karya tetap "belum
divalidasi praktisi" sampai praktisi manusia menilainya (lihat
[`validasi-praktisi.md`](validasi-praktisi.md)).

## Metode

- Audit taksonomi: pembacaan penuh CSV v0.1, analisis programatis kata
  kunci, uji issue spotting adversarial (cerita warga baru berbahasa
  sehari-hari), dan verifikasi forum meragukan ke sumber hukum publik.
- Audit mode KHI: pencocokan kaidah lab dengan bunyi Pasal 185, 186,
  193, 209, dan 96–97 KHI serta Putusan MK 46/PUU-VIII/2010.
- Perbaikan yang faktual dan terverifikasi sumber diterapkan langsung
  sebagai taksonomi v0.2; keputusan yang sifatnya konvensi praktik
  disisihkan untuk praktisi.

## Temuan taksonomi (v0.1 → v0.2)

Uji spotting adversarial pada v0.1 hanya meluluskan 4 dari 20 cerita
baru tingkat bidang, jauh dari klaim internal 16/16 yang ternyata
hanya berlaku untuk cerita yang kata kuncinya disiapkan dari cerita
yang sama. Temuan kritis yang diperbaiki di v0.2:

### Forum yang salah atau usang

- KEL-03-04 pengangkatan anak: bagi Muslim kewenangan Pengadilan
  Agama (Penjelasan Pasal 49 UU 3/2006), bukan hanya Pengadilan Negeri.
- WAR-01-01 penetapan ahli waris: jalur non-Muslim (PN/notaris/SKW)
  ditambahkan.
- USA-05-01: keberatan putusan KPPU ke Pengadilan Niaga (UU 11/2020,
  Perma 3/2021), bukan PN.
- KES-01-01: MKDKI digantikan Majelis Disiplin Profesi (UU 17/2023);
  penyidikan pidana tenaga medis memerlukan rekomendasi MDP.
- DIG-01-01: Lembaga PDP belum terbentuk; pengawasan transisi oleh
  Kementerian Komunikasi dan Digital.
- KEU-04-01, KON-04-01, KEU-01-01: BPSK tidak berwenang atas sengketa
  jasa keuangan (Putusan MA 253 K/Pdt.Sus-BPSK/2017); forum luar
  pengadilannya LAPS SJK, OJK adalah kanal pengaduan.
- Seluruh rujukan bidang KER diperbarui ke UU 27/2026 tentang
  Pelindungan Ketenagakerjaan (berlaku 28 Oktober 2026).
- Perbaikan sedang/ringan: KER-04-01, KER-03-02, KEL-02-03, TAN-05-01,
  WAR-04-03, TUN-02-01, PER-02-02 (Jasa Raharja), KEL-05-01
  (penetapan perlindungan, UPTD PPA), nama kementerian LING/DIG,
  alternatif Basyarnas pada KEU-05, dan pemilah PTUN vs PN pada
  TAN-01-01.

### Masalah warga yang belum punya rumah

Ditambahkan 16 sub-isu dan 1 kategori baru (total 201 baris: 13
bidang, 59 kategori, 129 sub-isu): kekerasan seksual (UU TPKS),
perdagangan orang, judi online, pekerja migran (kategori KER-06),
penahanan ijazah, SLIK OJK, paylater, koperasi simpan pinjam
bermasalah, penggusuran, perumahan & pengembang, perkawinan beda
agama, perjanjian perkawinan, bantuan sosial, layanan pendidikan,
imigrasi, dan wasiat wajibah sebagai sub-isu tersendiri.

### Mesin spotting

- Pencocokan substring bebas menghasilkan false positive absurd
  ("rups" cocok di dalam "korupsi"; "bocor" membuat atap bocor
  terklasifikasi kebocoran data). Diganti pencocokan berbatas kata.
- Frasa bersarang terhitung ganda; kini frasa terpanjang menang tanpa
  tumpang tindih.
- Tie-break kini deterministik dan terdokumentasi; keluaran
  multi-label agar pasangan KDRT (KEL-05-01 + PID-01-02) keduanya
  tampil; penyalahgunaan identitas (DIG-01-02) didahulukan atas
  penagihan/pinjol.
- Kata kunci generik diketatkan ("bocor", "kk", "mitra",
  "perwakilan") dan bahasa warga ditambahkan (begal, galbay, girik,
  digusur, ijazah ditahan, BPJS tidak aktif, dan sejenisnya).
- "Suami menikah siri" dipindahkan dari isbat nikah ke izin poligami.
- Implementasi acuan: `taksonomi/issue_spotting.py`; uji:
  `tests/taksonomi/test_spotting.py` — **49/49 kasus lulus** (contoh
  dasar, cerita adversarial, dan kasus false positive audit).

### Sisa untuk praktisi (tidak diputus AI)

1. Apakah KDRT ditampilkan sebagai dua jalur atau satu jalur utama.
2. Prioritas pintu masuk pinjol/penipuan (KEU–DIG–KON–PID) dalam
   praktik LBH.
3. Batas PTUN vs PN pada sertifikat tumpang tindih dalam praktik
   setempat.
4. Status pekerja platform pasca-UU 27/2026 dalam praktik Disnaker/PHI.
5. Kecukupan satu sub-isu waris adat dan prioritas sub-isu TUN baru
   menurut beban kasus LBH.
6. Ketersediaan BPSK di kabupaten/kota sasaran.

### Uji hold-out independen: batas pendekatan kata kunci

Dua korpus hold-out kasus nyata (masing-masing 26 kasus) mengukur
generalisasi metode ini; rincian dan riwayatnya ada di
[`korpus-holdout.md`](korpus-holdout.md):

- Hold-out v1: v0.1 meraih 10/26. Putaran perbaikan kata kunci
  (stemming sederhana + pembobotan kata generik + kosakata tutur
  warga, PR #24) memakai v1 sebagai data penyesuaian dan meraih
  23/26 pada korpus yang sama — angka penyesuaian, bukan validasi.
- Hold-out v2 (kasus baru, dibekukan sesudah putaran perbaikan):
  12/26 dengan pengklasifikasi putaran perbaikan; **14/26** dengan
  taksonomi v0.2 hasil peninjauan ini. Perbaikan v0.2 tidak disusun
  dari korpus v2, tetapi sebagian tema kata kunci barunya (girik,
  PTSL, BPJS) beririsan dengan wilayah kegagalan v2, jadi 14/26
  dibaca sebagai ukuran generalisasi yang hati-hati, bukan validasi
  bersih.

Kesimpulan kedua putaran sama: langit-langit metode kata kunci
terlihat jelas. Kegagalan dominan adalah kosakata sub-isu baru yang
belum terjangkau dan tumpang tindih antar-bidang yang sah — keduanya
tidak dapat diselesaikan pencocokan frasa. Sesuai aturan hold-out
lab, kata kunci tidak disetel berdasarkan kegagalan v2; pengujian
berikutnya memerlukan korpus hold-out v3. Rekomendasi desain yang
dipertahankan: kata kunci hanya petunjuk awal, **pertanyaan
klarifikasi per bidang adalah penentu** klasifikasi pada intake, dan
langkah otomatis berikutnya adalah pencocokan semantik (embedding)
dengan taksonomi sebagai label, diuji dengan protokol hold-out yang
sama.

### Uji hold-out independen: batas pendekatan kata kunci

Dua korpus hold-out kasus nyata (masing-masing 26 kasus) mengukur
generalisasi metode ini; rincian dan riwayatnya ada di
[`korpus-holdout.md`](korpus-holdout.md):

- Hold-out v1: v0.1 meraih 10/26. Putaran perbaikan kata kunci
  (stemming sederhana + pembobotan kata generik + kosakata tutur
  warga, PR #24) memakai v1 sebagai data penyesuaian dan meraih
  23/26 pada korpus yang sama — angka penyesuaian, bukan validasi.
- Hold-out v2 (kasus baru, dibekukan sesudah putaran perbaikan):
  12/26 dengan pengklasifikasi putaran perbaikan; **14/26** dengan
  taksonomi v0.2 hasil peninjauan ini. Perbaikan v0.2 tidak disusun
  dari korpus v2, tetapi sebagian tema kata kunci barunya (girik,
  PTSL, BPJS) beririsan dengan wilayah kegagalan v2, jadi 14/26
  dibaca sebagai ukuran generalisasi yang hati-hati, bukan validasi
  bersih.

Kesimpulan kedua putaran sama: langit-langit metode kata kunci
terlihat jelas. Kegagalan dominan adalah kosakata sub-isu baru yang
belum terjangkau dan tumpang tindih antar-bidang yang sah — keduanya
tidak dapat diselesaikan pencocokan frasa. Sesuai aturan hold-out
lab, kata kunci tidak disetel berdasarkan kegagalan v2; pengujian
berikutnya memerlukan korpus hold-out v3. Rekomendasi desain yang
dipertahankan: kata kunci hanya petunjuk awal, **pertanyaan
klarifikasi per bidang adalah penentu** klasifikasi pada intake, dan
langkah otomatis berikutnya adalah pencocokan semantik (embedding)
dengan taksonomi sebagai label, diuji dengan protokol hold-out yang
sama.

## Temuan mode KHI

Audit adversarial mode KHI v0.2 mencocokkan kaidah lab dengan bunyi
Pasal 171, 173, 185, 186, 193, 195, 201, dan 209 KHI, Putusan MK
46/PUU-VIII/2010, SEMA 2/1994, SEMA 3/2015, SEMA 3/2023, Fatwa MUI
11/2012, dan yurisprudensi wasiat wajibah. Temuan kritisnya bukan
aritmetika, melainkan cabang hukum yang belum dimodelkan:

1. **Anak luar kawin biner.** Kaidah lama hanya membedakan pewaris
   perempuan/laki-laki. Cabang yang hilang: anak siri yang dapat
   diisbatkan (anak sah), anak siri penerima wasiat wajibah
   (SEMA 3/2023), anak yang hubungan darahnya terbukti
   (MK 46/2010, akibat kewarisannya terbelah), dan anak zina dengan
   jalur wasiat wajibah (Fatwa MUI 11/2012).
2. **Wasiat wajibah terlalu sempit dan saringan ahli waris hilang.**
   Penerima dibatasi teks Pasal 209, padahal yurisprudensi memberi
   wasiat wajibah kepada keluarga beda agama dan SEMA memberi kepada
   keponakan perempuan serta anak siri. Sebaliknya, syarat Pasal
   171 huruf c (beragama Islam) dan penghalang Pasal 173 tidak
   disaring, sehingga anak non-Muslim terhitung ahli waris penuh
   dan anak terhalang tetap dapat digantikan.
3. **Keponakan SEMA 3/2015 tidak ditangani.** Pewaris tanpa anak
   dengan saudara kandung yang meninggal lebih dulu: keponakan
   laki-laki seharusnya ahli waris asabah, keponakan perempuan
   penerima wasiat wajibah.

Temuan sedang: mekanika batas Pasal 185 ayat (2) disajikan lebih
pasti daripada dukungan teksnya (tiga bacaan: pembanding terkecil,
hitung ulang satuan anak perempuan, derajat yang diganti — pada
kasus K02 ketiganya memberi 1/3, 1/2, dan 2/3 untuk stirps); menu
besaran wasiat wajibah tidak berdasar dan penolakan keras kombinasi
di atas sepertiga mengabaikan Pasal 195 ayat (2) dan 201; klaim
"Pasal 176–182 sejalan" terlalu kuat untuk Pasal 177 (SEMA 2/1994)
dan kekosongan besaran kakek/nenek/paman; radd Pasal 193 kuat secara
tekstual tetapi praktik PA terbelah; sitasi harta bersama kurang
tepat dan pemisahannya masih manual.

### Perbaikan v0.3 yang diterapkan

- Anak luar kawin bercabang empat status dengan kasus K11–K14;
  cabang MK 46 ditandai perlu penetapan Pengadilan Agama.
- Saringan Pasal 171 huruf c dan 173: anak/pasangan non-Muslim
  diarahkan ke wasiat wajibah beda agama setara sederajat; anak
  terhalang dikeluarkan dan tidak dapat digantikan (K15–K16).
- Keponakan SEMA 3/2015 dimodelkan (K17).
- Batas Pasal 185 ayat (2) tersedia dalam tiga mekanika
  (`mode_batas185`) dengan kasus pembanding K02/K02b/K02c agar
  validator memilih berdasarkan angka.
- Wasiat wajibah dihitung setara ahli waris sederajat (bukan menu
  tetap), dengan plafon gabungan Pasal 195 ayat (2)/201 dan pilihan
  persetujuan semua ahli waris (K18–K19, K23–K24); bacaan top-up
  ditandai belum terverifikasi.
- Radd Pasal 193 dipertahankan dengan catatan perbedaan putusan;
  R06 (istri saja) ditambah.
- Harta bersama dihitung di wawancara per rumah tangga
  (Pasal 96 ayat (1) dan 190), urutan penyelesaian mengikuti
  Pasal 171 huruf e, hibah Pasal 211 menjadi peringatan.
- Total **66/66 kasus lulus** di suite referensi dan wawancara.

### Sisa untuk praktisi (tidak diputus AI)

1. **KHI-1:** pilihan final mekanika batas Pasal 185 ayat (2) dan
   tujuan redistribusi kelebihannya — teks dan putusan terbelah.
2. **KHI-3:** besaran wasiat wajibah per kasus adalah diskresi
   hakim; usulan setara sederajat perlu dinilai faktor-faktornya.
3. **KHI-4:** apakah MK 46/2010 memberi bagian faraid atau hanya
   hubungan perdata/wasiat wajibah.
4. **KHI-5:** keseragaman praktik radd ke pasangan, termasuk
   pasangan-tunggal.
5. **KHI-2/KHI-6:** konfirmasi jalur asabah bagi cucu laki-laki
   dari anak laki-laki, munasakhah, dan penghitungan hibah
   Pasal 211.

Dengan penyempitan ini, paket validasi praktisi tinggal meminta
keputusan atas hal-hal yang memang hanya dapat dijawab praktik
Pengadilan Agama.
