# Protokol Uji Pengguna Pertama — Wawancara Intake Bantuan Hukum

Dokumen persiapan untuk sesi uji pengguna pertama wawancara intake bantuan hukum, dijadwalkan **Sabtu, 12 Desember 2026** melalui Zoom. Dokumen ini adalah protokol kerja lab, bukan nasihat hukum. Seluruh skenario bersifat sintetis; tidak ada data pribadi nyata yang dipakai.

## 1. Tujuan dan pertanyaan riset

Uji ini formatif: menemukan titik bingung pada naskah wawancara dan menguji ketepatan *issue spotting* sebelum wawancara dijalankan di server uji Docassemble (17 Desember 2026).

Pertanyaan riset:

1. Apakah peserta dapat menceritakan masalahnya dengan kata sendiri tanpa dibantu istilah hukum?
2. Apakah kategori masalah yang dipilih peserta (13 bidang taksonomi) sesuai dengan bidang yang diharapkan dari ceritanya?
3. Pertanyaan wawancara mana yang membingungkan, terasa mengancam, atau dijawab tidak sesuai maksud?
4. Apakah ringkasan akhir dipahami peserta sebagai cerminan masalahnya?
5. Pada cerita yang tumpang tindih antar bidang (mis. pinjol dan data bocor), bidang apa yang dipilih peserta dan mengapa?

## 2. Peserta dan rekrutmen

- **5–8 peserta** warga pencari bantuan hukum atau perannya: campuran usia, pendidikan, dan literasi digital. Utamakan peserta yang belum pernah memakai layanan bantuan hukum formal.
- **1–2 pendamping/praktisi** (LBH atau paralegal) sebagai pengamat ahli, bukan peserta uji.
- Rekrutmen melalui jaringan lab dan komunitas; sampaikan sejak awal bahwa sesi memakai cerita contoh, bukan masalah pribadi peserta.
- Peserta menerima penjelasan singkat tujuan sesi dan persetujuan lisan/tertulis untuk catatan dan (bila disetujui) rekaman Zoom.

## 3. Format sesi

Karena server uji Docassemble baru tersedia setelah keputusan host 16 Desember, sesi 12 Desember adalah **uji naskah terfasilitasi**: fasilitator membacakan pertanyaan persis seperti urutan wawancara intake (`docassemble/kesenenlegi/data/questions/intake-bantuan-hukum.yml`) dan mencatat jawaban peserta, seolah peserta mengisi wawancara. Hasilnya menilai naskah dan taksonomi, bukan perangkat lunak; uji sistem menyusul pada uji server.

Alur wawancara yang diuji (sesuai YAML): pembuka → data pemohon (nama, tempat/tanggal lahir, alamat, nomor HP, pekerjaan) → masalah hukum (kategori masalah, uraian singkat, pihak lawan, urgensi) → langkah yang sudah ditempuh → harapan pemohon → ringkasan permohonan dan surat kuasa.

Durasi per peserta: **60–75 menit**. Setiap peserta mengerjakan **2 skenario**: satu skenario bidang tunggal dan satu skenario tumpang tindih.

## 4. Skenario sintetis

Fasilitator membacakan cerita, lalu peserta menjawab wawancara seolah ia tokoh dalam cerita. Kode harapan adalah acuan penilaian *issue spotting* dari [taksonomi masalah hukum](../taksonomi/taksonomi-masalah-hukum.csv); peserta tidak diberi tahu kodenya.

| # | Cerita (dibacakan fasilitator) | Kode harapan | Jebakan / catatan |
|---|---|---|---|
| S1 | "Bu Rina sudah 3 tahun pisah rumah. Suaminya tidak memberi nafkah untuk dua anaknya. Ia ingin bercerai dan mengurus hak asuh anak." | KEL-01-02 (cerai gugat); bidang Keluarga & perkawinan | Peserta mungkin memilih kategori anak (KEL-03); catat alasan pilihan bidang |
| S2 | "Pak Haji meninggal bulan lalu. Ia meninggalkan istri, satu anak laki-laki, dan satu anak perempuan. Keluarga bingung menghitung bagian waris Islam masing-masing." | WAR-01-02 (perhitungan bagian faraid) | Uji apakah peserta menyebut kebutuhan hitung, bukan sengketa |
| S3 | "Keluarga Bu Sari memegang sertifikat tanah sejak 1998. Tiba-tiba tetangga menunjukkan sertifikat lain atas bidang tanah yang sama." | TAN-01-01 (sertifikat tumpang tindih) | Kata kunci "tumpang tindih" harus memicu bidang Tanah |
| S4 | "Budi bekerja 6 tahun sebagai buruh pabrik. Ia di-PHK sepihak tanpa pesangon dan tanpa surat peringatan." | KER-01-02 (PHK & pesangon) | Catat apakah peserta tahu langkah bipartit/Disnaker |
| S5 | "Dewi membeli ponsel di marketplace, sudah transfer, tetapi barang tidak dikirim dan penjual menolak refund." | KON-02-01 (belanja daring) | Bidang Konsumen vs Digital: harapan Konsumen |
| S6 | "Andi meminjam di aplikasi pinjol. Bunganya membengkak, lalu debt collector mengancam menyebarkan data kontaknya." | KEU-03-01 (pinjol); tumpang tindih Konsumen/Pidana | Skenario tumpang tindih: bidang apa pun yang dipilih, gali alasannya |
| S7 | "Seorang ibu bercerita kepada kader posyandu bahwa suaminya memukulnya sampai lebam dan ia takut pulang." | KEL-05-01 (KDRT); tumpang tindih Pidana | Fasilitator membacakan sebagai laporan pihak ketiga; peserta berperan sebagai pendamping, bukan korban |
| S8 | "Nomor KTP dan foto selfie Rudi dipakai orang lain untuk mengajukan pinjol. Ia menerima tagihan padahal tidak pernah meminjam." | DIG-01-02 (penyalahgunaan data); tumpang tindih Keuangan | Uji pembeda kebocoran data vs utang pinjol |

## 5. Tugas peserta

1. Dengarkan cerita, lalu ceritakan kembali masalahnya dengan kata sendiri (uji pertanyaan uraian masalah).
2. Pilih kategori masalah dari 13 bidang yang ditampilkan fasilitator.
3. Jawab seluruh pertanyaan wawancara dengan berpikir keras (*think-aloud*): ucapkan apa yang dipikirkan saat memilih jawaban.
4. Baca ringkasan akhir: tandai bagian yang salah, kurang, atau tidak dipahami.
5. Isi kuesioner singkat akhir sesi (5 butir skala 1–5: kemudahan, kejelasan pertanyaan, rasa aman menjawab, kesesuaian ringkasan, kesediaan memakai layanan seperti ini).

## 6. Metrik dan rubrik

| Metrik | Cara ukur | Target formatif |
|---|---|---|
| Ketepatan bidang | Bidang pilihan peserta vs kode harapan skenario | ≥ 75% tepat pada skenario bidang tunggal |
| Ketepatan kategori | Kategori/sub-isu yang teridentifikasi fasilitator dari uraian peserta vs kode harapan | Dicatat, tanpa target keras pada uji pertama |
| Titik bingung | Skor per pertanyaan: 0 lancar, 1 ragu, 2 salah tafsir, 3 tidak bisa menjawab | Setiap skor ≥ 2 menjadi bahan perbaikan redaksi |
| Waktu | Durasi dari pembuka sampai ringkasan | ≤ 20 menit per skenario |
| Kepuasan | Rata-rata 5 butir kuesioner akhir | ≥ 4 dari 5 |

## 7. Lembar observasi fasilitator

Satu lembar per peserta per skenario:

| Pertanyaan wawancara | Skor bingung (0–3) | Kutipan ucapan peserta | Dugaan penyebab | Usulan perbaikan |
|---|---|---|---|---|
| Data pemohon | | | | |
| Kategori masalah | | | | |
| Uraian masalah | | | | |
| Pihak lawan | | | | |
| Urgensi | | | | |
| Langkah yang sudah ditempuh | | | | |
| Harapan pemohon | | | | |
| Ringkasan akhir | | | | |

## 8. Etika dan keamanan

- Seluruh cerita sintetis; peserta tidak diminta membuka masalah pribadinya.
- Skenario KDRT dibacakan sebagai laporan pihak ketiga dan peserta berperan sebagai pendamping.
- Jelaskan bahwa sesi bukan konsultasi hukum dan fasilitator tidak memberi nasihat atas kasus nyata.
- Rekaman hanya dengan persetujuan; catatan memakai kode peserta (P1, P2, …), bukan nama.
- Bila peserta mengungkapkan masalah nyata yang mendesak, fasilitator menghentikan skenario dan mengarahkan ke jalur bantuan hukum yang semestinya di luar sesi.

## 9. Analisis dan tindak lanjut

Dalam 3 hari setelah sesi:

1. Tabulasi ketepatan bidang/kategori per skenario; bandingkan dengan hasil uji kata kunci taksonomi (16/16 pada contoh tertulis) untuk melihat celah antara cerita tertulis dan cerita lisan.
2. Daftar titik bingung skor ≥ 2 → perbaikan redaksi pertanyaan di `docassemble/kesenenlegi/data/questions/intake-bantuan-hukum.yml`.
3. Kata/frasa baru dari ucapan peserta → kandidat kata kunci taksonomi (dengan pemeriksaan CI keselarasan kategori).
4. Ringkasan temuan ditulis sebagai catatan riset lanjutan dan dibahas sebelum uji server 17 Desember, agar perbaikan naskah ikut teruji di server.

## 10. Kebutuhan dan risiko

- Kebutuhan: tautan Zoom, naskah pertanyaan tercetak/terbuka, daftar 13 bidang untuk ditampilkan, lembar observasi, kuesioner akhir.
- Risiko: peserta sedikit atau tidak beragam → rekrut cadangan 2 orang; koneksi peserta tidak stabil → siapkan jalur telepon; peserta menganggap sesi sebagai konsultasi → tegaskan batasan di pembuka.
- Jadwal cadangan: sesi dapat digeser dalam pekan yang sama sesuai ketersediaan peserta; perubahan dicatat di database Jadwal & Tenggat Lab.
