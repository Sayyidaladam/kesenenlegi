# Bahan Keputusan: Host Server Uji Docassemble

Disiapkan 5 Desember 2026 untuk keputusan pada **Rabu, 16 Desember
2026**, dengan uji server dijadwalkan **17 Desember 2026**.

**Keputusan pengguna, 5 Desember 2026: Oracle Cloud Always Free
(Ampere A1) untuk uji server.** Pelaksanaan mengikuti
`riset/runbook-server-uji-oracle.md`. Keputusan
ini membuka tiga hal yang tertahan: pendaftaran kunci API konektor
Docassemble (host terikat permanen pada pendaftaran), penetapan nama
paket final, dan pengujian tiga wawancara (intake, surat kuasa
khusus, kalkulator faraid) di server nyata.

## Kebutuhan teknis

- Docassemble berjalan sebagai satu kontainer Docker
  (`jhpyle/docassemble`) berisi NGINX, uWSGI, PostgreSQL, Redis,
  RabbitMQ, dan Celery. Dokumentasi resmi menganjurkan Docker,
  termasuk untuk produksi.
- Kebutuhan minimum: **RAM 4 GB, disk 40 GB**; operasi normal
  memakai 800–900 MB RAM, tetapi pembaruan perangkat lunak dapat
  melonjak jauh di atas itu.
- Penyimpanan persisten wajib disiapkan sebelum pembaruan apa pun:
  volume Docker untuk cadangan, atau penyimpanan objek kompatibel
  S3. Tanpa itu, data hilang saat kontainer diganti.
- HTTPS dengan domain sendiri diperlukan agar server uji realistis
  dan dapat dibuka peserta uji pengguna dari luar.
- Pencocok semantik issue spotting (model ONNX ±120 MB) dirancang
  berjalan lokal di server yang sama; RAM 8 GB memberi ruang nyaman
  untuk keduanya.

## Pilihan host

Harga dibaca 5 Desember 2026 dari perbandingan harga resmi provider
per 7 November 2026; periksa ulang sebelum membayar.

### A. VPS Indonesia — Biznet Gio NEO Lite (dianjurkan)

- MS 4.2: 2 vCPU, RAM 4 GB, SSD 60 GB — **Rp139.000/bulan**;
  MM 8.4: 4 vCPU, RAM 8 GB — **Rp269.000/bulan** (promo).
- Data center di Indonesia: latensi terendah untuk peserta uji
  pengguna Indonesia dan residensi data di dalam negeri, selaras
  dengan kehati-hatian UU PDP untuk data intake bantuan hukum.
- Pembayaran rupiah; snapshot berbayar per GB.

### B. VPS Singapura — Vultr / DigitalOcean / Lightsail

- Vultr Regular: 2 vCPU, RAM 4 GB, SSD 80 GB — **US$20/bulan**;
  DigitalOcean Basic 4 GiB — US$24/bulan; AWS Lightsail 4 GB —
  US$24/bulan (tersedia juga region Jakarta).
- Ekosistem tutorial dan snapshot matang; data berada di luar
  Indonesia (kecuali Lightsail Jakarta), sehingga untuk data
  pemohon nyata kelak perlu penilaian residensi tersendiri.

### C. VM Muse (Docker lokal)

- Tanpa biaya tambahan dan dekat dengan konektor.
- Keadaan teramati 5 Desember 2026: Docker belum terpasang di VM
  ini; upaya pemasangan sebelumnya dihentikan dan tidak dilanjutkan,
  dan tidak ada server uji yang terpasang atau terverifikasi.
  Memori bebas VM juga sempit (±0,8 GB tersedia dari 7,9 GB saat
  diperiksa), di bawah anjuran 4 GB untuk Docassemble.
- Kesimpulan: pilihan ini tidak siap untuk jadwal 17 Desember 2026.

### D. Hosting terkelola Docassemble

- Layanan seperti xCloud memasang image resmi Docassemble dengan
  HTTPS dan cadangan tanpa mengelola Docker sendiri.
- Paling cepat, tetapi kendali atas konfigurasi dan residensi data
  paling kecil; biaya dan ketersediaan region perlu diperiksa
  langsung ke penyedia.

## Pilihan gratis (ditambahkan 5 Desember 2026 atas permintaan pengguna)

### E. Oracle Cloud Always Free — Ampere A1 (gratis, dianjurkan untuk uji)

- **2 OCPU ARM + RAM 12 GB + penyimpanan ±200 GB, gratis selamanya**
  (bukan uji coba 12 bulan), cukup jauh di atas kebutuhan
  Docassemble dan pencocok semantik. Koreksi 5 Desember 2026:
  alokasi Always Free Ampere diturunkan Oracle dari 4 OCPU/24 GB
  menjadi 2 OCPU/12 GB sejak Juni 2026; rekomendasi tidak berubah.
- Syarat: pendaftaran memerlukan kartu kredit/debit untuk verifikasi
  identitas (otorisasi sementara ±US$1, bukan tagihan); sumber daya
  Always Free tidak ditagih selama tetap dalam batas gratis.
- **Region rumah permanen** dan tidak dapat diubah sesudah
  pendaftaran: **Singapore West (ap-singapore-2)**, diputuskan
  5 Desember 2026 saat pendaftaran menampilkan opsi Singapore dan
  Singapore West — region yang lebih baru itu antrean kapasitas
  Ampere gratisnya jauh lebih sepi daripada Singapore lama
  (ap-singapore-1), dengan latensi ke Indonesia yang sama.
- Risiko nyata: kapasitas Ampere gratis sering penuh ("out of
  capacity") pada akun baru; jalan keluarnya mencoba domain
  ketersediaan lain, menurunkan ukuran, atau menaikkan akun ke
  Pay As You Go (sumber daya Always Free tetap gratis).
- ARM64: dokumentasi Docassemble memuat bagian dukungan ARM, tetapi
  image standar historisnya dibangun untuk amd64; bila image arm64
  resmi untuk versi terbaru tidak tersedia, image perlu dibangun
  sendiri di server (berjam-jam pada prosesor lambat, lebih cepat
  di Ampere). Verifikasi langkah ini pada hari pemasangan.
- Instance gratis yang menganggur lama dapat direklamasi Oracle;
  server uji yang aktif dipakai tidak termasuk menganggur.

### F. Laptop pengguna + Cloudflare Tunnel (gratis, cadangan)

- Docassemble berjalan di Docker pada laptop/PC pengguna; Cloudflare
  Tunnel memberi alamat HTTPS publik tanpa membuka port.
- Gratis sepenuhnya, tetapi server hanya hidup selama laptop
  menyala dan terhubung; cocok sebagai cadangan uji 17 Desember
  bila kapasitas Oracle penuh, tidak cocok sebagai host demo publik.

### G. Pilihan gratis yang tidak memenuhi syarat

- Google Cloud e2-micro Always Free dan AWS/Azure free tier:
  RAM ±1 GB, di bawah kebutuhan minimum 4 GB.
- Hugging Face Spaces (Docker gratis): penyimpanan tidak persisten
  dan ruang tidur saat tidak aktif; data sesi hilang saat restart,
  sehingga tidak layak menjadi host yang terikat pada pendaftaran
  kunci API konektor.
- GitHub Codespaces: kuota jam terbatas dan bersifat lingkungan
  pengembangan, bukan server publik persisten.

Domain untuk pilihan gratis: sub-domain gratis DuckDNS cukup untuk
uji server; domain lab berbayar (misalnya `kesenenlegi.id`) tetap
dianjurkan sebelum demo publik.

## Rekomendasi

**Untuk uji server 17 Desember 2026: Pilihan E, Oracle Cloud Always
Free Ampere A1** (gratis), dengan Pilihan F sebagai cadangan bila
kapasitas penuh. **Untuk demo publik dan pemakaian berkelanjutan
sesudah uji lulus: Pilihan A, Biznet Gio NEO Lite MM 8.4 (RAM 8 GB,
Rp269.000/bulan)** dengan domain lab sendiri, karena data berada di
Indonesia dan layanannya tidak bergantung pada kebijakan tingkat
gratis pihak ketiga. Perpindahan dari Oracle ke VPS berbayar cukup
dengan memindahkan volume cadangan Docassemble dan mengarahkan DNS;
kunci API konektor perlu didaftarkan ulang untuk host baru.

Domain: daftarkan satu domain lab (misalnya `kesenenlegi.id` bila
tersedia) dan pakai sub-domain `uji.kesenenlegi.id` untuk server
uji serta `lab.kesenenlegi.id` kelak untuk demo. Nama domain final
adalah keputusan pengguna.

## Rencana pelaksanaan 16–17 Desember 2026

1. **16 Desember — keputusan dan penyediaan:** pengguna memilih
   host dan domain; buat VPS, arahkan DNS, pasang Docker.
2. Jalankan kontainer Docassemble dengan volume cadangan
   persisten; pasang HTTPS (Let's Encrypt melalui reverse proxy);
   buat akun administrator; matikan pendaftaran publik.
3. Tetapkan nama paket final (usulan selama ini:
   `docassemble.kesenenlegi`, keputusan pengguna 5 Desember 2026) dan pasang paket dari repo
   kesenenlegi.
4. Buat kunci API uji berizin terbatas (`access_sessions`,
   `edit_sessions`, `read_packages`) dan daftarkan kredensial
   konektor lewat alur aman (host terikat pada pendaftaran — inilah
   alasan keputusan host harus mendahului).
5. **17 Desember — uji server:** jalankan tiga skenario konektor
   (intake bantuan hukum, surat kuasa khusus badan hukum,
   kalkulator faraid kasus aul F04) dan catat hasil apa adanya.
6. Perbarui label kejujuran di README dan halaman Kesenen Legi
   **hanya sesudah** uji server benar-benar lulus; bila gagal,
   label "belum diuji di server" dipertahankan dan kegagalan
   dicatat sebagai temuan.
7. Tetapkan kebijakan retensi sesi uji: sesi uji hanya memakai data
   sintetis; sesi produksi kelak memerlukan kebijakan retensi dan
   penghapusan tersendiri sebelum pemohon nyata dilayani.

## Risiko dan catatan

- Server uji yang terbuka ke internet adalah permukaan serangan:
  kata sandi administrator kuat, pendaftaran publik mati, kunci
  API berizin terbatas dan terpisah dari kunci produksi kelak.
- Data intake adalah data pribadi sensitif. Server uji hanya untuk
  data sintetis; jangan menyalin sesi nyata ke server uji.
- Biaya berjalan ±Rp139–269 ribu per bulan di luar domain
  (±Rp150–200 ribu per tahun untuk .id, periksa harga registrar).
- Keputusan yang dibutuhkan pengguna: pilihan host (A/B/D), nama
  domain, dan nama paket final. Keputusan dapat diambil sekarang
  atau pada 16 Desember 2026; bahan ini berlaku untuk keduanya.
