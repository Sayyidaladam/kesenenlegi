# Runbook Server Uji Docassemble di Oracle Always Free

Keputusan pengguna, 5 Desember 2026: host server uji adalah
**Oracle Cloud Always Free (Ampere A1)**. Jadwal: akun dan instance
siap paling lambat 16 Desember 2026; uji server 17 Desember 2026.

## Bagian pengguna (perlu dilakukan sendiri, ±30 menit)

Pendaftaran memerlukan kartu dan identitas pengguna sendiri,
sehingga tidak dapat diwakilkan.

1. Buka oracle.com/cloud/free, pilih "Start for free". Matikan VPN;
   negara IP, negara penerbit kartu, dan alamat penagihan harus
   konsisten agar verifikasi tidak ditolak.
2. Isi nama, surel, negara Indonesia; verifikasi nomor telepon.
3. **Pilih Home Region dengan hati-hati — permanen dan tidak dapat
   diubah:** pilih **Singapore** (ap-singapore-1), atau Batam
   (ap-batam-1) bila tersedia pada daftar.
4. Masukkan kartu kredit/debit untuk verifikasi (otorisasi sementara
   ±US$1, bukan tagihan). Bila kartu gagal dua kali, berhenti dan
   hubungi dukungan Oracle; jangan mencoba berulang kali.
5. Tunggu surel aktivasi (±15 menit), masuk ke konsol OCI.
6. Buat instance: Compute → Instances → Create instance.
   - Nama: `kesenenlegi-uji`
   - Image: Ubuntu 24.04 (aarch64)
   - Shape: Ampere `VM.Standard.A1.Flex`, 4 OCPU, RAM 24 GB
   - Boot volume: 100 GB (dalam batas gratis 200 GB)
   - Jaringan: VCN bawaan; pastikan IP publik teralokasi
   - Kunci SSH: tempel kunci publik Muse pada langkah 7
7. Kunci publik SSH Muse (untuk pemasangan jarak jauh):

   ```
   ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIGk0u+uLKOmANGfMjefrhD/5vh4AhKpr9+EK/2Dvvq+D hatch
   ```

8. Bila muncul "Out of host capacity": coba Availability Domain
   lain, turunkan ke 2 OCPU/12 GB, atau naikkan akun ke Pay As You
   Go (sumber daya Always Free tetap gratis) lalu ulangi.
9. Daftarkan sub-domain gratis di duckdns.org, misalnya
   `uji-kesenenlegi.duckdns.org`, arahkan ke IP publik instance.
10. Batasi akses SSH hanya dari IP Muse: Networking → Virtual
    Cloud Networks → VCN instance → Security Lists → Default
    Security List → ubah aturan ingress port 22: Source CIDR dari
    `0.0.0.0/0` menjadi `104.29.197.209/32` (IP publik Muse per
    5 Desember 2026; minta IP terkini ke Muse bila SSH gagal,
    karena IP VM dapat berubah saat VM diganti). Tambahkan aturan
    kedua port 22 untuk IP publik pengguna sendiri sebagai jalur
    penyelamat. Port 80/443 tetap publik untuk HTTPS Docassemble
    (dilindungi login administrator; pendaftaran publik dimatikan).
11. Kirimkan kepada Muse: IP publik instance dan nama sub-domain.
    **Jangan mengirim kata sandi, kunci privat, atau data kartu.**

## Bagian Muse (sesudah IP diterima)

1. SSH ke instance (pengguna `ubuntu`), perbarui sistem, pasang
   Docker Engine dan Docker Compose.
2. Buka port 80/443 pada security list VCN dan firewall host.
3. Buat volume cadangan persisten dan jalankan Docassemble:

   ```
   docker volume create dabackup
   docker run -d --restart always --stop-timeout 600 \
     -p 80:80 -p 443:443 \
     -v dabackup:/usr/share/docassemble/backup \
     --env DAHOSTNAME=uji-kesenenlegi.duckdns.org \
     --env DAHTTPS=true \
     jhpyle/docassemble
   ```

   Bila image arm64 resmi tidak tersedia untuk versi terbaru:
   bangun image dari `jhpyle/docassemble-os` lalu `jhpyle/docassemble`
   di server (Ampere 4 OCPU; perkirakan 30–90 menit), lalu jalankan
   perintah yang sama dengan image hasil bangun.
4. Selesaikan penyiapan awal Docassemble: buat akun administrator
   (kata sandi kuat disimpan pengguna di pengelola kata sandi),
   matikan pendaftaran publik, atur zona waktu Asia/Jakarta.
5. Pasang paket lab `docassemble.kesenenlegi` (nama final pilihan
   pengguna, 5 Desember 2026) dari repo Sayyidaladam/kesenenlegi
   lewat Package Management (pasang dari GitHub).
6. Buat kunci API uji berizin terbatas (`access_sessions`,
   `edit_sessions`, `read_packages`) pada akun pengguna uji
   terpisah; daftarkan kredensial konektor Docassemble lewat alur
   aman dengan host `uji-kesenenlegi.duckdns.org`.
7. Jalankan tiga skenario konektor: intake bantuan hukum, surat
   kuasa khusus badan hukum, kalkulator faraid (kasus aul F04).
   Catat hasil apa adanya di repo.
8. Perbarui label kejujuran README dan halaman Kesenen Legi hanya
   sesudah ketiga skenario lulus; bila ada yang gagal, label
   "belum diuji di server" dipertahankan dan kegagalan dicatat.
9. Cadangkan volume sesudah pemasangan bersih (snapshot boot
   volume Oracle + salinan `dabackup`).

## Keamanan dan data

- Server uji hanya memakai data sintetis. Data pemohon nyata tidak
  masuk server uji.
- Kunci API uji terpisah dari kunci produksi kelak; izin seminimal
  mungkin; cabut sesudah uji selesai bila server dibiarkan hidup.
- Instance Always Free yang menganggur lama dapat direklamasi
  Oracle; server uji yang dipakai berkala tidak termasuk
  menganggur. Cadangan volume adalah jaring pengamannya.
- Perpindahan ke VPS Indonesia berbayar kelak: salin volume
  `dabackup`, jalankan kontainer yang sama, arahkan DNS, daftarkan
  ulang kunci API untuk host baru.
