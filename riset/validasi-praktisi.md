# Paket Validasi Praktisi — Taksonomi Masalah Hukum & Mode KHI Kalkulator Faraid

Dokumen ini adalah instrumen validasi eksternal Kesenen Legi (Lab Legal
Tech terbuka) untuk dua karya yang statusnya masih draf:

1. **Taksonomi masalah hukum Indonesia v0.2** — 13 bidang, 59 kategori,
   129 sub-isu berkode stabil ([`taksonomi/taksonomi-masalah-hukum.csv`](../taksonomi/taksonomi-masalah-hukum.csv)),
   sesudah peninjauan AI putaran 1 ([`validasi-ai.md`](validasi-ai.md));
   dipakai untuk *issue spotting* pada wawancara intake bantuan hukum.
2. **Mode KHI kalkulator faraid v0.2** — ahli waris pengganti Pasal 185,
   wasiat wajibah Pasal 209, anak luar kawin Pasal 186, dan radd Pasal
   193 KHI ([`docs/faraid/kaidah-kalkulator-faraid.md`](../docs/faraid/kaidah-kalkulator-faraid.md)),
   dengan 49 kasus uji yang lulus terhadap implementasi referensi.

Keduanya belum divalidasi praktisi. Paket ini meminta penilaian
praktisi atas titik-titik keputusan yang paling menentukan, dalam
format yang dapat dijawab per butir tanpa membaca seluruh repo.

## Cara mengisi

- Beri skor **1–5** pada tiap butir (1 = tidak tepat, 5 = tepat dan
  dapat dipakai), lalu tulis koreksi singkat bila skor ≤ 3.
- Koreksi bebas ditulis pada kolom catatan dengan menyebut kode
  taksonomi atau nomor keputusan (mis. `TAN-01-01`, `KHI-2`).
- Perkiraan waktu: Bagian A ±30 menit, Bagian B ±30 menit. Praktisi
  boleh mengisi hanya bagian sesuai keahliannya.
- Hasil validasi dipakai untuk revisi v0.2 taksonomi dan penegasan
  kaidah mode KHI; ringkasannya diterbitkan di repo dengan atribusi
  validator (atau anonim bila diminta).

## Profil validator yang dicari

| Jalur | Profil | Fokus penilaian |
|---|---|---|
| Pengadilan Agama | Hakim/panitera PA atau PTA | Bagian B (mode KHI) + bidang KEL/WAR |
| Bantuan hukum | Advokat/paralegal LBH | Bagian A semua bidang + Bagian B |
| Akademik | Dosen hukum Islam/hukum perdata | Bagian A + B |
| Kenotariatan | Notaris/PPAT | Bidang TAN/USA/WAR |
| Ketenagakerjaan | Praktisi HI/Disnaker | Bidang KER |

## Bagian A — Validasi taksonomi

### A1. Kelengkapan bidang dan kategori

Tiga belas bidang v0.1: Keluarga & perkawinan, Waris & wasiat, Tanah & properti, Ketenagakerjaan, Konsumen, Usaha & korporasi, Keuangan & perbankan, Pidana, Perdata umum, Tata usaha negara & administrasi, Lingkungan hidup & sumber daya alam, Digital, data & kekayaan intelektual, Kesehatan.

1. Adakah bidang masalah warga yang sering Anda tangani tetapi tidak
   terwakili 13 bidang ini? Sebutkan dan beri contoh kasusnya.
2. Adakah kategori yang menurut Anda salah bidang (mis. perizinan di
   Usaha vs Tata usaha negara; KDRT di Keluarga vs Pidana)? Bagaimana
   praktik Anda memilahnya saat intake?
3. Adakah sub-isu yang terlalu umum sehingga tidak membantu memilah
   jalur tindak lanjut? Adakah yang perlu dipecah?

Skor kelengkapan bidang: ___/5 · Skor ketepatan pengelompokan: ___/5

### A2. Ketepatan forum utama dan kata kunci (contoh per bidang)

Dua sub-isu pertama tiap bidang ditampilkan sebagai contoh; data penuh
ada pada CSV taksonomi dan database Notion lab. Nilai: apakah forum
utama sesuai praktik, dan apakah kata kunci menangkap cara warga
bercerita?

| Kode | Sub-isu | Forum utama | Kata kunci | Skor forum (1–5) | Skor kata kunci (1–5) |
|---|---|---|---|---|---|
| KEL-01-01 | Cerai talak | Pengadilan Agama (bagi Muslim) / Pengadilan Negeri | cerai talak; suami ingin menceraikan; ikrar talak; permohonan talak |  |  |
| KEL-01-02 | Cerai gugat | Pengadilan Agama (bagi Muslim) / Pengadilan Negeri | cerai gugat; istri menggugat cerai; ingin bercerai; mau cerai |  |  |
| WAR-01-01 | Penetapan ahli waris | Pengadilan Agama | penetapan ahli waris; siapa ahli waris; surat keterangan waris; ahli waris siapa |  |  |
| WAR-01-02 | Perhitungan bagian faraid | Pengadilan Agama / konsultasi | faraid; bagian waris islam; hitung warisan; menghitung waris; pembagian faraid |  |  |
| TAN-01-01 | Sertifikat tumpang tindih | BPN / Pengadilan Negeri / PTUN | sertifikat tumpang tindih; tumpang tindih; sertifikat ganda; shm dobel; sertifikat dobel |  |  |
| TAN-01-02 | Pendaftaran & balik nama | BPN / PPAT | balik nama sertifikat; ajb; pendaftaran tanah; balik nama shm |  |  |
| KER-01-01 | PHK sepihak | Disnaker / Pengadilan Hubungan Industrial | phk; dipecat; diberhentikan sepihak; pemutusan hubungan kerja |  |  |
| KER-01-02 | Pesangon & kompensasi | Disnaker / Pengadilan Hubungan Industrial | pesangon; uang penghargaan masa kerja; kompensasi pkwt; uang pisah |  |  |
| KON-01-01 | Barang cacat & garansi | BPSK / Pengadilan Negeri | barang rusak; garansi ditolak; produk cacat; barang tidak sesuai |  |  |
| KON-01-02 | Jasa tidak sesuai | BPSK / Pengadilan Negeri | jasa mengecewakan; jasa tidak sesuai janji; bengkel merusak; layanan buruk |  |  |
| USA-01-01 | Pendirian PT/CV | Notaris / AHU / OSS | mendirikan pt; buat cv; akta pendirian; nib; pendirian perusahaan |  |  |
| USA-01-02 | Perubahan anggaran dasar & RUPS | Notaris / AHU / Pengadilan Negeri | rups; perubahan direksi; anggaran dasar; sengketa pemegang saham |  |  |
| KEU-01-01 | Kredit macet & restrukturisasi | Bank / OJK / Pengadilan Negeri | kredit macet; kpr bermasalah; restrukturisasi kredit; cicilan menunggak |  |  |
| KEU-01-02 | Lelang jaminan | KPKNL / Pengadilan Negeri | lelang rumah; eksekusi hak tanggungan; rumah dilelang bank; lelang jaminan |  |  |
| PID-01-01 | Pencurian & perampokan | Kepolisian / Pengadilan Negeri | pencurian; kemalingan; perampokan; jambret; motor hilang dicuri |  |  |
| PID-01-02 | Penganiayaan & kekerasan | Kepolisian / Pengadilan Negeri | penganiayaan; dipukul; pengeroyokan; kekerasan fisik; dikeroyok |  |  |
| PER-01-01 | Wanprestasi | Pengadilan Negeri | wanprestasi; ingkar janji; perjanjian tidak dilaksanakan; janji tidak ditepati |  |  |
| PER-01-02 | Pembatalan perjanjian | Pengadilan Negeri | pembatalan perjanjian; perjanjian batal; cacat kehendak; dipaksa tanda tangan |  |  |
| TUN-01-01 | Pembatalan KTUN | Pengadilan Tata Usaha Negara | keputusan tata usaha negara; ktun; izin dicabut; pencabutan izin; dicabut oleh pemerintah; dicabut pemda; keputusan pejabat |  |  |
| TUN-01-02 | Perizinan & sanksi administratif | PTUN / instansi pemberi izin | izin ditolak; sanksi administratif; penutupan usaha; izin dibekukan |  |  |
| LING-01-01 | Pencemaran air & udara | DLH / Pengadilan Negeri / PTUN | pencemaran sungai; limbah pabrik; membuang limbah; polusi udara; air tercemar |  |  |
| LING-01-02 | Kerusakan lingkungan | DLH / Pengadilan Negeri | kerusakan lingkungan; banjir akibat tambang; longsor; lahan rusak |  |  |
| DIG-01-01 | Kebocoran data pribadi | Lembaga PDP / Kepolisian / Pengadilan Negeri | data pribadi bocor; data bocor; bocor; kebocoran data; data pribadi disebar |  |  |
| DIG-01-02 | Penyalahgunaan data & doxing | Kepolisian / Pengadilan Negeri | doxing; dipakai pinjol; data dipakai pinjol; ktp dipakai orang; data disalahgunakan |  |  |
| KES-01-01 | Malpraktik | MKDKI / Pengadilan Negeri / Kepolisian | malpraktik; salah diagnosis; operasi gagal; kelalaian dokter |  |  |
| KES-01-02 | Persetujuan tindakan medis | Rumah sakit / Pengadilan Negeri | informed consent; tindakan tanpa persetujuan; rekam medis; persetujuan operasi |  |  |

### A3. Uji klasifikasi cerita

Klasifikasikan 8 cerita singkat berikut ke bidang (dan sub-isu bila
mampu) tanpa melihat kunci. Kunci lab ada di akhir dokumen; perbedaan
klasifikasi adalah temuan paling berharga bagi kami.

1. "Istri saya ingin bercerai karena suami tidak memberi nafkah."
2. "Ayah meninggal, kami bingung menghitung bagian waris Islam."
3. "Sertifikat tanah kami tumpang tindih dengan punya tetangga."
4. "Saya di-PHK tanpa pesangon setelah enam tahun bekerja."
5. "Beli HP online sudah transfer, barang tidak dikirim, refund ditolak."
6. "Motor saya ditarik leasing di jalan, katanya menunggak dua bulan."
7. "Data pribadi saya bocor dan dipakai orang untuk pinjol."
8. "Izin usaha saya dicabut pemerintah daerah tanpa penjelasan."

### A4. Pertanyaan klarifikasi intake

Untuk tiap kategori, lab menyiapkan satu pertanyaan klarifikasi
(mis. WAR-01: "Siapa saja ahli waris yang masih hidup, apakah pewaris
Muslim, dan harta apa yang ditinggalkan?"). Nilai tiga hal: apakah
pertanyaan itu yang Anda tanyakan pertama kali, adakah pertanyaan
wajib yang hilang (mis. soal tenggat, bukti, keamanan), dan adakah
redaksi yang terasa mengancam bagi pencari bantuan hukum?

## Bagian B — Validasi mode KHI kalkulator faraid

Setiap keputusan di bawah ini adalah titik di mana KHI atau praktik
tidak merinci satu jawaban tunggal. Lab memilih satu kaidah hitung;
validator diminta menilai apakah kaidah itu sesuai praktik Pengadilan
Agama dan memberi alternatif bila tidak.

### KHI-1. Batas ahli waris pengganti (Pasal 185 ayat 2)

Kaidah lab: anak yang meninggal lebih dulu dianggap hidup dalam
hitungan inti; stirps menerima bagian per orang anak itu, **dibatasi
bagian per orang terkecil di antara anak kandung yang masih hidup**;
kelebihan di atas batas dibagikan sebanding kepada ahli waris lain.
Bila tidak ada anak kandung yang hidup, batas tidak berlaku.

Pertanyaan: pembanding batas mana yang dipakai praktik Anda — bagian
per orang terkecil anak kandung hidup, bagian anak yang diganti
sendiri, atau pembanding lain? Bagaimana bila stirps berasal dari
anak perempuan dan anak kandung yang hidup hanya anak laki-laki?

**K10 — Batas pengganti dan wasiat wajibah sekaligus** (asal masalah 4): anak_perempuan 1/2, pengganti_anak_laki 1/4, wasiat_wajibah 1/4. Faraid 3/4 setelah wasiat wajibah 1/4; di dalamnya stirps dibatasi seperti K02.

Skor: ___/5 · Catatan: ___________________________________________

### KHI-2. Pembagian di dalam stirps

Kaidah lab: cucu laki-laki dan perempuan berbagi **2:1**; bila hanya
cucu perempuan, dibagi rata.

Pertanyaan: apakah pembagian internal stirps mengikuti 2:1 seperti
anak, ataukah sama rata, ataukah mengikuti kaidah waris dari orang
tua yang diganti (cucu mewarisi dari ayah/ibunya)? Adakah putusan
yang dapat dirujuk?

**K01 — Pengganti anak laki-laki tanpa batas (Pasal 185)** (asal masalah 48): istri 1/8, anak_laki 7/16, pengganti_anak_laki 7/16. Anak laki-laki yang meninggal lebih dulu dianggap hidup: sisa 7/8 dibagi dua anak laki-laki. Stirps berbagi 2:1 di dalam.

Skor: ___/5 · Catatan: ___________________________________________

### KHI-3. Wasiat wajibah (Pasal 209)

Kaidah lab: wawancara menawarkan porsi 1/3, 1/4, 1/6, atau 1/8 dari
harta bersih; wasiat wajibah bersama wasiat biasa tidak boleh
melebihi sepertiga; jumlahnya diambil sebelum faraid.

Pertanyaan: (a) faktor apa yang menentukan besar wasiat wajibah dalam
praktik (lama pengasuhan, kebutuhan, kontribusi)? (b) Apakah batas
sepertiga dihitung gabungan dengan wasiat biasa? (c) Bila penerima
lebih dari satu, bagaimana pembagiannya?

**K05 — Wasiat wajibah sepertiga untuk anak angkat (Pasal 209)** (asal masalah 12): istri 1/12, anak_laki 7/12, wasiat_wajibah 1/3. Wasiat wajibah 1/3 diambil sebelum faraid; faraid dihitung dari 2/3 sisa.

Skor: ___/5 · Catatan: ___________________________________________

### KHI-4. Anak luar kawin (Pasal 186)

Kaidah lab: anak luar kawin dihitung sebagai anak hanya bila pewaris
perempuan; bila pewaris laki-laki, tidak dihitung dan dicatat sebagai
terhalang beserta alasannya.

Pertanyaan: bagaimana praktik Anda memperlakukan anak yang lahir di
luar perkawinan tercatat tetapi diakui ayahnya, terutama setelah
Putusan MK 46/PUU-VIII/2010? Perlukah kalkulator membedakan
"diakui" dan "tidak diakui"?

Skor: ___/5 · Catatan: ___________________________________________

### KHI-5. Radd dan pasangan (Pasal 193)

Keputusan lab: mode fikih mengikuti jumhur (pasangan tidak menerima
radd; sisa ke baitul mal bila hanya pasangan tersisa); mode KHI
mengikuti Pasal 193 (pasangan ikut berbagi sisa berimbang).

**R05 — Radd KHI Pasal 193: istri dan anak perempuan** (asal masalah 5): istri 1/5, anak_perempuan 4/5. Fard 1/8 + 1/2 = 5/8; sisa 3/8 dibagi berimbang termasuk istri. Bandingkan F06 mode fikih: istri 1/8, anak perempuan 7/8.

Pertanyaan: dalam praktik Pengadilan Agama, apakah pasangan ikut
menerima radd? Bila sisa hanya menyisakan pasangan, apakah harta
diberikan seluruhnya ke pasangan atau sebagian ke baitul mal/Baznas?

Skor: ___/5 · Catatan: ___________________________________________

### KHI-6. Harta bersama dan urutan penyelesaian

Kaidah lab: separuh harta bersama dikeluarkan untuk pasangan yang
hidup lebih lama sebelum faraid (Pasal 96–97); urutan penyelesaian:
jenazah, utang, wasiat (maksimal sepertiga), lalu faraid.

Pertanyaan: adakah urutan atau komponen yang kurang (mis. biaya
pengurusan penetapan ahli waris, utang kepada ahli waris, hibah yang
sudah diberikan semasa hidup)?

Skor: ___/5 · Catatan: ___________________________________________

## Tindak lanjut

1. Lab merekap skor dan koreksi per kode/keputusan, lalu menerbitkan
   revisi taksonomi v0.2 dan penegasan kaidah mode KHI sebagai pull
   request terbuka yang menautkan masukan validator.
2. Butir dengan skor rata-rata ≤ 3 wajib dijawab dengan perubahan
   atau alasan tertulis mengapa kaidah lab dipertahankan.
3. Status baris taksonomi di Notion naik dari `Draf` menjadi
   `Ditinjau` hanya untuk bidang yang lulus validasi.

## Kunci klasifikasi A3 (untuk fasilitator)

1. KEL-01-02 dan KEL-04-02 (dua jalur sah: perceraian dan nafkah;
   tampilkan keduanya) · 2. WAR-01-02 · 3. TAN-01-01 · 4. KER-01-02 ·
5. KON-02-01 · 6. KEU-02-01 · 7. DIG-01-02 · 8. TUN-01-01
