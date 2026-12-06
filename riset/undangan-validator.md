# Surat Undangan Validator Praktisi — Taksonomi & Mode KHI

Dokumen ini menyiapkan surat undangan final untuk sembilan validator yang
disetujui pengguna pada 5 Desember 2026. Surat dikirim **9 Desember 2026**
lewat kanal resmi institusi masing-masing, sesudah pengguna menyetujui isi
surat ini. Batas tanggapan **22 Desember 2026**; pengingat dikirim
**18 Desember 2026**.

Paket yang dilampirkan: `riset/validasi-praktisi.md` (instrumen skor 1–5,
uji klasifikasi 8 cerita, titik keputusan KHI-1 s.d. KHI-6) dan
`riset/validasi-ai.md` (laporan audit AI yang mendahului paket ini, agar
validator tahu apa yang sudah diperbaiki dan apa yang sengaja tidak diputus
AI). Tautan repo: https://github.com/Sayyidaladam/kesenenlegi dan halaman
lab: https://sayyidaladam.github.io/kesenenlegi.

## Surat induk

> Yogyakarta, 9 Desember 2026
>
> Nomor: 001/KL-VAL/XII/2026
> Lampiran: 2 berkas
> Perihal: Permohonan penilaian pakar atas taksonomi masalah hukum dan mode
> KHI kalkulator faraid Kesenen Legi
>
> Kepada Yth.
> [Nama dan jabatan]
> di tempat
>
> Assalamu'alaikum warahmatullahi wabarakatuh.
>
> Dengan hormat, saya Ahmad Sayyid Al Adam, sarjana hukum Universitas Gadjah
> Mada, sedang mengembangkan **Kesenen Legi**, lab legal tech terbuka yang
> membangun otomasi dokumen hukum berbahasa Indonesia (Docassemble) dan
> menjembatani hukum positif dengan hukum Islam. Lab ini terbuka untuk
> publik dan seluruh hasilnya diterbitkan dengan lisensi terbuka.
>
> Dua keluaran lab saat ini berstatus draf dan memerlukan penilaian
> praktisi sebelum disebut tervalidasi:
>
> 1. **Taksonomi masalah hukum Indonesia** (13 bidang, 59 kategori, 129
>    sub-isu) untuk *issue spotting* pada wawancara intake bantuan hukum.
> 2. **Mode KHI kalkulator faraid**, yang menerapkan Pasal 185, 186, 193,
>    195, 201, dan 209 Kompilasi Hukum Islam beserta saringan Pasal 171
>    huruf c dan 173 di atas kaidah faraid.
>
> Keduanya sudah melewati peninjauan adversarial berbasis AI terhadap teks
> peraturan, SEMA, dan yurisprudensi (laporan terlampir). Peninjauan itu
> memperbaiki kesalahan faktual, tetapi sengaja tidak memutuskan hal-hal
> yang hanya dapat dijawab oleh praktik peradilan dan pendampingan hukum.
> Untuk hal-hal itulah kami memohon penilaian Bapak/Ibu.
>
> Penilaian dilakukan dengan instrumen terlampir: skor 1–5 per butir
> (skor 3 ke bawah kami mohon disertai koreksi tertulis), uji klasifikasi
> delapan cerita warga, dan enam titik keputusan mode KHI yang masing-
> masing dilengkapi contoh berangka. Perkiraan waktu pengisian 60–90
> menit. Tanggapan dapat disampaikan dalam bentuk apa pun yang paling
> mudah bagi Bapak/Ibu — berkas terisi, catatan tertulis, atau diskusi
> daring yang kami catat.
>
> Tanggapan kami harapkan diterima paling lambat **22 Desember 2026**.
> Setiap koreksi akan dijawab dengan perubahan pada taksonomi/kaidah atau
> alasan tertulis, dan nama Bapak/Ibu akan kami cantumkan sebagai
> validator pada halaman lab (kecuali Bapak/Ibu menghendaki sebaliknya).
>
> Atas perhatian dan kesediaan Bapak/Ibu, kami mengucapkan terima kasih.
>
> Wassalamu'alaikum warahmatullahi wabarakatuh.
>
> Hormat kami,
> Ahmad Sayyid Al Adam
> Pengelola Kesenen Legi

## Penyesuaian per validator

| Validator | Kanal pengiriman | Fokus yang diminta | Paragraf penyesuaian |
|---|---|---|---|
| Prof. Dr. H. Amran Suadi, S.H., M.Hum., M.M. | Surat resmi/forum PERADI DPC Jakarta Barat | Mode KHI: wasiat wajibah (KHI-3), anak luar kawin (KHI-4), radd (KHI-5) | Merujuk paparan beliau pada Level Up With DPC Peradi Jakarta Barat Volume 14, 28 November 2025, “Wasiat Wajibah sebagai Instrumen Keadilan dalam Pembagian Harta Warisan” (sumber: peradijakartabarat.or.id). Enam kriteria penerima beliau — anak angkat/orang tua angkat, anak tiri, suami-istri berbeda agama, anak kandung nonmuslim, anak di luar perkawinan, cucu terhalang (ahli waris pengganti) — dipetakan jujur ke mode KHI v0.3: anak angkat/orang tua angkat K05, K23–K24; anak luar kawin K07–K08, K11–K14; anak nonmuslim K15; cucu terhalang Pasal 185 K01–K04, K02b–K02c. Anak tiri dan suami-istri berbeda agama belum termodel sebagai penerima tersendiri dan ditanyakan eksplisit (patut cabang eksplisit? besaran?). Koreksi 6 Desember 2026 menggantikan klaim lama bahwa ketiganya (anak tiri, pasangan beda agama, cucu terhalang) sudah cabang eksplisit K11–K15 — pemetaan itu tidak sesuai isi kasus K11–K15. |
| Dr. H. Yasardin, S.H., M.Hum. | Surat resmi kelembagaan ke Mahkamah Agung/Badilag | Mode KHI: mekanika batas Pasal 185 ayat (2) (KHI-1) dan keseragaman radd (KHI-5) | Memohon pandangan kelembagaan Kamar Agama atas tiga mekanika batas yang disajikan dengan kasus pembanding K02/K02b/K02c, serta praktik radd ke pasangan yang terbelah antar-Pengadilan Agama. |
| Prof. Dr. Euis Nurlaelawati, M.A. | Fakultas Syari'ah dan Hukum UIN Sunan Kalijaga | Bidang KEL/WAR taksonomi dan mode KHI secara keseluruhan | Memohon penilaian dari sisi hukum keluarga Islam dan praktik Pengadilan Agama, termasuk kecukupan satu sub-isu waris adat (WAR-03-01). |
| Dr. Faqihuddin Abdul Kodir | Fahmina Institute/ISIF Cirebon | Bidang KEL (KDRT, kekerasan seksual, nikah beda agama) dan perspektif hukum Islam taksonomi | Memohon penilaian atas pilihan dua jalur KDRT (pidana + perlindungan/perceraian) dan sub-isu kekerasan seksual UU TPKS dari perspektif keadilan gender dalam hukum Islam. |
| Muhamad Isnur, S.H.I., M.H. | YLBHI Jakarta | Taksonomi dari sisi beban kasus LBH: prioritas pintu masuk pinjol/penipuan, sub-isu TUN baru | Memohon penilaian atas prioritas pintu masuk pinjol/penipuan antar KEU–DIG–KON–PID dan prioritas sub-isu bansos, pendidikan, dan imigrasi menurut beban kasus LBH. |
| Ratna Batara Munti | Asosiasi LBH APIK Indonesia | Bidang KEL-05 (KDRT, perlindungan anak & perempuan), PID-01-05 kekerasan seksual, PID-01-06 TPPO | Memohon penilaian atas kelengkapan jalur perlindungan (penetapan perlindungan pengadilan, UPTD PPA) dan sub-isu kekerasan seksual serta TPPO dari pengalaman pendampingan korban. |
| Prof. Dr. Sulistyowati Irianto, M.A. | Fakultas Hukum Universitas Indonesia | Taksonomi dari sisi antropologi hukum: bahasa warga, pluralisme hukum | Memohon penilaian atas kata kunci bahasa sehari-hari warga dan kecukupan sub-isu waris adat serta penyelesaian sengketa di luar pengadilan. |
| Dr. Habib Adjie, S.H., M.Hum. | Universitas Narotama/kantor notaris | Bidang TAN (sertifikat, PPAT), WAR-01-01 jalur SKW non-Muslim, perjanjian perkawinan | Memohon penilaian atas pemilahan forum PTUN vs PN pada sertifikat tumpang tindih dan jalur surat keterangan waris non-Muslim (PN, notaris, BHP, SKW kelurahan). |
| Prof. Dr. Aloysius Uwiyono, S.H., M.H. | Fakultas Hukum Universitas Indonesia | Bidang KER sesudah UU 27/2026: pekerja platform, penahanan ijazah, pekerja migran | Memohon penilaian atas status pekerja platform pasca-UU 27/2026 dan forum sengketa BPJS ketenagakerjaan dari sisi hukum perburuhan. |

Cadangan (belum disetujui, hubungi hanya bila validator utama berhalangan):
Prof. Dr. H. Ahmad Rofiq (UIN Walisongo), hakim/panitera Pengadilan Agama
melalui PTA Yogyakarta, LBH Yogyakarta.

## Checklist pengiriman

- [ ] Pengguna menyetujui isi surat induk dan penyesuaian per validator.
- [ ] Nomor surat dan tanggal disesuaikan saat pengiriman.
- [ ] Lampiran: `riset/validasi-praktisi.md` dan `riset/validasi-ai.md`
      (PDF atau tautan repo).
- [ ] Kirim 9 Desember 2026 lewat kanal resmi institusi; catat tanggal
      kirim pada halaman pelacak Notion "Validasi Praktisi — Taksonomi &
      Mode KHI".
- [ ] Pengingat 18 Desember 2026 bagi yang belum menanggapi.
- [ ] Rekap tanggapan sesudah 22 Desember 2026: butir berskor rata-rata
      ≤3 wajib dijawab perubahan atau alasan tertulis; status baris
      Notion naik Draf → Ditinjau hanya untuk bidang yang lulus.
- [ ] Revisi taksonomi v0.3 dan penegasan kaidah KHI diterbitkan sebagai
      PR yang menautkan masukan validator.
