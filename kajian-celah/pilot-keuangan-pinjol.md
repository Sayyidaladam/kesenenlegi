# Pilot Kajian Celah — Keuangan & Pinjaman Daring (LPBBTI)

Status: DRAF KAJIAN — bukan nasihat hukum. Disusun 6 Desember 2026
mengikuti rancangan program di
[riset/program-kajian-celah-uji-materiil.md](../riset/program-kajian-celah-uji-materiil.md).
Semua nomor dan bunyi pasal di bawah diverifikasi dari teks resmi
OJK (ojk.go.id) dan sumber peraturan resmi lain yang dibaca pada
tanggal penyusunan.

## 1. Peta korpus dan hierarki

| Tingkat | Peraturan | Status terverifikasi |
|---|---|---|
| UU | UU 21/2011 tentang Otoritas Jasa Keuangan (jo. UU 4/2023) | Pasal 8: OJK berwenang antara lain menetapkan peraturan perundang-undangan di sektor jasa keuangan |
| UU | UU 4/2023 tentang Pengembangan dan Penguatan Sektor Keuangan (P2SK) | Memberi landasan hukum LPBBTI dan mengamanatkan pengaturan lebih lanjut dalam Peraturan OJK (antara lain Pasal 106 ayat (6), 111 ayat (2), 112 ayat (3), 113 ayat (4), 114 ayat (3), 115 ayat (5), 116 ayat (3), 121 ayat (2), 122 ayat (3), 123 ayat (2), 124 ayat (2), 125 ayat (4), 128 ayat (4)) |
| UU | UU 8/1999 tentang Perlindungan Konsumen | Berlaku; payung hak konsumen dan klausula baku |
| UU | UU 27/2022 tentang Pelindungan Data Pribadi | Berlaku penuh sejak masa penyesuaian berakhir 17 Oktober 2024 |
| UU | UU 12/2011 tentang Pembentukan Peraturan Perundang-undangan (jo. UU 13/2022) | Batu uji pembentukan: Pasal 1 angka 2, Pasal 5, Pasal 7–8, Lampiran II |
| POJK | POJK 40 Tahun 2024 tentang LPBBTI | Ditetapkan 24 Desember 2024, diundangkan dan berlaku 27 Desember 2024; mencabut POJK 10/POJK.05/2022 |
| POJK | POJK 22 Tahun 2023 tentang Pelindungan Konsumen dan Masyarakat di Sektor Jasa Keuangan | Berlaku 22 Desember 2023; menggantikan POJK 6/POJK.07/2022; Pasal 60–62 mengatur penagihan |
| POJK | POJK 18/POJK.03/2017 tentang SLIK jo. POJK 64/POJK.03/2020 jo. POJK 11 Tahun 2024 | Pelaporan dan permintaan Informasi Debitur melalui SLIK |
| SEOJK | SEOJK 19/SEOJK.06/2025 tentang Penyelenggaraan LPBBTI | Ditetapkan 31 Juli 2025; mencabut SEOJK 19/SEOJK.06/2023; Bagian VIII kontak darurat, Bagian XIV batas manfaat ekonomi dan denda |
| Riwayat | POJK 77/POJK.01/2016 → POJK 10/POJK.05/2022 → POJK 40/2024 | POJK 10/2022 Pasal 102–104 (penagihan) dicabut POJK 22/2023 sejak 22 Desember 2023; POJK 10/2022 dicabut POJK 40/2024 |

Hierarki yang relevan untuk pengujian: UU (P2SK, UU OJK, UU PDP,
UU P3) → POJK 40/2024 dan POJK 22/2023 → SEOJK 19/2025. Jalur
pengujian untuk objek setingkat POJK/SEOJK adalah hak uji materiil
ke Mahkamah Agung dengan batu uji undang-undang.

## 2. Metode deteksi pada pilot ini

Kandidat celah diambil dari empat titik yang paling berdampak bagi
warga: batas bunga dan denda, penagihan dan pihak ketiga, akses
data pribadi (termasuk kontak darurat), dan SLIK. Setiap kandidat
diuji balik (verifikasi adversarial): dibaca konteks pasalnya,
diperiksa apakah peraturan yang lebih baru sudah menutup celahnya,
dan apakah masalahnya terletak pada norma atau pada penegakan.
Kandidat yang gugur dicatat sebagai gugur.

## 3. Temuan terverifikasi

### KEU-CELAH-01 — Batas manfaat ekonomi ditetapkan lewat surat edaran (C5)

POJK 40/2024 Pasal 140 ayat (1) mewajibkan penyelenggara memenuhi
batas maksimum manfaat ekonomi; ayat (2) mendefinisikan manfaat
ekonomi (bunga/margin/bagi hasil, biaya administrasi/komisi/fee
platform/ujrah, dan biaya lain selain denda, tanda tangan
elektronik bersertifikat, dan pajak); ayat (3) menyatakan batas
maksimum itu "ditetapkan oleh Otoritas Jasa Keuangan" — tanpa
menyebut jenis peraturan dan tanpa parameter penetapan. Angka
batasnya kemudian ditetapkan dalam SEOJK 19/SEOJK.06/2025 Bagian
XIV: pendanaan konsumtif 0,3% per hari kalender (tenor ≤6 bulan)
dan 0,2% (tenor >6 bulan); produktif 0,275%/0,1% menurut nilai dan
tenor; denda keterlambatan dengan persentase yang sama; total
manfaat ekonomi dan denda tidak melebihi 100% nilai pendanaan.

Pertentangannya: angka batas itu adalah norma yang menentukan
kewajiban bayar jutaan konsumen — norma hukum yang mengikat secara
umum menurut Pasal 1 angka 2 UU 12/2011 — tetapi ditetapkan dalam
bentuk surat edaran, bukan peraturan perundang-undangan. UU 4/2023
mendelegasikan pengaturan LPBBTI kepada Peraturan OJK; POJK
40/2024 meneruskan delegasi itu ke penetapan OJK tanpa menyebut
jenis peraturan, dan SEOJK mengisinya. Lampiran II UU 12/2011
(angka 198–214) mensyaratkan pendelegasian kewenangan mengatur
menyebut dengan tegas ruang lingkup materi dan jenis peraturan
perundang-undangan, dan subdelegasi hanya sah dengan persetujuan
pemberi delegasi (*delegata potestas non potest delegari*). Pasal 5
UU 12/2011 juga mensyaratkan kelembagaan pembentuk yang tepat dan
kesesuaian jenis, hierarki, dan materi muatan. Kewenangan OJK
menurut Pasal 8 UU 21/2011 adalah menetapkan peraturan
perundang-undangan di sektor jasa keuangan — bukan menetapkan
norma umum lewat surat edaran.

Riwayatnya memperkuat temuan: sebelum SEOJK 19/2023, batas bunga
ditetapkan oleh pedoman perilaku (Kode Etik) AFPI, asosiasi
penyelenggara, yang mengikat karena POJK 10/2022 Pasal 108 ayat (2)
mewajibkan penyelenggara tunduk pada pedoman perilaku asosiasi.
OJK sendiri menyatakan dalam siaran pers 20 Mei 2025 bahwa
penetapan oleh AFPI itu "merupakan arahan OJK pada saat itu",
sementara KPPU memeriksa dugaan pelanggaran Pasal 5 UU 5/1999
(kartel suku bunga) atas penetapan yang sama. Norma harga bagi
konsumen dengan demikian pernah ditetapkan asosiasi pelaku usaha,
kini ditetapkan surat edaran — keduanya di luar bentuk peraturan
perundang-undangan.

Verifikasi adversarial: OJK dapat berdalih surat edaran adalah
instrumen teknis yang lazim dan Pasal 8 huruf c dan e UU OJK
memberi wewenang menetapkan peraturan dan kebijakan OJK. Dalih itu
melemah karena (a) isi Bagian XIV bukan petunjuk teknis internal,
melainkan plafon harga yang langsung menentukan kewajiban konsumen;
(b) UU 4/2023 secara tegas mengamanatkan pengaturan LPBBTI dalam
Peraturan OJK; (c) perubahan angka batas berdampak langsung pada
hak milik konsumen, sehingga menuntut prosedur pembentukan
peraturan perundang-undangan termasuk pengundangan dan partisipasi
bermakna. Jalur: MA. Kekuatan bukti: 4. Dossier lengkap:
[dossier-pinjol-batas-manfaat-ekonomi.md](dossier-pinjol-batas-manfaat-ekonomi.md).

### KEU-CELAH-02 — Pemerolehan data kontak darurat mendahului persetujuan pemiliknya (C1/C3)

SEOJK 19/2025 Bagian VIII membatasi penggunaan kontak darurat hanya
untuk konfirmasi keberadaan penerima dana, bukan penagihan kepada
pemilik kontak, dan mewajibkan penyelenggara mengonfirmasi serta
memperoleh persetujuan pemilik data kontak darurat. Namun urutan
normanya terbalik terhadap UU PDP: data kontak darurat diperoleh
penyelenggara dari penerima dana pada saat pendaftaran (SEOJK
Bagian XI memuat "kontak darurat, jika ada" dalam analisis
identitas calon penerima dana), sebelum pemilik data memberi
persetujuan apa pun. Pemerolehan itu sendiri adalah pemrosesan
data pribadi pihak ketiga. Pasal 20 ayat (1) UU 27/2022 mewajibkan
pengendali memiliki dasar pemrosesan; persetujuan eksplisit subjek
data (Pasal 20 ayat (2) huruf a jo. Pasal 26) baru diminta sesudah
data diperoleh, dan dasar lain pada Pasal 20 ayat (2) tidak jelas
menopang pemerolehan data pihak ketiga yang bukan pihak dalam
perjanjian. Selain itu, "konfirmasi keberadaan" tidak dibatasi
frekuensi dan durasinya, sehingga berbatasan kabur dengan larangan
penagihan kepada pihak selain konsumen pada POJK 22/2023 Pasal 62
ayat (2) huruf c.

Verifikasi adversarial: SEOJK 2025 sudah jauh lebih ketat daripada
praktik lama (persetujuan pemilik kontak kini wajib dan
didokumentasikan), sehingga celahnya menyempit pada soal urutan
pemerolehan dan batas konfirmasi — bukan lagi ketiadaan aturan.
Jalur: MA (objek SEOJK Bagian VIII jo. POJK 40/2024) atau
harmonisasi. Kekuatan bukti: 3.

### KEU-CELAH-03 — Tidak ada penandaan data SLIK yang disengketakan (C4)

Hak debitur atas SLIK sebenarnya ada: POJK 18/POJK.03/2017 Pasal
18 memberi hak meminta Informasi Debitur atas namanya, dan Pasal
22–26 mengatur pengaduan atas ketidakakuratan beserta koreksi oleh
pelapor; POJK 22/2023 Pasal 72–78 mengatur tenggat penanganan
pengaduan konsumen. Kekosongan yang ditemukan: tidak ada mekanisme
penandaan "data sedang disengketakan" yang menunda penggunaan
Informasi Debitur oleh pelapor lain selama proses koreksi berjalan,
dan koreksi mengikuti siklus pelaporan bulanan (paling lambat
tanggal 12 bulan berikutnya). Selama jeda itu, data yang keliru
tetap terbaca seluruh lembaga keuangan dan dapat menyebabkan
penolakan fasilitas bagi debitur yang tidak bersalah. Karena
objeknya kekosongan mekanisme, bukan pertentangan norma, jalur
yang realistis adalah harmonisasi/advokasi kebijakan; kekuatan
bukti 2. Catatan kejujuran: teks POJK 11 Tahun 2024 belum dibaca
utuh pada pilot ini, sehingga temuan ini berstatus terverifikasi
sebagian.

### KEU-CELAH-04 — Denda dihitung dari nilai pendanaan awal, bukan sisa kewajiban (C8)

SEOJK 19/2025 Bagian XIV angka 4 menetapkan batas denda
keterlambatan sebagai persentase per hari "dari nilai Pendanaan
yang tercantum dalam perjanjian Pendanaan" — bukan dari sisa
pokok terutang. Penerima dana yang telah membayar sebagian besar
kewajibannya tetap dikenai denda atas nilai awal, dibatasi hanya
oleh plafon gabungan 100% (angka 5). Temuan ini dicatat sebagai
penguat dampak pada KEU-CELAH-01; sebagai objek tersendiri jalur
MA-nya lemah karena batu uji undang-undangnya tidak langsung.
Kekuatan bukti: 3.

## 4. Kandidat yang gugur pada verifikasi adversarial

- **KEU-CELAH-05 — Dugaan retroaktivitas kenaikan batas 2025.**
  SEOJK 19/2023 menjadwalkan batas konsumtif turun menjadi 0,1% per
  hari mulai 2026, tetapi SEOJK 19/2025 menetapkan kembali 0,3%/0,2%.
  Dugaan celah retroaktif gugur: batas yang berlaku ditentukan
  tanggal perjanjian pendanaan, sehingga perjanjian lama tetap
  tunduk pada SEOJK 2023 dan perubahan 2025 hanya berlaku ke depan.
- **KEU-CELAH-06 — Dugaan ketiadaan aturan penagihan pihak ketiga.**
  Gugur sebagai celah norma: POJK 22/2023 Pasal 60 mewajibkan surat
  peringatan, Pasal 61 mensyaratkan pihak ketiga berbentuk badan
  hukum berizin dengan tenaga penagih bersertifikasi dan
  menempatkan tanggung jawab dampak pada PUJK, Pasal 62 melarang
  ancaman, kekerasan, mempermalukan, tekanan fisik/verbal,
  penagihan kepada pihak selain konsumen, dan membatasi waktu
  Senin–Sabtu pukul 08.00–20.00 di alamat penagihan/domisili.
  Persoalan penagihan kasar di lapangan adalah persoalan penegakan
  dan pengawasan, bukan ketiadaan norma; jalur yang tepat adalah
  pengaduan dan penegakan, bukan uji materiil.

## 5. Penilaian jalur dan rekomendasi

Temuan terkuat adalah KEU-CELAH-01: objeknya jelas (Pasal 140 ayat
(3) POJK 40/2024 dan norma pelaksananya pada SEOJK 19/2025 Bagian
XIV), batu ujinya undang-undang (UU 12/2011, UU 21/2011, UU
4/2023), termohonnya tunggal (OJK), dan calon pemohonnya nyata
(penerima dana yang membayar manfaat ekonomi berdasarkan batas
SEOJK). Dossier lengkapnya disiapkan sebagai keluaran pilot ini.
KEU-CELAH-02 layak menjadi dossier kedua bila pengguna
menghendaki. KEU-CELAH-03 diarahkan ke advokasi harmonisasi.

## 6. Batas verifikasi pilot ini

- Teks POJK 40/2024 dibaca dari abstrak dan laman regulasi resmi
  OJK serta kutipan Pasal 140 yang konsisten pada beberapa sumber;
  naskah lengkap POJK 40/2024 dari JDIH OJK sebaiknya dibaca utuh
  sebelum dossier diajukan.
- POJK 11 Tahun 2024 tentang SLIK belum dibaca utuh; KEU-CELAH-03
  berstatus terverifikasi sebagian.
- Proses KPPU mengenai dugaan kartel suku bunga AFPI masih berjalan
  menurut siaran pers OJK 20 Mei 2025; hasilnya belum ada pada saat
  kajian ini ditulis dan tidak dijadikan dasar kesimpulan.

## Rujukan utama

- POJK 10/POJK.05/2022 (teks resmi OJK): Pasal 29, 102–104, 108.
- POJK 40 Tahun 2024: laman regulasi dan abstrak resmi OJK;
  Pasal 140.
- SEOJK 19/SEOJK.06/2025 (teks resmi OJK): Bagian VIII, XI, XIV.
- POJK 22 Tahun 2023: Pasal 60–62, 72–78, 121.
- UU 12/2011: Pasal 1 angka 2, Pasal 5, Pasal 7–8, Lampiran II.
- UU 21/2011 Pasal 8; UU 4/2023 (amanat POJK LPBBTI);
  UU 27/2022 Pasal 16, 20, 26, 65.
- Siaran pers OJK 20 Mei 2025 (SP 76/OJK/GKPB/V/2025) dan siaran
  pers peluncuran Roadmap LPBBTI 2023–2028 (SEOJK 19/2023).
