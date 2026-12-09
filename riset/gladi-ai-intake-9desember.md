# Gladi Simulasi AI Intake — 9 Desember 2026

Gladi simulasi AI ini menggantikan sesi uji pengguna manusia 12 Desember 2026 atas keputusan pengguna 8 Desember 2026, sesudah pemeriksaan penyaringan mencatat 0 balasan minat peserta. Enam persona warga simulasi menjalankan 12 run persona-skenario atas kedelapan skenario protokol `riset/uji-pengguna-intake.md` melalui alur wawancara intake v0.2, termasuk 11 pertanyaan klarifikasi dan fungsi `pemilah_klarifikasi`.

> Gladi AI bukan pengganti uji pengguna manusia: persona dan reaksi adalah simulasi, sehingga temuan di sini membersihkan cacat alur dan redaksi yang kasar, tetapi tidak membuktikan warga sungguhan akan bereaksi sama. Label wawancara tetap "belum diuji di server" dan taksonomi tetap "belum divalidasi praktisi". Uji pengguna manusia tetap dianjurkan sebelum uji server.

## Hasil gladi

- Bidang tepat 9/12 run; skenario bidang tunggal (S1–S5) 6/7 (86%, di atas target formatif protokol ≥75%).
- Tugas selesai 11/12 run. Satu-satunya kegagalan: pinjol yang dipilih dari bidang Pidana tidak ditanya klarifikasi pinjol, sehingga pemilah kosong dan ringkasan tidak mengarahkan apa pun.
- Ketepatan pemilah v0.2: tepat 6/12, parsial 3/12, celah pemilah kosong 3/12 (Waris, PHK, pinjol dari bidang Pidana).
- 23 titik bingung tercatat: menghalangi 4, mengganggu 11, kecil 8. Langkah Kategori masalah menanggung 9 observasi (3 menghalangi) — masalah utama adalah pemilah, bukan isian data.

Empat titik menghalangi:

1. Klarifikasi pinjol tidak terjangkau dari bidang Pidana (pemilah kosong).
2. Pendamping bingung nama siapa yang diisi sebagai pemohon.
3. Pilihan jenis utang tidak memuat "saya tidak pernah mengajukan pinjaman ini".
4. Pilihan pemilah sertifikat terlalu yuridis; dua persona memilih berlawanan pada cerita yang sama.

Titik mengganggu berulang: pilihan tujuan keluarga tidak memuat hak asuh anak (2 persona).

## Perbaikan yang diterapkan

1. Isian pemohon: pilihan mengisi untuk diri sendiri / orang lain yang didampingi, penuntun nama siapa yang diisi, dan isian nama pendamping opsional yang tampil di ringkasan.
2. Glosa domisili (alamat tempat tinggal saat ini), contoh format tempat-tanggal lahir, pertanyaan penuntun uraian masalah (sejak kapan, siapa terlibat, bukti apa), dan petunjuk pihak lawan (kosongkan bila tidak ada; nama toko/akun penjual cukup; anggota keluarga pada waris bukan pihak lawan).
3. Pilihan urgensi "Keselamatan saya / keluarga terancam".
4. Klarifikasi identitas, jenis utang, dan penagihan kini ditanyakan juga pada bidang Pidana, sehingga pemilah pinjol tidak lagi kosong dari jalur itu.
5. Pilihan jenis utang "Saya tidak pernah mengajukan pinjaman ini" dipetakan ke DIG-01-02 (penyalahgunaan identitas), dengan deduplikasi hasil pemilah.
6. Pilihan tujuan keluarga: hak asuh anak (KEL-03-01) dan gabungan perceraian, nafkah, dan hak asuh anak.
7. Contoh bahasa sederhana pada pilihan pemilah sertifikat TAN-01-01. Kaidah forumnya tidak diubah — pembatalan sertifikat sebagai KTUN ke PTUN, sengketa hak ke Pengadilan Negeri, koreksi administratif ke BPN — karena pemilah forum sertifikat tumpang tindih tetap keputusan yang menunggu validasi praktisi.
8. Klarifikasi baru waris (hitung faraid WAR-01-02, penetapan ahli waris WAR-01-01, sengketa WAR-01-03, wasiat WAR-04-01) dan PHK (PHK sepihak KER-01-01, pesangon KER-01-02).
9. Pilihan langkah pengaduan ke dinas/instansi pemerintah dan glosa somasi; pilihan harapan penjelasan hak dan pilihan langkah; penjelasan "Forum awal" pada ringkasan hasil.
10. Kata kunci tutur warga untuk KER-01-01, KON-04-01, dan KEL-03-02 pada taksonomi (kode stabil, keselarasan 13 bidang dengan kategori intake dijaga pemeriksa).

## Pembacaan hasil sesudah perbaikan

Sesudah perbaikan, 12 run yang sama menghasilkan kode harapan 12/12. Angka ini adalah data penyesuaian dari run yang sama yang menemukan titik bingungnya, bukan validasi independen: ia membuktikan perbaikan menutup celah yang ditemukan gladi, bukan bahwa warga sungguhan akan berhasil. Kategori hasil klarifikasi tetap alat bantu pencatatan untuk pemberi bantuan hukum, bukan penetapan final, dan tidak ditetapkan diam-diam.
