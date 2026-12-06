# Korpus Hold-Out Taksonomi: Validasi Independen Kata Kunci

Dokumen ini mencatat pengujian independen pertama atas kata kunci
taksonomi masalah hukum. Berbeda dari korpus pada
`riset/kasus-nyata-pembanding.md` — yang dipakai untuk *memperbaiki*
kata kunci sehingga hasilnya 18/18 adalah hasil penyesuaian — korpus
hold-out ini disusun dari kasus nyata yang **belum pernah dipakai**
untuk menyusun kata kunci, dan kata kunci **tidak diubah** berdasarkan
hasilnya pada putaran ini.

## Metode

- Kata kunci dibekukan pada 5 Desember 2026: berkas
  `taksonomi/taksonomi-masalah-hukum.csv` dengan SHA-256
  `53a815e2f6557178082e5e196a0d83de9a404778df6d08dbc2d934c9b4e15c11`,
  berisi 544 kata kunci.
- Korpus: 26 kasus nyata (dua per bidang), ditulis ulang dan
  dianonimkan dari sumber publik; teks cerita dan sumber tersimpan
  pada `tests/taksonomi/korpus_holdout.json`.
- Pengujian: `tests/taksonomi/uji_holdout.py` mencocokkan frasa kata
  kunci berbatas kata; bidang dengan skor tertinggi adalah prediksi.
- Aturan: kegagalan pada korpus ini dicatat sebagai temuan, bukan
  langsung diperbaiki. Perbaikan kata kunci berdasarkan temuan ini
  memerlukan korpus hold-out baru untuk membuktikan perbaikan.

## Hasil: 10 dari 26 benar (38%)

| ID | Bidang harapan | Prediksi | Keterangan |
|---|---|---|---|
| H01 | Keluarga | Keluarga | Seri dengan TUN (akta kelahiran) |
| H02 | Keluarga | — | Tidak ada kata kunci cocok |
| H03 | Waris | — | "menghibahkan" tidak cocok dengan "hibah" (imbuhan) |
| H04 | Waris | Waris | wasiat; harta peninggalan |
| H05 | Tanah | Tanah | tanah warisan |
| H06 | Tanah | Tanah | batas tanah |
| H07 | Ketenagakerjaan | — | "uang lemburnya" tidak cocok |
| H08 | Ketenagakerjaan | — | "gaji … tidak dibayar" tidak cocok |
| H09 | Konsumen | — | "masih garansi" tidak cocok |
| H10 | Konsumen | — | Tidak ada kata kunci umrah/perjalanan |
| H11 | Usaha | Usaha | pkpu |
| H12 | Usaha | Ketenagakerjaan | Seri KER/USA/PER; "mitra" memenangkan KER |
| H13 | Keuangan | — | "KPR", "melelang" tidak cocok |
| H14 | Keuangan | Keuangan | restrukturisasi kredit |
| H15 | Pidana | — | "motor saya hilang" tidak cocok |
| H16 | Pidana | — | "diambil alih", "menyamar" tidak cocok |
| H17 | Perdata | — | "kecelakaan bus" tidak cocok |
| H18 | Perdata | Perdata | ganti rugi |
| H19 | TUN | TUN | kk; akta kelahiran |
| H20 | TUN | — | "SKPKB", "keberatan" tidak cocok |
| H21 | Lingkungan | Pidana | "tersangka" mengalahkan isyarat karhutla |
| H22 | Lingkungan | Lingkungan | kebakaran lahan; asap kebakaran |
| H23 | Digital/KI | Perdata | "ganti rugi" mengalahkan isyarat hak cipta |
| H24 | Digital/KI | — | "tanpa izin" terlalu umum, tidak cocok |
| H25 | Kesehatan | Kesehatan | kelalaian dokter |
| H26 | Kesehatan | — | "transfusi", "golongan darah" tidak cocok |

## Pola kegagalan

1. **Imbuhan bahasa Indonesia (morfologi).** Pencocokan berbatas kata
   gagal pada bentuk berimbuhan: "menghibahkan" vs "hibah",
   "uang lemburnya" vs "upah lembur", "melelang" vs "lelang".
   Perbaikan memerlukan stemming atau varian imbuhan, bukan sekadar
   menambah frasa.
2. **Kosakata warga berbeda dari kosakata hukum.** Warga berkata
   "gaji tidak dibayar", "motor hilang", "disuruh pulang", "KPR
   macet" — bukan "upah tidak dibayar", "pencurian kendaraan",
   "pemulangan pasien", "kredit macet". Kata kunci harus memuat
   ragam tutur warga, termasuk singkatan (KPR, SKPKB, ISPA).
3. **Kata kunci generik menyesatkan.** "ganti rugi", "tersangka",
   dan "mitra" muncul lintas bidang dan memenangkan bidang yang
   salah ketika isyarat khas bidangnya lemah. Kata generik perlu
   bobot lebih rendah atau konteks pendamping.
4. **Celah sub-isu.** Beberapa pola nyata belum punya kata kunci
   khas: umrah gagal berangkat, akun WhatsApp dibajak, transfusi
   dan golongan darah, keberatan pajak.

## Implikasi

Hasil 38% menunjukkan pencocokan kata kunci saja **tidak cukup**
sebagai mesin issue spotting intake. Ini bukan kegagalan taksonomi
sebagai struktur — bidang dan sub-isu tetap menampung kasus-kasus
ini — melainkan batas metode kata kunci. Konsekuensi desainnya:

- Intake tidak boleh berhenti pada tebakan kata kunci; pertanyaan
  klarifikasi per bidang (kolom Pertanyaan Klarifikasi pada
  taksonomi) adalah penentu, kata kunci hanya petunjuk awal.
- Putaran perbaikan berikutnya: stemming sederhana bahasa
  Indonesia, kosakata tutur warga, dan pembobotan kata generik —
  lalu diuji pada korpus hold-out **baru**, bukan korpus ini.
- Validasi praktisi tetap berjalan terpisah; angka hold-out ini
  adalah garis dasar jujur sebelum perbaikan, bukan klaim mutu.

Korpus ini bersifat bahan riset; ringkasan kasus dianonimkan dan
bukan nasihat hukum.
