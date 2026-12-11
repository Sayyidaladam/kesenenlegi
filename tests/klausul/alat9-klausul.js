// ===== Alat 9: Pemeriksa Klausul Perjanjian =====
// Fungsi murni — cermin persis tests/klausul/klausul_reference.py.
// Pemeriksaan pola kata/frasa lokal, bukan penilaian hukum. Diuji harness
// diferensial (nol mismatch) atas suite kurasi + variasi generate.
const KL_MIN_PANJANG = 100;
const KL_KAIDAH = [{"id": "A1", "daftar": "pinjol", "nama": "Bunga/manfaat ekonomi dan batas OJK", "tingkat": "tinggi", "dasar": "POJK 40/2024 Pasal 140 ayat (1)-(3) jo. SEOJK 19/SEOJK.06/2025 Romawi XIV angka 3 (batas per hari kalender menurut jenis dan tenor)", "penjelasan": "Perjanjian menyebut bunga/manfaat ekonomi atau komponen biayanya. Hitung total manfaat ekonomi dibagi nilai pendanaan dan tenor hari, lalu bandingkan dengan batas OJK (konsumtif 0,3%/hari tenor ≤6 bulan, 0,2%/hari tenor >6 bulan). Biaya meterai, pajak, dan tanda tangan elektronik bersertifikat dikecualikan dari hitungan.", "frasa": ["bunga keterlambatan", "bunga pinjaman", "suku bunga", "bunga per hari", "bunga per bulan", "persen per hari", "per hari kalender", "dikenai bunga", "biaya layanan", "biaya administrasi", "biaya platform", "fee platform", "ujrah", "margin pendanaan"]}, {"id": "A2", "daftar": "pinjol", "nama": "Denda keterlambatan dan batas total 100%", "tingkat": "tinggi", "dasar": "SEOJK 19/SEOJK.06/2025 Romawi XIV angka 4-5; penagihan POJK 22/2023 Pasal 62 ayat (2)", "penjelasan": "Ada denda keterlambatan. Batas denda memakai persentase harian yang sama dengan manfaat ekonomi dari nilai pendanaan, dan total manfaat ekonomi + denda tidak boleh melebihi 100% nilai pendanaan. Denda yang dihitung dari total tagihan yang membengkak patut dipersoalkan.", "frasa": ["denda keterlambatan", "denda telat bayar", "denda per hari", "biaya keterlambatan", "denda berbunga", "bunga atas denda", "denda tanpa batas", "late fee", "penalti keterlambatan"]}, {"id": "A3", "daftar": "pinjol", "nama": "Biaya tersembunyi/tidak transparan", "tingkat": "tinggi", "dasar": "POJK 22/2023 Pasal 29-33 dan Pasal 45; POJK 40/2024 Pasal 144-145 (rincian wajib perjanjian pendanaan)", "penjelasan": "Ada biaya yang tidak jelas angkanya atau ditentukan kemudian. Penyelenggara wajib menyampaikan biaya dan simulasi secara jelas sebelum penandatanganan. Periksa apakah dana yang diterima sama dengan nilai pendanaan dan apakah rincian biayanya lengkap.", "frasa": ["biaya lain-lain", "biaya tambahan yang akan ditentukan kemudian", "biaya sesuai kebijakan perusahaan", "dapat dikenakan biaya sewaktu-waktu", "potongan di muka", "biaya penagihan", "biaya provisi", "processing fee", "service charge", "convenience fee"]}, {"id": "A4", "daftar": "pinjol", "nama": "Klausul baku yang dilarang", "tingkat": "tinggi", "dasar": "UU 8/1999 Pasal 18 ayat (1)-(3); POJK 22/2023 Pasal 46 ayat (2)", "penjelasan": "Klausul baku tertentu dilarang dan dinyatakan batal demi hukum, antara lain pengalihan tanggung jawab pelaku usaha, kuasa tindakan sepihak, pembatasan hak menggugat, dan ketundukan pada perubahan sepihak. Format baku itu sendiri tidak dilarang; yang dilarang isinya.", "frasa": ["tidak bertanggung jawab", "membebaskan dari segala tanggung jawab", "risiko sepenuhnya ditanggung pengguna", "kuasa penuh", "kuasa mutlak", "konsumen wajib membuktikan", "beban pembuktian pada pengguna", "keputusan penyelenggara bersifat final", "keputusan perusahaan bersifat final", "melepaskan hak menggugat", "tidak dapat mengajukan keberatan"]}, {"id": "A5", "daftar": "pinjol", "nama": "Akses data pribadi dan kontak", "tingkat": "tinggi", "dasar": "UU 27/2022 Pasal 16 dan Pasal 20; SEOJK 19/SEOJK.06/2025 Bagian VIII (kontak darurat hanya konfirmasi keberadaan); POJK 22/2023 Pasal 22 dan Pasal 62 ayat (2)", "penjelasan": "Perjanjian meminta akses kontak, galeri, lokasi, atau data lain. Kontak darurat hanya boleh dihubungi untuk konfirmasi keberadaan dengan persetujuan pemilik kontak, bukan untuk penagihan. Periksa tujuan dan batas setiap izin akses.", "frasa": ["akses kontak", "mengakses seluruh kontak", "daftar kontak", "kontak darurat akan ditagih", "akses galeri", "mengakses galeri", "akses lokasi setiap saat", "mengakses sms", "membagikan data ke pihak ketiga mana pun", "persetujuan ini tidak dapat ditarik", "data dapat digunakan untuk tujuan apa pun", "izin akses wajib diberikan"]}, {"id": "A6", "daftar": "pinjol", "nama": "Perubahan/pengakhiran sepihak oleh penyelenggara", "tingkat": "tinggi", "dasar": "UU 8/1999 Pasal 18 ayat (1) huruf g; POJK 22/2023 Pasal 46 ayat (2) huruf f-g dan Pasal 49-50", "penjelasan": "Penyelenggara menyatakan berhak mengubah syarat atau mengakhiri perjanjian sepihak. Perubahan yang memengaruhi perjanjian wajib diinformasikan paling lambat 30 hari kerja sebelum berlaku dan konsumen yang tidak menyetujui berhak mengakhiri penggunaan.", "frasa": ["berhak mengubah", "mengubah sewaktu-waktu", "berhak mengakhiri", "mengakhiri sewaktu-waktu", "tanpa pemberitahuan terlebih dahulu", "perubahan berlaku sejak diumumkan", "dianggap menyetujui bila tetap menggunakan", "seluruh utang seketika jatuh tempo", "tanpa hak keberatan"]}, {"id": "A7", "daftar": "pinjol", "nama": "Pilihan forum dan penyelesaian sengketa", "tingkat": "sedang", "dasar": "UU 8/1999 Pasal 45 dan Pasal 23; POJK 22/2023 Pasal 46 ayat (2) huruf k-l", "penjelasan": "Sengketa diarahkan ke forum tertentu. Pilihan forum domisili perusahaan tidak otomatis batal, tetapi klausul yang menutup BPSK, LAPS Sektor Jasa Keuangan, atau pengadilan tempat kedudukan konsumen, atau membatasi bukti, patut dipersoalkan.", "frasa": ["pengadilan negeri jakarta", "domisili hukum", "hukum negara asing berlaku", "arbitrase di luar negeri", "dilarang mengajukan gugatan kelompok", "biaya sengketa sepenuhnya ditanggung konsumen", "melepaskan hak mengajukan ke bpsk"]}, {"id": "B1", "daftar": "kerja", "nama": "Masa percobaan", "tingkat": "tinggi", "dasar": "UU 13/2003 Pasal 58 (PKWT tanpa masa percobaan) dan Pasal 60 (PKWTT paling lama 3 bulan, upah tidak di bawah upah minimum); PP 35/2021 Pasal 12. Padanan UU 27/2026 belum terverifikasi utuh", "penjelasan": "Ada masa percobaan. PKWT tidak boleh mensyaratkan masa percobaan (batal demi hukum bila disyaratkan); PKWTT paling lama 3 bulan dan upah selama percobaan tidak boleh di bawah upah minimum.", "frasa": ["masa percobaan", "masa probation", "probation", "masa uji coba"]}, {"id": "B2", "daftar": "kerja", "nama": "Upah, potongan, dan denda upah", "tingkat": "tinggi", "dasar": "UU 13/2003 jo. UU 6/2023 Pasal 88A dan Pasal 88E ayat (2); PP 36/2021 Pasal 59-65", "penjelasan": "Perjanjian mengatur upah/potongan/denda. Pengusaha dilarang membayar upah lebih rendah dari upah minimum; denda hanya boleh bila diatur tegas dalam perjanjian kerja, peraturan perusahaan, atau PKB, dan pemotongan dibatasi. Bandingkan angka upah dengan upah minimum wilayahmu.", "frasa": ["upah pokok", "gaji pokok", "potongan gaji", "pemotongan upah", "gaji ditahan", "seluruh gaji ditahan", "upah dibayar bila perusahaan mampu", "denda keterlambatan sebesar gaji"]}, {"id": "B3", "daftar": "kerja", "nama": "Lembur dan upah lembur", "tingkat": "tinggi", "dasar": "UU 13/2003 jo. UU 6/2023 Pasal 78; PP 35/2021 Pasal 26-28 (batas 4 jam/hari dan 18 jam/minggu, wajib upah lembur)", "penjelasan": "Ada ketentuan lembur. Lembur memerlukan persetujuan pekerja dan perintah pengusaha, dibatasi 4 jam per hari dan 18 jam per minggu di luar hari istirahat/libur resmi, dan wajib dibayar upah lembur. Klausul gaji all-in yang menghapus upah lembur patut dipersoalkan.", "frasa": ["upah lembur", "kerja lembur", "lembur tidak dibayar", "lembur sudah termasuk gaji", "gaji all-in", "all-in termasuk lembur", "lembur diganti cuti", "wajib lembur kapan pun diminta"]}, {"id": "B4", "daftar": "kerja", "nama": "PHK sepihak", "tingkat": "tinggi", "dasar": "UU 13/2003 jo. UU 6/2023 Pasal 151, 153, 154A, 156; PP 35/2021 Pasal 37; UU 27/2026 Pasal 228 menurut korpus lab", "penjelasan": "Perusahaan menyatakan dapat memutus hubungan kerja sepihak. PHK wajib melalui pemberitahuan maksud dan alasan serta perundingan, dan mewajibkan pesangon dan/atau penghargaan masa kerja dan penggantian hak. Klausul melepaskan hak pesangon patut dipersoalkan.", "frasa": ["pemutusan hubungan kerja sepihak", "phk sepihak", "diberhentikan sewaktu-waktu", "mengakhiri hubungan kerja sewaktu-waktu", "tanpa pesangon", "melepaskan hak atas pesangon", "keputusan phk final", "phk tanpa pemberitahuan", "langsung dipecat"]}, {"id": "B5", "daftar": "kerja", "nama": "Ikatan dinas dan denda pengunduran diri", "tingkat": "tinggi", "dasar": "UU 13/2003 Pasal 162 (pengunduran diri) dan Pasal 62 (ganti rugi PKWT putus dini); PP 36/2021 Pasal 59-65 (denda dan pemotongan); KUHPerdata Pasal 1337", "penjelasan": "Ada ikatan dinas atau denda resign. Periksa empat hal: ada pelatihan/biaya riil terdokumentasi, angka proporsional dan menyusut mengikuti sisa masa, lama ikatan wajar, dan pemotongan upah menghormati batas 50% serta lantai upah minimum.", "frasa": ["ikatan dinas", "denda pengunduran diri", "denda resign", "ganti rugi pelatihan", "wajib membayar denda", "training bond", "dilarang resign", "penalti berhenti", "ijazah ditahan sebagai jaminan"]}, {"id": "B6", "daftar": "kerja", "nama": "Kerahasiaan dan larangan bersaing", "tingkat": "sedang", "dasar": "UU 30/2000 Pasal 3 dan Pasal 13 (rahasia dagang); KUHPerdata Pasal 1337", "penjelasan": "Ada kewajiban rahasia atau larangan bekerja di tempat lain. NDA atas rahasia dagang sejati umumnya dapat ditegakkan; larangan bersaing menyeluruh tanpa batas waktu, wilayah, dan kompensasi jauh lebih rapuh. Larangan melapor ke instansi patut dipersoalkan.", "frasa": ["menjaga kerahasiaan", "larangan bersaing", "non-compete", "non compete", "tidak boleh bekerja di perusahaan sejenis", "dilarang membicarakan gaji", "dilarang melaporkan pelanggaran", "kerahasiaan berlaku selama-lamanya"]}, {"id": "B7", "daftar": "kerja", "nama": "Perubahan sepihak oleh perusahaan", "tingkat": "tinggi", "dasar": "UU 13/2003 Pasal 55 (perjanjian kerja tidak dapat ditarik kembali dan/atau diubah kecuali atas persetujuan para pihak)", "penjelasan": "Perusahaan menyatakan berhak mengubah isi perjanjian, jabatan, upah, atau penempatan sepihak. Pasal 55 melarang perubahan sepihak atas perjanjian kerja; perubahan memerlukan persetujuan para pihak, lazimnya adendum tertulis.", "frasa": ["berhak mengubah", "mengubah sepihak", "perubahan sepihak", "mutasi sepihak", "gaji dapat diturunkan", "dianggap disetujui bila pekerja tetap bekerja", "adendum sepihak", "kebijakan perusahaan yang berlaku"]}, {"id": "B8", "daftar": "kerja", "nama": "Jenis perjanjian PKWT/PKWTT dan kompensasi", "tingkat": "tinggi", "dasar": "UU 13/2003 jo. UU 6/2023 Pasal 56-59 dan Pasal 61A; PP 35/2021 Pasal 8 dan Pasal 15-17; UU 27/2026 Pasal 82, 85, 88 menurut korpus lab (total PKWT berbeda antarrezim)", "penjelasan": "Perjanjian menyebut PKWT/kontrak. PKWT hanya untuk pekerjaan tertentu yang selesai dalam waktu tertentu, wajib tertulis, dan berakhir dengan uang kompensasi; pelanggaran jenis berakibat demi hukum menjadi PKWTT. Total jangka waktu berbeda antarrezim (5 tahun PP 35/2021; 4 tahun UU 27/2026 menurut korpus) — periksa rezim menurut tanggal perjanjianmu.", "frasa": ["pkwt", "perjanjian kerja waktu tertentu", "kontrak diperpanjang terus-menerus", "tidak ada uang kompensasi", "kompensasi hangus", "menyerahkan ijazah asli sebagai jaminan", "dokumen ditahan sampai kontrak selesai"]}];
function klNormalisasi(teks) {
  const out = [], peta = [];
  let spasiTerakhir = true;
  for (let i = 0; i < teks.length; i++) {
    const c = teks[i].toLowerCase();
    if (/[a-z0-9]/.test(c)) { out.push(c); peta.push(i); spasiTerakhir = false; }
    else if (!spasiTerakhir) { out.push(" "); peta.push(i); spasiTerakhir = true; }
  }
  if (out.length && out[out.length - 1] === " ") { out.pop(); peta.pop(); }
  return { norm: out.join(""), peta };
}
function klCariCocok(teks, daftar) {
  const { norm, peta } = klNormalisasi(teks);
  const kandidat = [];
  KL_KAIDAH.forEach(k => {
    if (k.daftar !== daftar) return;
    k.frasa.forEach(frasa => {
      const fn = klNormalisasi(frasa).norm;
      if (!fn) return;
      let mulai = 0;
      while (true) {
        const pos = norm.indexOf(fn, mulai);
        if (pos < 0) break;
        const akhir = pos + fn.length;
        const sebelumOk = pos === 0 || norm[pos - 1] === " ";
        const sesudahOk = akhir === norm.length || norm[akhir] === " ";
        if (sebelumOk && sesudahOk) kandidat.push({ kaidah: k.id, pos, akhir, panjang: fn.length });
        mulai = pos + 1;
      }
    });
  });
  kandidat.sort((a, b) => b.panjang - a.panjang || a.pos - b.pos || (a.kaidah < b.kaidah ? -1 : a.kaidah > b.kaidah ? 1 : 0));
  const diterima = [];
  kandidat.forEach(c => {
    const tumpang = diterima.some(a => !(c.akhir <= a.pos || c.pos >= a.akhir));
    if (!tumpang) diterima.push(c);
  });
  diterima.sort((a, b) => a.pos - b.pos || (a.kaidah < b.kaidah ? -1 : a.kaidah > b.kaidah ? 1 : 0));
  const perId = {};
  KL_KAIDAH.forEach(k => { perId[k.id] = k; });
  return diterima.map(c => {
    const asliMulai = peta[c.pos], asliAkhir = peta[c.akhir - 1] + 1;
    const k = perId[c.kaidah];
    return { kaidah: k.id, nama: k.nama, tingkat: k.tingkat, dasar: k.dasar, penjelasan: k.penjelasan, kutipan: teks.slice(asliMulai, asliAkhir), mulai: asliMulai, selesai: asliAkhir };
  });
}
function klEkstraksi(teks) {
  const hasil = [];
  const kumpul = (re, jenis, ambil) => {
    let m;
    while ((m = re.exec(teks)) !== null) {
      hasil.push({ jenis, nilai: ambil(m), kutipan: m[0].trim() });
      if (re.lastIndex === m.index) re.lastIndex++;
    }
  };
  kumpul(/Rp\.?\s?\d{1,3}(?:\.\d{3})*(?:,-)?|Rp\.?\s?\d+\s?(?:ribu|juta|miliar)/g, "nilai_uang", m => m[0].trim());
  kumpul(/\b(\d{1,2})\s+(Januari|Februari|Maret|April|Mei|Juni|Juli|Agustus|September|Oktober|November|Desember)\s+(\d{4})\b/gi, "tanggal", m => m[0]);
  kumpul(/\b\d{1,2}\/\d{1,2}\/\d{4}\b|\b\d{4}-\d{2}-\d{2}\b/g, "tanggal", m => m[0]);
  kumpul(/\b\d+\s?(?:\([^)]*\)\s?)?(?:hari|minggu|bulan|tahun)\b/gi, "jangka_waktu", m => m[0]);
  kumpul(/PIHAK\s+(PERTAMA|KEDUA|KESATU)\s*[:\-]?\s*([A-Z][A-Za-z0-9 .,&]{2,60})/g, "pihak", m => m[2].trim());
  kumpul(/bernama\s+([A-Z][A-Za-z .]{2,60})/g, "pihak", m => m[1].trim());
  hasil.sort((a, b) => teks.indexOf(a.kutipan) - teks.indexOf(b.kutipan));
  return hasil;
}
function periksaKlausul(teks, daftar) {
  teks = typeof teks === "string" ? teks : "";
  if (daftar !== "pinjol" && daftar !== "kerja") {
    return { ok: false, galat: ["Pilih daftar periksa: pinjol/pinjam-meminjam atau perjanjian kerja."], penanda: [], ekstraksi: [] };
  }
  if (teks.trim().length < KL_MIN_PANJANG) {
    return { ok: false, galat: ["Teks perjanjian terlalu pendek (kurang dari " + KL_MIN_PANJANG + " karakter). Tempel teks perjanjian yang lengkap; tidak ada hasil dari teks kosong atau sepotong."], penanda: [], ekstraksi: [] };
  }
  return { ok: true, galat: [], penanda: klCariCocok(teks, daftar), ekstraksi: klEkstraksi(teks) };
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { periksaKlausul, klCariCocok, klEkstraksi, klNormalisasi };
}
