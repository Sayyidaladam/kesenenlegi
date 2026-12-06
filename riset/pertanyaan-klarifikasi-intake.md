# Pertanyaan Klarifikasi Wawancara Intake

Dokumen ini merancang cabang pertanyaan klarifikasi pada wawancara intake
bantuan hukum (`docassemble/kesenenlegi/data/questions/intake-bantuan-hukum.yml`,
versi 0.2). Klarifikasi diajukan sesudah pemohon memilih kategori masalah
(13 bidang taksonomi v0.2 + Lainnya) dan sebelum pencatatan langkah yang
sudah ditempuh. Hasilnya ditampilkan pada ringkasan akhir sebagai kode
sub-isu taksonomi beserta forum awalnya, dan diringkas pada draf surat
kuasa terlampir.

## Mengapa klarifikasi, bukan klasifikasi otomatis

Bukti dari pengujian lab sendiri:

- Uji hold-out independen atas kasus nyata menunjukkan pencocokan kata
  kunci saja tidak cukup: hold-out v3 menghasilkan kata kunci 3/26,
  hibrida semantik tepat-1 13/26 (50%), bidang benar dalam tiga teratas
  21/26 (81%), dan 17/26 kasus memicu klarifikasi wajib
  (`riset/korpus-holdout.md`, `riset/pencocokan-semantik.md`).
- Audit adversarial AI atas taksonomi v0.1 menemukan kegagalan persis pada
  tumpang tindih antar-bidang: "suami menikah siri" salah rute, "BPJS"
  polos tidak cocok ke mana pun, penipuan dan pinjol berebut pintu masuk
  (`riset/validasi-ai.md`).
- Kesimpulan yang dipertahankan lab: tepat-1 50% belum cukup untuk
  klasifikasi otonom. Pertanyaan klarifikasi dan pilihan pemohon adalah
  penentu; kategori tidak ditetapkan diam-diam.

Karena itu klarifikasi di wawancara ini berbentuk pertanyaan pemilah yang
jawabannya terlihat dan dapat dikoreksi pemohon, bukan skor tersembunyi.
Hasilnya adalah alat bantu pencatatan untuk pemberi bantuan hukum —
penilaian akhir tetap pada pemberi bantuan hukum yang membaca uraian
masalah secara utuh.

## Pemilah yang diterapkan

| Bidang pemicu | Pertanyaan pemilah | Hasil (kode sub-isu → forum awal) |
|---|---|---|
| Keuangan & perbankan; Digital; Konsumen | Identitas/KTP dipakai orang lain? | Ya → **DIG-01-02** Penyalahgunaan data & doxing → Kepolisian / Pengadilan Negeri (didahulukan) |
| Keuangan & perbankan; Konsumen | Jenis utang? | Pinjol → **KEU-03-01** → OJK / Satgas PASTI / Kepolisian; paylater → **KEU-03-02** → OJK / LAPS SJK / Kepolisian |
| Keuangan & perbankan; Konsumen | Cara penagihan? | Mengintimidasi → **KON-04-01** Penagihan utang konsumen → LAPS SJK / Kepolisian / Pengadilan Negeri |
| Digital | Data pribadi bocor/disebarluaskan? | Ya → **DIG-01-01** Kebocoran data pribadi → Kementerian Komunikasi dan Digital (pengawasan transisi) / Kepolisian / Pengadilan Negeri |
| Konsumen; Pidana; Digital | Bagaimana penipuannya? | Platform → **KON-02-01** → BPSK / platform / PN; toko daring langsung → **KON-02-02** → Kepolisian / BPSK; tatap muka → **PID-01-03** → Kepolisian / PN; akun diambil alih/phishing → **DIG-02-01** → Kepolisian / PN |
| Keluarga & perkawinan | Menyangkut KDRT? Jalur apa saja? | **KEL-05-01** → Kepolisian / PN / Pengadilan Agama (penetapan perlindungan) / UPTD PPA; jalur pidana dan perlindungan/perceraian ditampilkan sekaligus, pemohon memilih |
| Keluarga & perkawinan | Tujuan utama? | Perceraian → **KEL-01-01 / KEL-01-02**; nafkah istri → **KEL-04-02**; nafkah anak → **KEL-03-02**; keduanya → jalur gabungan (forum: Pengadilan Agama bagi Muslim / Pengadilan Negeri) |
| Tanah & properti | Masalah sertifikat yang mana? | **TAN-01-01** dengan forum per jawaban: pembatalan sertifikat sebagai KTUN → PTUN; sengketa hak/kepemilikan → Pengadilan Negeri; koreksi administratif → BPN |
| Usaha & korporasi; Tata usaha negara | Masalah perizinan yang mana? | OSS → **USA-02-01** → OSS / DPMPTSP / PTUN; menggugat keputusan pejabat → **TUN-01-01** → PTUN; izin ditolak/sanksi → **TUN-01-02** → PTUN / instansi pemberi izin |
| Kesehatan; Ketenagakerjaan | BPJS yang mana? | Kesehatan → **KES-02-01** → BPJS Kesehatan / Ombudsman / PN; Ketenagakerjaan → **KER-04-01** → BPJS Ketenagakerjaan / PN |

Kode, label, dan forum diverifikasi terhadap
`taksonomi/taksonomi-masalah-hukum.csv` v0.2; tidak ada selisih dari peta
rancangan. Dua catatan pemilah:

- **DIG-02-01** berlabel "Penipuan daring" pada taksonomi; pengambilalihan
  akun dan phishing dipetakan ke sub-isu ini.
- **KEL-01-01 / KEL-01-02** ditampilkan berpasangan karena cerai talak
  atau cerai gugat ditentukan siapa yang mengajukan — wawancara tidak
  menebaknya; pemberi bantuan hukum menilai dari posisi pemohon.

Prioritas bila beberapa pemilah cocok sekaligus: penyalahgunaan identitas
(DIG-01-02) ditampilkan pertama, mengikuti prioritas mesin spotting
taksonomi; hasil lain tetap ditampilkan sesudahnya, tidak disembunyikan.
KDRT selalu menampilkan dua jalur sekaligus (pidana dan
perlindungan/perceraian) karena keputusan satu jalur utama masih menunggu
validasi praktisi.

## Cara menguji pada sesi uji pengguna 12 Desember 2026

Sesi uji pengguna pertama (protokol `riset/uji-pengguna-intake.md`,
skenario S1–S8) menguji klarifikasi ini pada titik berikut:

1. **S6 (pinjol tumpang tindih):** apakah peserta memahami pertanyaan
   identitas dan memilih jalur DIG-01-02 vs KEU-03-01 dengan benar;
   catat bila pertanyaan identitas terasa menuduh atau membingungkan.
2. **S7 (KDRT laporan pihak ketiga):** apakah tampilan dua jalur sekaligus
   dipahami sebagai pilihan, bukan kewajiban memilih satu; catat reaksi
   terhadap pertanyaan keselamatan.
3. **S3 (sertifikat tanah):** apakah pemilah KTUN vs sengketa hak dapat
   dijawab warga tanpa istilah hukum; bila tidak, redaksi pertanyaan
   perlu diganti contoh konkret.
4. **Semua skenario:** apakah ringkasan "Hasil klarifikasi awal" membantu
   peserta menjelaskan masalahnya, dan apakah kode sub-isu terasa
   mengintimidasi (bila ya, tampilkan labelnya saja tanpa kode).
5. Metrik tambahan: waktu tambahan akibat pertanyaan klarifikasi
   (target < 3 menit) dan jumlah peserta yang mengubah jawaban klarifikasi
   sesudah melihat ringkasan.

Temuan sesi dicatat pada lembar observasi protokol dan direkap menjadi
perbaikan redaksi pertanyaan sebelum uji server 17 Desember 2026.

## Batas dan status

- Wawancara **belum diuji di server** Docassemble (uji server
  17 Desember 2026); yang terverifikasi baru pemeriksaan struktural,
  parse YAML, dan simulasi logika pemilah (14/14 skenario simulasi
  lulus, termasuk perbedaan forum KTUN vs PN pada kode yang sama).
- Klarifikasi tidak menggantikan pencocokan semantik hibrida; integrasi
  keduanya (tiga bidang teratas + margin klarifikasi) menunggu uji server.
- Keputusan desain yang masih terbuka untuk praktisi: KDRT dua jalur vs
  satu jalur utama, prioritas pintu masuk pinjol/penipuan, dan batas
  PTUN vs PN pada sertifikat tumpang tindih setempat.
