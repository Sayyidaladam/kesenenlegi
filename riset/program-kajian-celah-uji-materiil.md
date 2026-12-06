# Rancangan Program Kajian Celah Peraturan & Usulan Gugatan Uji Materiil

Disusun 6 Desember 2026 atas arah yang disampaikan pengguna:
legal tech Kesenen Legi dikembangkan untuk **mengkaji peraturan
perundang-undangan, menemukan celahnya, lalu mengusulkan gugatan
pengujian ke Mahkamah Agung atau Mahkamah Konstitusi**. Program ini
berbasis kajian meja; kontak eksternal diminimalkan dan hanya
dilakukan lewat kanal resmi atas persetujuan pengguna.

## 1. Tujuan dan keluaran

Program menghasilkan, untuk setiap peraturan yang dikaji:

1. **Temuan celah** yang terverifikasi pasal demi pasal, tercatat
   dalam `kajian-celah/temuan-celah.csv`.
2. **Dossier kajian** berisi analisis pertentangan norma, batu uji,
   penilaian kedudukan hukum (*legal standing*) calon pemohon, dan
   draf permohonan pengujian (templat di
   `kajian-celah/templat-dossier.md`).
3. **Keputusan pengajuan** oleh pengguna: dossier diterbitkan
   sebagai kajian akademik, diajukan oleh pemohon yang memiliki
   kedudukan hukum, atau disimpan sebagai bahan advokasi kebijakan.

Lab menyiapkan kajian dan draf. Pengajuan resmi ke pengadilan
adalah tindakan pemohon yang memiliki kedudukan hukum; lab tidak
mengklaim menjadi kuasa hukum dan hasil kajian bukan nasihat hukum.

## 2. Dua jalur pengujian norma

| Aspek | Mahkamah Konstitusi (MK) | Mahkamah Agung (MA) |
|---|---|---|
| Objek | Undang-undang | Peraturan perundang-undangan di bawah undang-undang (PP, Perpres, Perda, peraturan menteri/lembaga) |
| Batu uji | UUD 1945 | Undang-undang dan peraturan yang lebih tinggi (bukan UUD 1945) |
| Dasar kewenangan | Pasal 24C ayat (1) UUD 1945; Pasal 10 ayat (1) huruf a UU 24/2003 tentang MK | Pasal 24A ayat (1) UUD 1945; Pasal 31 UU 14/1985 tentang MA sebagaimana diubah UU 3/2009; Perma 1/2011 tentang Hak Uji Materiil |
| Pemohon | Pihak yang menganggap hak dan/atau kewenangan konstitusionalnya dirugikan: perorangan WNI, kesatuan masyarakat hukum adat, badan hukum publik/privat, lembaga negara (Pasal 51 ayat (1) UU MK) | Pihak yang menganggap haknya dirugikan: perorangan WNI, kesatuan masyarakat hukum adat, badan hukum publik/privat (Pasal 31A ayat (2) UU MA) |
| Pihak lawan | Tidak ada termohon; DPR dan Presiden memberi keterangan | Termohon: badan/pejabat pembentuk peraturan yang dipersoalkan |
| Akibat dikabulkan | Materi muatan dinyatakan bertentangan dengan UUD 1945 dan tidak mempunyai kekuatan hukum mengikat (Pasal 56–57 UU MK) | Peraturan dinyatakan tidak sah/tidak berlaku umum; pembentuk wajib mencabutnya, dan bila tidak dicabut dalam tenggat ketentuan itu kehilangan kekuatan hukum mengikat (Pasal 9 ayat (2) UU 12/2011 jo. Perma 1/2011) |

Syarat kerugian konstitusional di MK mengikuti rumusan Putusan MK
006/PUU-III/2005: (1) ada hak konstitusional pemohon dari UUD 1945;
(2) hak itu dianggap dirugikan oleh undang-undang yang diuji;
(3) kerugian bersifat khusus dan aktual, atau potensial yang
menurut penalaran wajar dapat dipastikan terjadi; (4) ada hubungan
sebab-akibat antara kerugian dan undang-undang; (5) bila permohonan
dikabulkan, kerugian tidak lagi terjadi. Rumusan serupa berlaku
untuk kerugian pada hak uji materiil di MA, termasuk hubungan
sebab-akibat (*causal verband*) dan hilangnya kerugian bila
peraturan dibatalkan.

## 3. Tipologi celah yang dicari

Setiap temuan dikodekan ke satu atau lebih jenis berikut:

- **C1 — Pertentangan vertikal:** materi muatan bertentangan dengan
  peraturan yang lebih tinggi (batu uji jelas). Jalur: MK bila
  objeknya undang-undang; MA bila di bawah undang-undang.
- **C2 — Pertentangan horizontal:** dua peraturan sederajat mengatur
  hal yang sama secara tidak konsisten.
- **C3 — Kekaburan norma:** frasa multitafsir atau tanpa batas
  (misalnya "dapat", "sewajarnya", "kepentingan umum" tanpa
  parameter) yang membuka kesewenangan.
- **C4 — Kekosongan hukum:** peristiwa atau kebutuhan warga yang
  nyata tidak diatur, atau diatur tanpa mekanisme pelaksana.
- **C5 — Delegasi melampaui kewenangan:** peraturan pelaksana
  mengatur hal yang tidak didelegasikan undang-undang induknya,
  atau menambah syarat/beban baru tanpa dasar delegasi.
- **C6 — Cacat formil pembentukan:** pembentukan tidak memenuhi
  ketentuan yang berlaku, termasuk partisipasi publik yang bermakna
  (*meaningful participation*) sebagaimana ditegaskan Putusan MK
  91/PUU-XVIII/2020.
- **C7 — Inkonsistensi internal:** definisi berubah antar-pasal,
  rujukan silang rusak, atau istilah sama bermakna beda.
- **C8 — Beban tidak proporsional:** pembatasan hak yang tidak
  memenuhi uji proporsionalitas (tujuan sah, kesesuaian, keperluan,
  keseimbangan) atau memperlakukan kelompok secara diskriminatif
  tanpa dasar yang cukup.

C1, C5, dan C6 adalah jenis yang paling langsung dapat dibawa ke
pengujian norma. C3, C4, dan C8 umumnya memerlukan konstruksi
argumentasi tambahan (tafsir konstitusional, kerugian potensial).
C2 dan C7 sering lebih tepat menjadi bahan usulan harmonisasi,
kecuali bila menimbulkan pertentangan dengan norma yang lebih
tinggi.

## 4. Korpus dan skema data

Sumber korpus hanya sumber resmi: peraturan.go.id, JDIH kementerian
dan pemerintah daerah, serta Direktori Putusan MA dan situs MK
untuk preseden. Setiap peraturan dicatat dengan: jenis, nomor,
tahun, judul, tanggal pengundangan, status (berlaku/diubah/dicabut),
dan tautan sumber resmi. Teks pasal diekstraksi apa adanya;
ringkasan tidak menggantikan teks resmi.

Temuan dicatat satu baris per celah dalam
`kajian-celah/temuan-celah.csv` dengan kolom: `kode_temuan`,
`peraturan`, `pasal_objek`, `jenis_celah`, `batu_uji`,
`pasal_pembanding`, `uraian_pertentangan`, `dampak_warga`,
`jalur` (MK/MA/harmonisasi), `kekuatan_bukti` (1–5),
`calon_pemohon`, `status`, dan `sumber`. Setiap temuan wajib
menyebut pasal pembanding yang terverifikasi; temuan tanpa pasal
pembanding tidak naik ke dossier.

## 5. Alur kerja

1. **Pemilihan target.** Bidang dipilih dari masalah warga yang
   nyata (korpus kasus nyata dan taksonomi lab adalah sumber
   awalnya), lalu peraturan yang mengatur bidang itu dipetakan
   hierarkinya.
2. **Deteksi kandidat.** Pencocok semantik lab dipakai untuk
   menemukan pasal-pasal pembanding yang berpotensi bertentangan
   (kemiripan topik tinggi, rumusan berbeda), ditambah pemeriksaan
   kaidah: delegasi, definisi, dan rujukan silang.
3. **Verifikasi adversarial.** Setiap kandidat diuji balik: apakah
   pertentangan itu nyata setelah membaca konteks pasal, penjelasan,
   dan peraturan terkait? Apakah sudah ada putusan yang
   menyelesaikannya? Temuan yang gugur dicatat sebagai gugur,
   bukan dihapus diam-diam.
4. **Penilaian jalur dan standing.** Tentukan jalur MK/MA/
   harmonisasi, rumuskan kerugian menurut lima syarat di atas,
   dan nilai calon pemohon yang paling tepat.
5. **Penyusunan dossier.** Gunakan templat dossier: identitas
   peraturan, pasal objek, batu uji, uraian pertentangan, kerugian,
   preseden, dan petitum usulan.
6. **Keputusan pengguna.** Dossier diterbitkan sebagai kajian,
   diajukan oleh pemohon ber-standing, atau disimpan. Tidak ada
   pengajuan dan tidak ada kontak ke pihak mana pun tanpa keputusan
   pengguna.
7. **Pemantauan.** Bila diajukan, jalannya perkara dan putusannya
   dicatat kembali ke temuan; bila diterbitkan sebagai kajian,
   tanggapan publik dicatat sebagai bahan kajian berikutnya.

## 6. Skor prioritas target

Target diprioritaskan dengan skor gabungan: kejelasan pertentangan
dengan batu uji, besarnya dampak bagi warga, ketersediaan pemohon
ber-standing, dukungan preseden putusan, dan kebaruan isu (belum
pernah diputus). Skor dicatat pada kolom `kekuatan_bukti` dan
alasan prioritas ditulis pada dossier, agar pilihan target dapat
diaudit kembali.

## 7. Kaitan dengan aset lab yang sudah ada

- **Taksonomi masalah hukum** memetakan masalah warga ke forum;
  program ini menambah satu forum di ujungnya: pengujian norma.
  Sub-isu yang berulang muncul di korpus kasus nyata adalah sinyal
  awal bidang target.
- **Pencocok semantik** (embedding lokal, teks tidak meninggalkan
  server) dipakai ulang untuk pencocokan pasal pembanding.
- **Korpus kasus nyata** menyediakan bukti dampak warga yang
  dibutuhkan argumentasi kerugian.
- **Glosarium** menjaga istilah program (batu uji, kedudukan hukum,
  hak uji materiil) konsisten berbahasa Indonesia.

## 8. Etika dan batas kejujuran

- Setiap klaim pertentangan wajib menunjuk pasal objek dan pasal
  pembanding dari teks resmi; tidak mengarang bunyi pasal.
- Dossier adalah kajian akademik, bukan nasihat hukum dan bukan
  janji hasil perkara.
- Nama dan data pribadi warga dari korpus kasus tidak masuk
  dossier; dampak warga diuraikan secara teranonimkan.
- Pengajuan gugatan adalah keputusan pemohon ber-standing;
  lab tidak menghubungi pengadilan, pembentuk peraturan, atau
  pihak mana pun tanpa persetujuan pengguna.
- Putusan yang menolak argumentasi dicatat apa adanya dan menjadi
  bahan perbaikan metodologi.

## 9. Peta jalan bertahap

- **Fase 0 — Rancangan (dokumen ini).** Metodologi, skema data,
  templat dossier.
- **Fase 1 — Korpus pilot.** Satu bidang dipilih pengguna;
  peraturan bidang itu dikumpulkan dan dipetakan hierarkinya.
- **Fase 2 — Kajian pilot.** Deteksi dan verifikasi celah pada
  korpus pilot; satu dossier lengkap dihasilkan sebagai bukti
  konsep.
- **Fase 3 — Keputusan pengajuan.** Pengguna memutuskan: terbitkan
  kajian, ajukan lewat pemohon ber-standing, atau simpan.
- **Fase 4 — Pemantauan dan perluasan.** Hasil fase 3 dicatat;
  bidang berikutnya dipilih dari skor prioritas.

## Rujukan

- Pasal 24A ayat (1) dan Pasal 24C ayat (1) UUD 1945.
- UU 24/2003 tentang Mahkamah Konstitusi, Pasal 10, 51, 56, 57.
- UU 14/1985 tentang Mahkamah Agung jo. UU 3/2009, Pasal 31, 31A.
- UU 12/2011 tentang Pembentukan Peraturan Perundang-undangan
  jo. UU 13/2022, Pasal 7, 8, 9.
- Perma 1/2011 tentang Hak Uji Materiil.
- Putusan MK 006/PUU-III/2005 (syarat kerugian konstitusional) dan
  Putusan MK 91/PUU-XVIII/2020 (partisipasi bermakna).
- Prosedur berperkara hak uji materiil, Kepaniteraan MA:
  https://kepaniteraan.mahkamahagung.go.id/id/prosedur-berperkara/hak-uji-materiil-ppu?view=article&
