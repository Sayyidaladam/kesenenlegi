# Daftar Periksa Risiko Justice Apps — Gerbang Sebelum Rilis

Quick win dari catatan bacaan UCR (11 Desember 2026), terutama bab risiko dalam Sourdin, Meredith & Li, *Digital Technology and Justice: Justice Apps* (Routledge, 2020), dipadukan dengan prinsip courts as a service (Susskind 2019) dan tata kelola platform (Jacob dkk. 2020). Daftar ini adalah gerbang penilaian dampak: fitur layanan hukum untuk pengguna awam tidak dirilis sebelum setiap butir dijawab dengan bukti, bukan asumsi.

Rujukan: `catatan-bacaan-ucr-legal-tech.md` dan `bibliografi-ucr-legal-tech.bib` di folder yang sama.

## Cara pakai

Untuk tiap fitur/modul, salin tabel ini ke berkas penilaian fitur tersebut, isi kolom bukti, dan tandai statusnya. Butir bertanda **gerbang** adalah syarat rilis: statusnya harus "terpenuhi" sebelum fitur dipakai pengguna nyata.

## 1. Akses dan kesenjangan digital

| Butir | Gerbang | Bukti yang dituntut |
|---|---|---|
| Fitur dapat dipakai di perangkat kelas bawah dan koneksi lambat/putus-putus | gerbang | Hasil uji di perangkat dan jaringan terbatas, bukan hanya di mesin pengembang |
| Bahasa antarmuka adalah Bahasa Indonesia yang dipahami pengguna awam, istilah hukum dijelaskan | gerbang | Uji baca oleh pengguna non-hukum; daftar istilah yang dijelaskan |
| Ada jalur non-digital atau pendampingan manusia untuk pengguna yang tidak bisa memakai aplikasi |  | Petunjuk jalur alternatif yang tampil di dalam aplikasi |
| Biaya bagi pengguna (kuota, cetak, transport lanjutan) dinyatakan di muka |  | Halaman/penjelasan biaya sebelum pengguna memulai |

## 2. Privasi, keamanan, kerahasiaan

| Butir | Gerbang | Bukti yang dituntut |
|---|---|---|
| Data pribadi yang dikumpulkan seminimal mungkin untuk tugas hukumnya | gerbang | Daftar field data beserta alasan tiap field |
| Data pengguna rentan (perkara keluarga, pidana, kekerasan) diperlakukan sebagai rahasia | gerbang | Kebijakan akses: siapa bisa melihat, berapa lama disimpan, cara menghapus |
| Persetujuan pengguna diminta eksplisit sebelum data dikirim/dibagikan | gerbang | Teks persetujuan yang tampil dan titik alurnya |
| Keluaran dokumen tidak membocorkan data pengguna lain atau templat berisi data contoh nyata | gerbang | Pemeriksaan templat dan data contoh sebelum rilis |

## 3. Keadilan prosedural dan dehumanisasi

| Butir | Gerbang | Bukti yang dituntut |
|---|---|---|
| Pengguna tahu ia berhadapan dengan otomasi, bukan manusia/advokat | gerbang | Penanda yang jelas di antarmuka dan di dokumen keluaran |
| Ada kesempatan memeriksa dan mengoreksi isian sebelum dokumen final | gerbang | Langkah tinjauan dalam alur, dengan ringkasan yang mudah dibaca |
| Alasan di balik rekomendasi/triase dapat dijelaskan dengan bahasa awam |  | Penjelasan yang menyertai tiap rekomendasi |
| Jalur keberatan/eskalasi ke manusia tersedia dan dinyatakan | gerbang | Kontak/langkah eskalasi yang tampil |
| Otomasi tidak menutup akses ke bantuan hukum manusia yang sebenarnya tersedia |  | Rujukan ke LBH/posbakum/advokat pada titik yang relevan |

## 4. Akurasi hukum dan tata kelola

| Butir | Gerbang | Bukti yang dituntut |
|---|---|---|
| Dasar hukum tiap templat/klausul tercatat (peraturan, pasal, tanggal berlaku) | gerbang | Metadata klausul: sumber, yurisdiksi, tanggal periksa terakhir |
| Perbedaan hukum positif dan hukum Islam ditandai, tidak dicampur tanpa label | gerbang | Label sumber hukum pada tiap modul/keluaran |
| Dokumen hasil otomasi melewati persetujuan manusia sebelum dipakai untuk perkara nyata | gerbang | Titik persetujuan dalam alur dan siapa yang menyetujui |
| Audit trail: versi templat, isian pengguna, dan keluaran dapat ditelusuri |  | Catatan versi dan log yang tersimpan |
| Ada penanggung jawab bernama untuk kesalahan keluaran | gerbang | Nama peran penanggung jawab dan jalur laporan kesalahan |

## Keputusan rilis

- Semua butir **gerbang** terpenuhi dengan bukti: fitur boleh dirilis terbatas.
- Ada butir gerbang belum terpenuhi: fitur tetap draf/internal, dan kekurangan itu dicatat sebagai pekerjaan berikutnya, bukan ditutup dengan peringatan kecil di antarmuka.
- Penilaian diulang setiap kali templat, dasar hukum, atau alur data berubah.
