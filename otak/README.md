# Otak — Korpus Pengetahuan Kesenen Legi (Second Brain)

Folder ini adalah lapisan korpus (*second brain*) di bawah program
kajian celah peraturan. Programnya sendiri — alur tujuh tahap,
tipologi celah C1–C8, register temuan, dan templat dossier — ada di
[`riset/program-kajian-celah-uji-materiil.md`](../riset/program-kajian-celah-uji-materiil.md)
dan [`kajian-celah/`](../kajian-celah/README.md). Folder ini tidak
menduplikasi register itu; ia menyediakan bahan terstruktur yang
dirujuk register: peraturan, pasal, putusan, dan konsep.

Urutan pilot yang disetujui pengguna (6 Desember 2026):
**Waris/KHI → Pinjol → Ketenagakerjaan**. Isi folder ini adalah
korpus Pilot 1 Waris/KHI, Pilot 2 Pinjol, dan Pilot 3
Ketenagakerjaan, diekstrak dari peta korpus
[`kajian-celah/pilot-waris-khi.md`](../kajian-celah/pilot-waris-khi.md),
[`kajian-celah/pilot-keuangan-pinjol.md`](../kajian-celah/pilot-keuangan-pinjol.md),
dan [`kajian-celah/pilot-ketenagakerjaan.md`](../kajian-celah/pilot-ketenagakerjaan.md)
yang sudah terverifikasi. Pilot berikutnya menambah baris ke CSV
yang sama sesudah temuannya ter-merge, bukan membuat folder korpus
baru.

## Isi

| Berkas | Isi | Kunci |
|---|---|---|
| `peraturan.csv` | Satu baris per peraturan: jenis, hierarki, status, induk delegasi, bidang taksonomi, sumber resmi, tanggal cek | `id_peraturan` |
| `pasal.csv` | Satu baris per pasal kunci: ringkasan norma, jenis norma, frasa kunci, temuan terkait | `id_pasal` |
| `putusan.csv` | Satu baris per putusan/SEMA: amar ringkas, pasal yang ditafsir, nilai preseden | `id_putusan` |
| `konsep/*.md` | Catatan konsep/kaidah dengan wikilink ke kode taksonomi, pasal, dan temuan | slug berkas |

## Pencarian semantik

[`pencarian_semantik.py`](pencarian_semantik.py) memperluas indeks
semantik taksonomi ke korpus ini: setiap baris peraturan, pasal,
putusan, dan catatan konsep menjadi satu dokumen yang di-embedding
lokal (fastembed/ONNX, tanpa API eksternal). Kueri berupa cerita
warga atau hipotesis celah menghasilkan peringkat dokumen beserta
kode temuan register yang tertaut:

```bash
python3 otak/pencarian_semantik.py "pengemudi ojol disebut mitra padahal algoritma mengatur order"
python3 tests/otak/test_pencarian_semantik.py
```

Ini alat bantu deteksi, bukan penetapan otomatis: pada hold-out v3
pencocok semantik taksonomi mencapai tepat-1 13/26 (50%) dan bidang
benar dalam tiga teratas 21/26 (81%). Peringkat hasil wajib
diverifikasi terhadap teks resmi sebelum dipakai menyusun temuan.

## Cermin Notion

Korpus ini dicerminkan ke Notion (keputusan D3, dibuat 6 Desember
2026 sesudah korpus tiga pilot stabil) di bawah halaman induk
Legal-Tech-Lab:

- [Peraturan Korpus Kesenen Legi](https://app.notion.com/p/42e8d499986d81dab376fb175ae8217d) — 22 peraturan, berelasi ke bidang Taksonomi.
- [Putusan Korpus Kesenen Legi](https://app.notion.com/p/42e8d499986d81d59101ff5523b108b6) — 5 putusan/SEMA.
- [Register Temuan Celah Kesenen Legi](https://app.notion.com/p/42e8d499986d811d9db2f3e07081530b) — 27 temuan dengan tangga status.

Repo ini adalah sumber kebenaran; cermin Notion untuk penelusuran
visual dan disinkronkan manual setiap ingest korpus baru; sinkronisasi terakhir 9 Desember 2026 (Peraturan 22, Putusan 5, Register 27; ingest balik 3 peraturan dan 2 putusan dari cermin ke repo lewat branch fitur/ingest-cermin-pasal8).

## Aturan penautan (dijaga pemeriksa CI)

- Setiap `id_pasal` menunjuk `id_peraturan` yang ada; setiap pasal
  yang ditafsir putusan ada di `pasal.csv`.
- Setiap baris peraturan, pasal, dan putusan membawa `sumber_url`
  resmi (JDIH, peraturan.bpk.go.id, laman pengadilan/MK) dan
  peraturan membawa `tanggal_cek`. Ringkasan norma tidak
  menggantikan teks resmi; kutipan verbatim penuh hanya untuk pasal
  inti dossier dengan atribusi.
- Wikilink `[[KODE]]` di `konsep/` harus menunjuk kode taksonomi,
  `id_pasal`, atau `kode_temuan` yang ada.
- Register temuan tetap tunggal di
  [`kajian-celah/temuan-celah.csv`](../kajian-celah/temuan-celah.csv).
  Pemeriksa menjaga kosakatanya: `jenis_celah` hanya C1–C8,
  `jalur` hanya MK/MA/harmonisasi, `kekuatan_bukti` 1–5, dan
  `status` hanya nilai tangga berikut.

## Tangga status temuan

`kandidat` → `temuan terverifikasi` → `dossier selesai` →
`siap tinjau` → `keputusan pengguna`; cabang `gugur` (gugur pada
verifikasi adversarial) tetap tercatat; sesudah pengajuan:
`berperkara` → `diputus`.
Kenaikan status mensyaratkan bukti tahap alur program yang
bersangkutan (deteksi, verifikasi adversarial, penilaian
*standing*), bukan sekadar berlalunya waktu. Dua nilai pertama yang
sudah dipakai Pilot 1 (`temuan terverifikasi`, `dossier selesai`)
adalah bagian tangga ini.

## Cara menambah korpus pilot berikutnya

1. Sesudah pilot ter-merge, tambahkan peraturannya ke
   `peraturan.csv` (sumber resmi + tanggal cek hari itu).
2. Tambahkan pasal objek dan pasal pembanding temuannya ke
   `pasal.csv`, dengan `kode_temuan_terkait` terisi.
3. Tambahkan putusan/SEMA yang benar-benar dipakai ke
   `putusan.csv`; jangan mengarang tautan — bila salinan resmi
   belum ditemukan, tulis rujukan sekunder resmi apa adanya di
   kolom `catatan`.
4. Tulis catatan konsep untuk kaidah yang dipakai berulang, lalu
   jalankan `python3 scripts/check_files.py`.

## Batas kejujuran

Korpus ini adalah bahan kajian akademik, bukan nasihat hukum.
Temuan berstatus `kandidat` adalah hipotesis; hanya temuan
`temuan terverifikasi` ke atas yang boleh ditampilkan sebagai celah
terverifikasi, dan pengajuan gugatan tetap memerlukan pemohon
ber-*standing* atas keputusan pengguna. Cermin Notion korpus ini
menyusul sesudah korpus pilot stabil; repo adalah sumber
kebenarannya.
