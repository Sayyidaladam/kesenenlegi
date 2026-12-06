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

Audit mode KHI berjalan bersamaan dengan peninjauan taksonomi;
hasilnya dicatat pada pembaruan dokumen ini dan menjadi masukan
langsung untuk enam titik keputusan KHI-1 s.d. KHI-6 pada paket
validasi praktisi.
