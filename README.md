# Lab Legal Tech

Laboratorium legal tech terbuka milik [Ahmad Sayyid Al Adam](https://github.com/Sayyidaladam) — sarjana hukum (UGM), peneliti hukum Islam dan etika AI. Lab ini adalah jalur legal tech yang ia jaga aktif di samping lab studinya yang lain ([Lab Geometri Al-Qur'an](https://sayyidaladam.github.io/geometryqu/), [nazm-corpus](https://github.com/Sayyidaladam/nazm-corpus), [Ukhuwwah Dzakaiyyah](https://sayyidaladam.github.io/Ahmad-Sayyid-AI-Adam/)).

Berbeda dari repo kursus yang ia fork sebagai bahan belajar ([codingthelaw](https://github.com/Sayyidaladam/codingthelaw), [legal-tech-class](https://github.com/Sayyidaladam/legal-tech-class)), repo ini berisi **karya orisinal**: perangkat, data, dan riset legal tech yang dibangun dari nol untuk konteks Indonesia.

Halaman publik lab ini bernama **Kesenen Legi** — *seni menyikapi hukum*: penjelajah modul, peta celah, glosarium, dan lapis status kejujuran dalam satu halaman berbahasa Indonesia, mengikuti pola [geometryqu](https://sayyidaladam.github.io/geometryqu/). Sumbernya ada di [`docs/index.html`](docs/index.html) dan tayang di [sayyidaladam.github.io/kesenenlegi](https://sayyidaladam.github.io/kesenenlegi/). Repo ini berganti nama dari `legal-tech-lab` menjadi `kesenenlegi` pada 5 Desember 2026 agar alamat publiknya sama dengan nama labnya; tautan lama diarahkan otomatis oleh GitHub.

## Kebaruan (novelty)

Peta lengkapnya ada di [`riset/peta-lab-legal-tech.md`](riset/peta-lab-legal-tech.md). Ringkasnya, lab-lab legal tech akademik yang mapan — Suffolk LIT Lab, Stanford Legal Design Lab, Harvard A2J Lab, Helsinki Legal Tech Lab — bekerja untuk yurisdiksi dan bahasa mereka sendiri, sedangkan pusat kajian legal tech di Indonesia (CTRL FH UGM, Lexin UI, Lab Telematika FH UNEJ) berbentuk pusat kajian kelembagaan, bukan lab terbuka yang membangun perangkat. Lab ini mengisi celah di pertemuan tiga hal yang belum digarap bersama:

1. **Terbuka dan dibangun di publik** — semua perangkat, data, dan catatan riset hidup di repo ini dengan lisensi terbuka, mengikuti pola lab-lab lain milik penulis.
2. **Otomasi dokumen berbahasa Indonesia** — wawancara terpandu (Docassemble) untuk intake bantuan hukum dan surat kuasa dalam Bahasa Indonesia; padanan terbuka dari Document Assembly Line Suffolk, tetapi untuk praktik hukum Indonesia.
3. **Jembatan hukum positif × hukum Islam** — peta jalan modul dokumen dan kalkulasi hukum Islam (wasiat, waris/farā'iḍ) di samping dokumen hukum positif: persinggungan yang menjadi keahlian penulis dan tidak disentuh lab legal tech arus utama.

## Isi repo

| Folder | Isi |
|---|---|
| `riset/` | Peta lab legal tech dunia & Indonesia, dan analisis celah yang menjadi dasar lab ini |
| `docassemble/` | Wawancara terpandu Docassemble berbahasa Indonesia (v0.1: intake bantuan hukum; surat kuasa khusus untuk pemberi kuasa perorangan & badan hukum; kalkulator waris faraid) |
| `tests/faraid/` | Implementasi referensi faraid, 103 kasus uji (termasuk mode KHI v0.3, radd, saudara seayah, paman, dan anak laki-laki paman), dan uji wawancara kalkulator faraid |
| `docs/faraid/` | Spesifikasi kaidah kalkulator faraid (furud, hijab, asabah, aul, radd) dan jembatan KHI |
| `glosarium/` | Glosarium istilah legal tech Indonesia–Inggris (CSV, dapat dipakai ulang sebagai data) |
| `taksonomi/` | Taksonomi masalah hukum Indonesia untuk *issue spotting* (CSV 3 tingkat: bidang, kategori, sub-isu berkode stabil) |
| `otak/` | Korpus pengetahuan (*second brain*) kajian celah: peraturan, pasal, putusan, dan konsep terstruktur yang dirujuk register temuan di `kajian-celah/` |
| `kajian-celah/` | Program kajian celah peraturan & uji materiil: register temuan terverifikasi pasal demi pasal dan dossier usulan gugatan MK/MA |
| `scripts/` | Pemeriksa berkas yang dijalankan CI pada setiap push |
| `docs/` | Halaman lab publik **Kesenen Legi** (GitHub Pages): penjelajah modul, peta celah, glosarium, status kejujuran |

## Peta jalan

- [x] v0.1 — repo berdiri: peta riset, wawancara intake bantuan hukum, glosarium awal, CI
- [ ] Uji wawancara Docassemble di server dan perbaiki dari hasil uji
- [x] Modul surat kuasa khusus (pemberi kuasa perorangan & badan hukum) — draf v0.1, belum diuji di server
- [x] Kalkulator waris farā'iḍ (golongan ahli waris → porsi) sebagai wawancara terpandu — draf v0.1 dengan 103 kasus uji lulus lokal (termasuk mode muqasamah Syafi'i, mode KHI v0.3 Pasal 171/173/185/186/193/195/201/209 sesudah peninjauan AI putaran 1, dan radd Pasal 193), belum diuji di server
- [x] Taksonomi masalah hukum Indonesia untuk *issue spotting* (terinspirasi LIST Stanford, dibangun dari kategori perkara Indonesia) — draf v0.2: 13 bidang, 59 kategori, 129 sub-isu; ditinjau AI putaran 1 (49/49 uji spotting), belum divalidasi praktisi
- [x] Halaman lab publik **Kesenen Legi** (GitHub Pages) mengikuti pola geometryqu — tayang di [sayyidaladam.github.io/kesenenlegi](https://sayyidaladam.github.io/kesenenlegi/) dengan latar karung goni khas almamater UGM

## Status kejujuran

Wawancara Docassemble v0.1 (intake bantuan hukum, surat kuasa khusus, dan kalkulator waris faraid) adalah **draf yang belum diuji di server Docassemble** — struktur mengikuti dokumentasi resmi Docassemble dan lulus pemeriksaan struktural lokal (kalkulator faraid juga lulus 103 kasus uji terhadap implementasi referensinya), tetapi belum dijalankan di server. Status ini akan diperbarui begitu pengujian server dilakukan; tidak ada klaim fungsi sebelum itu. Halaman Kesenen Legi sudah tayang dan menampilkan label status yang sama; isinya bersifat edukasi, bukan nasihat hukum.

## Catatan bacaan & riset UCR

- [Catatan bacaan UCR — klaster legal tech](riset/catatan-bacaan-ucr-legal-tech.md) — Susskind, Jacob dkk. (ed.), Sourdin dkk.; relevansinya ke lab ini.
- [Bibliografi UCR — klaster legal tech](riset/bibliografi-ucr-legal-tech.bib) — BibTeX 3 entri.
- [Daftar periksa risiko justice apps](riset/daftar-periksa-risiko-justice-apps.md) — gerbang penilaian dampak sebelum fitur dirilis.

## Lisensi

Lisensi ganda: **kode di bawah MIT**, **konten & data di bawah CC BY 4.0** — lihat berkas `LICENSE`. Materi pihak ketiga (bila kelak ada) tetap pada ketentuan masing-masing.

## Pemeriksaan lokal

Jalankan pemeriksa berkas yang sama dengan CI:

```bash
pip install pyyaml
python3 scripts/check_files.py
```

Pemeriksa memvalidasi berkas wajib, LICENSE, glosarium CSV, tautan relatif,
dan struktur wawancara Docassemble. Tanpa PyYAML, pemeriksaan YAML mendalam
dilewati dengan peringatan.

© 2026 Ahmad Sayyid Al Adam
