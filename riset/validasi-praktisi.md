# Paket Validasi Praktisi — Taksonomi Masalah Hukum & Mode KHI Kalkulator Faraid

Dokumen ini adalah instrumen validasi eksternal Kesenen Legi (Lab Legal
Tech terbuka) untuk dua karya yang statusnya masih draf:

1. **Taksonomi masalah hukum Indonesia v0.2** — 13 bidang, 59 kategori,
   129 sub-isu berkode stabil ([`taksonomi/taksonomi-masalah-hukum.csv`](../taksonomi/taksonomi-masalah-hukum.csv)),
   sesudah peninjauan AI putaran 1 ([`validasi-ai.md`](validasi-ai.md));
   dipakai untuk *issue spotting* pada wawancara intake bantuan hukum.
2. **Mode KHI kalkulator faraid v0.3** — ahli waris pengganti Pasal 185
   (tiga mekanika batas ayat (2)), anak luar kawin bercabang Pasal 186,
   radd Pasal 193, wasiat wajibah terhitung Pasal 209 dengan plafon
   gabungan Pasal 195 ayat (2)/201, saringan Pasal 171 huruf c/173,
   keponakan SEMA 3/2015, dan harta bersama per rumah tangga
   ([`docs/faraid/kaidah-kalkulator-faraid.md`](../docs/faraid/kaidah-kalkulator-faraid.md)),
   dengan 66/66 kasus uji lulus di suite referensi dan wawancara.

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
- Hasil validasi dipakai untuk revisi taksonomi berikutnya dan
  penegasan kaidah mode KHI; ringkasannya diterbitkan di repo dengan
  atribusi validator (atau anonim bila diminta).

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

Tiga belas bidang v0.2: Keluarga & perkawinan, Waris & wasiat, Tanah & properti, Ketenagakerjaan, Konsumen, Usaha & korporasi, Keuangan & perbankan, Pidana, Perdata umum, Tata usaha negara & administrasi, Lingkungan hidup & sumber daya alam, Digital, data & kekayaan intelektual, Kesehatan.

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

Sebagai bahan penilaian yang jujur: pada uji hold-out independen v3
(26 cerita warga baru), kata kunci saja hanya tepat 3/26; pencocokan
semantik hibrida mencapai tepat-1 13/26 dengan bidang benar dalam
tiga teratas 21/26. Kesimpulan lab saat ini: kata kunci saja tidak
cukup, dan pertanyaan klarifikasi serta pilihan pemohon adalah
penentu kategori — kategori tidak ditetapkan diam-diam. Skor kata
kunci Anda membantu kami memperkaya dokumen sub-isu dari praktik,
bukan dari data uji.

| Kode | Sub-isu | Forum utama | Kata kunci | Skor forum (1–5) | Skor kata kunci (1–5) |
|---|---|---|---|---|---|
| KEL-01-01 | Cerai talak | Pengadilan Agama (bagi Muslim) / Pengadilan Negeri | cerai talak; suami ingin menceraikan; ikrar talak; permohonan talak |  |  |
| KEL-01-02 | Cerai gugat | Pengadilan Agama (bagi Muslim) / Pengadilan Negeri | cerai gugat; istri menggugat cerai; ingin bercerai; mau cerai |  |  |
| WAR-01-01 | Penetapan ahli waris | Pengadilan Agama (Muslim) / Pengadilan Negeri atau notaris (non-Muslim) | penetapan ahli waris; siapa ahli waris; surat keterangan waris; ahli waris siapa |  |  |
| WAR-01-02 | Perhitungan bagian faraid | Pengadilan Agama / konsultasi | faraid; bagian waris islam; hitung warisan; menghitung waris; pembagian faraid |  |  |
| TAN-01-01 | Sertifikat tumpang tindih | BPN / Pengadilan Negeri / PTUN | sertifikat tumpang tindih; tumpang tindih; sertifikat ganda; shm dobel; sertifikat dobel |  |  |
| TAN-01-02 | Pendaftaran & balik nama | BPN / PPAT | balik nama sertifikat; ajb; pendaftaran tanah; balik nama shm |  |  |
| KER-01-01 | PHK sepihak | Disnaker / Pengadilan Hubungan Industrial | phk; dipecat; diberhentikan sepihak; pemutusan hubungan kerja |  |  |
| KER-01-02 | Pesangon & kompensasi | Disnaker / Pengadilan Hubungan Industrial | pesangon; uang penghargaan masa kerja; kompensasi pkwt; uang pisah |  |  |
| KON-01-01 | Barang cacat & garansi | BPSK / Pengadilan Negeri | barang rusak; garansi ditolak; produk cacat; barang tidak sesuai |  |  |
| KON-01-02 | Jasa tidak sesuai | BPSK / Pengadilan Negeri | jasa mengecewakan; jasa tidak sesuai janji; bengkel merusak; layanan buruk |  |  |
| USA-01-01 | Pendirian PT/CV | Notaris / AHU / OSS | mendirikan pt; buat cv; akta pendirian; nib; pendirian perusahaan |  |  |
| USA-01-02 | Perubahan anggaran dasar & RUPS | Notaris / AHU / Pengadilan Negeri | rups; perubahan direksi; anggaran dasar; sengketa pemegang saham |  |  |
| KEU-01-01 | Kredit macet & restrukturisasi | Bank / LAPS SJK / Pengadilan Negeri (OJK: kanal pengaduan) | kredit macet; kpr bermasalah; restrukturisasi kredit; cicilan menunggak |  |  |
| KEU-01-02 | Lelang jaminan | KPKNL / Pengadilan Negeri | lelang rumah; eksekusi hak tanggungan; rumah dilelang bank; lelang jaminan |  |  |
| PID-01-01 | Pencurian & perampokan | Kepolisian / Pengadilan Negeri | pencurian; kemalingan; perampokan; jambret; motor hilang dicuri |  |  |
| PID-01-02 | Penganiayaan & kekerasan | Kepolisian / Pengadilan Negeri | penganiayaan; dipukul; pengeroyokan; kekerasan fisik; dikeroyok |  |  |
| PER-01-01 | Wanprestasi | Pengadilan Negeri | wanprestasi; ingkar janji; perjanjian tidak dilaksanakan; janji tidak ditepati |  |  |
| PER-01-02 | Pembatalan perjanjian | Pengadilan Negeri | pembatalan perjanjian; perjanjian batal; cacat kehendak; dipaksa tanda tangan |  |  |
| TUN-01-01 | Pembatalan KTUN | Pengadilan Tata Usaha Negara | keputusan tata usaha negara; ktun; izin dicabut; pencabutan izin; dicabut oleh pemerintah; dicabut pemda; keputusan pejabat |  |  |
| TUN-01-02 | Perizinan & sanksi administratif | PTUN / instansi pemberi izin | izin ditolak; sanksi administratif; penutupan usaha; izin dibekukan |  |  |
| LING-01-01 | Pencemaran air & udara | DLH / Pengadilan Negeri / PTUN | pencemaran sungai; limbah pabrik; membuang limbah; polusi udara; air tercemar |  |  |
| LING-01-02 | Kerusakan lingkungan | DLH / Pengadilan Negeri | kerusakan lingkungan; banjir akibat tambang; longsor; lahan rusak |  |  |
| DIG-01-01 | Kebocoran data pribadi | Kementerian Komunikasi dan Digital (pengawasan transisi) / Kepolisian / Pengadilan Negeri | data pribadi bocor; data bocor; kebocoran data; data saya bocor |  |  |
| DIG-01-02 | Penyalahgunaan data & doxing | Kepolisian / Pengadilan Negeri | doxing; dipakai pinjol; data dipakai pinjol; ktp dipakai orang; data disalahgunakan |  |  |
| KES-01-01 | Malpraktik | Majelis Disiplin Profesi (Konsil Kesehatan Indonesia) / Pengadilan Negeri / Kepolisian | malpraktik; salah diagnosis; operasi gagal; kelalaian dokter |  |  |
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
tidak merinci satu jawaban tunggal. Peninjauan AI putaran 1
(`validasi-ai.md`) sudah menyelesaikan yang dapat diputus dari teks
pasal, SEMA, dan yurisprudensi — cabang anak luar kawin, saringan
Pasal 171 huruf c/173, keponakan SEMA 3/2015, plafon wasiat Pasal
195 ayat (2)/201, dan pembagian internal stirps 2:1 — sehingga
pertanyaan di bawah dipersempit ke hal-hal yang benar-benar
memerlukan penilaian praktik Pengadilan Agama.

### KHI-1. Batas ahli waris pengganti (Pasal 185 ayat 2)

Kaidah lab: anak yang meninggal lebih dulu dianggap hidup dalam
hitungan inti; stirps menerima bagian per orang anak itu. Untuk
batas Pasal 185 ayat (2), peninjauan AI menemukan **tiga mekanika**
yang sama-sama dapat dipertahankan dari teks dan putusan, dan
kalkulator menyediakan ketiganya:

1. **Pembanding terkecil** (bawaan): stirps dibatasi bagian per
   orang terkecil anak kandung yang hidup; kelebihan dibagikan
   sebanding kepada ahli waris lain.
2. **Hitung ulang**: stirps dihitung sebagai satu satuan anak
   perempuan dalam pembagian (pola PA Manado 172/Pdt.G/2015).
3. **Derajat yang diganti**: stirps menerima bagian penuh anak yang
   diganti.

Contoh angka yang sama (1 anak perempuan hidup; stirps anak
laki-laki berisi 2 cucu laki-laki): mekanika 1 memberi stirps 1/3
(K02), mekanika 2 memberi 1/2 (K02b), mekanika 3 memberi 2/3 (K02c).

Pertanyaan: mekanika mana yang dipakai praktik Anda, dan ke mana
kelebihan di atas batas dibagikan? Bagaimana bila stirps berasal
dari anak perempuan dan anak kandung yang hidup hanya anak
laki-laki? Apakah jalur asabah bagi cucu laki-laki dari anak
laki-laki pernah dipilih menggantikan jalur pengganti?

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

Kaidah lab v0.3: besaran usulan adalah bagian setara ahli waris
sederajat (seandainya penerima adalah anak kandung/orang tua/
pasangan/saudara perempuan), dibatasi total wasiat wajibah sepertiga;
gabungan dengan wasiat biasa dibatasi sepertiga kecuali semua ahli
waris menyetujui (Pasal 195 ayat (2)), dan tanpa persetujuan
dilaksanakan sampai sepertiga (Pasal 201). Penerima mencakup anak
angkat, orang tua angkat, keluarga beda agama, anak siri, dan
keponakan perempuan. Bila penerima sudah menerima wasiat biasa,
bacaan harfiah Pasal 209 menggugurkan wasiat wajibah (bacaan top-up
ditandai belum terverifikasi).

Pertanyaan: (a) faktor apa yang menentukan besar wasiat wajibah
dalam praktik (lama pengasuhan, kebutuhan, kontribusi) — apakah
usulan setara sederajat masuk akal sebagai titik awal? (b) Bila
penerima sudah menerima wasiat biasa sebagian, apakah wasiat
wajibah gugur atau ditambah sampai plafon (top-up)? (c) Bila
penerima lebih dari satu dan berbeda jenis, bagaimana pembagiannya?

**K24 — Wasiat wajibah anak angkat terhitung setara sederajat** (asal masalah 192): istri 17/192, anak_laki 119/192, wasiat_wajibah 7/24. Bandingkan K05 (fraksi manual 1/3).

Skor: ___/5 · Catatan: ___________________________________________

### KHI-4. Anak luar kawin (Pasal 186)

Kaidah lab v0.3 bercabang: dari pewaris perempuan selalu anak
(Pasal 186); dari pewaris laki-laki — perkawinan tercatat/sudah
isbat berarti anak sah (K13), nikah siri tanpa isbat menjadi
penerima wasiat wajibah (SEMA 3/2023; K11), anak hasil zina bukan
ahli waris ayah dengan jalur wasiat wajibah (Fatwa MUI 11/2012;
K12), dan hubungan darah terbukti ditandai perlu penetapan
Pengadilan Agama tanpa dihitung (K14).

Pertanyaan: untuk cabang terakhir, apakah Putusan MK
46/PUU-VIII/2010 dalam praktik Anda memberi bagian faraid, hanya
hubungan perdata, atau wasiat wajibah? Syarat pembuktian apa yang
diterima (DNA, pengakuan, penetapan asal-usul anak)?

Skor: ___/5 · Catatan: ___________________________________________

### KHI-5. Radd dan pasangan (Pasal 193)

Keputusan lab: mode fikih mengikuti jumhur (pasangan tidak menerima
radd; sisa ke baitul mal bila hanya pasangan tersisa); mode KHI
mengikuti Pasal 193 (pasangan ikut berbagi sisa berimbang).

**R05 — Radd KHI Pasal 193: istri dan anak perempuan** (asal masalah 5): istri 1/5, anak_perempuan 4/5. Fard 1/8 + 1/2 = 5/8; sisa 3/8 dibagi berimbang termasuk istri. Bandingkan F06 mode fikih: istri 1/8, anak perempuan 7/8.

Pertanyaan: bacaan tekstual lab memberi radd ke pasangan, tetapi
putusan terbelah (sebagian PA memberi, PA Banjarmasin
230/Pdt.P/2013/PA.Bjm tidak). Bagaimana praktik di wilayah Anda,
termasuk bila hanya pasangan yang tersisa (R04/R06: seluruh harta
ke pasangan, atau sebagian ke Baitul Mal menurut Pasal 191)?

Skor: ___/5 · Catatan: ___________________________________________

### KHI-6. Harta bersama dan urutan penyelesaian

Kaidah lab v0.3: separuh harta bersama dikeluarkan untuk pasangan
yang hidup lebih lama sebelum faraid (Pasal 96 ayat (1); poligami
per rumah tangga menurut Pasal 190; perjanjian pisah harta
menghapus pemisahan); urutan penyelesaian mengikuti Pasal 171
huruf e: keperluan pewaris selama sakit, jenazah, utang, pemberian
untuk kerabat, wasiat/wasiat wajibah (maksimal sepertiga kecuali
disetujui), lalu faraid. Hibah orang tua kepada anak hanya memicu
peringatan Pasal 211.

Pertanyaan: adakah urutan atau komponen yang kurang (mis. biaya
pengurusan penetapan ahli waris, utang kepada ahli waris)? Bagaimana
praktik memperhitungkan hibah Pasal 211 — kapan hibah dihitung
sebagai warisan dan bagaimana mekanikanya?

Skor: ___/5 · Catatan: ___________________________________________

## Tindak lanjut

1. Lab merekap skor dan koreksi per kode/keputusan, lalu menerbitkan
   revisi taksonomi v0.3 dan penegasan kaidah mode KHI sebagai pull
   request terbuka yang menautkan masukan validator.
2. Butir dengan skor rata-rata ≤ 3 wajib dijawab dengan perubahan
   atau alasan tertulis mengapa kaidah lab dipertahankan.
3. Status baris taksonomi di Notion naik dari `Draf` menjadi
   `Ditinjau` hanya untuk bidang yang lulus validasi.

## Kunci klasifikasi A3 (untuk fasilitator)

1. KEL-01-02 dan KEL-04-02 (dua jalur sah: perceraian dan nafkah;
   tampilkan keduanya) · 2. WAR-01-02 · 3. TAN-01-01 · 4. KER-01-02 ·
5. KON-02-01 · 6. KEU-02-01 · 7. DIG-01-02 · 8. TUN-01-01
