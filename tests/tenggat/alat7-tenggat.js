// ===== Alat 7: Kalkulator Tenggat Perkara =====
// Fungsi murni — cermin persis tests/tenggat/tenggat_reference.py.
// Data tenggat dari tenggat-data.json (verifikasi teks primer riset-tenggat.md).
// Diuji harness diferensial (nol mismatch) atas suite kurasi + kombinasi generate.
const TG_DATA = {"alasan_pk": {"a": "Alasan huruf a: tanggal diketahui kebohongan/tipu muslihat, atau tanggal putusan hakim pidana berkekuatan tetap dan diberitahukan", "b": "Alasan huruf b: tanggal surat bukti ditemukan (dinyatakan di bawah sumpah dan disahkan pejabat berwenang)", "c": "Alasan huruf c: tanggal putusan berkekuatan hukum tetap dan diberitahukan", "d": "Alasan huruf d: tanggal putusan berkekuatan hukum tetap dan diberitahukan", "e": "Alasan huruf e: tanggal putusan terakhir yang bertentangan berkekuatan hukum tetap dan diberitahukan", "f": "Alasan huruf f: tanggal putusan berkekuatan hukum tetap dan diberitahukan"}, "catatan_libur": "Hari kerja dihitung Senin-Jumat. Hari libur nasional dan cuti bersama resmi belum dimasukkan sebagai data; tanggal hasil hari kerja adalah batas paling awal dan libur resmi menggesernya lebih jauh. Geser akhir pekan untuk tenggat kalender mengikuti SEMA 7/2012/praktik kepaniteraan bila ditandai, bukan bunyi undang-undang.", "sumber": "riset-tenggat.md (verifikasi teks primer 10 Desember 2026)", "tenggat": [{"dasar": "UU 20/1947 Pasal 7 ayat (1) untuk Jawa-Madura; luar Jawa-Madura memakai RBg Pasal 199-205", "geser": "sema7", "hari_pertama": "tidak_dihitung", "id": "banding-perdata", "jumlah": 14, "langkah_berikut": ["Memori banding tidak wajib, tetapi lazim diajukan untuk menguatkan alasan banding."], "nama": "Banding perdata (14 hari)", "pemicu_label": "Tanggal putusan diumumkan/diberitahukan kepada yang berkepentingan (hadir: sejak diucapkan; tidak hadir: sejak diberitahukan)", "peringatan": ["Pasal 7 ayat (2) teks asli memberi 30 hari bagi peminta yang berdiam di luar karesidenan tempat pengadilan bersidang; keberlakuannya kini belum terverifikasi utuh — alat ini tidak menghitung varian 30 hari, konfirmasikan ke kepaniteraan.", "Putusan sela hanya dapat dimintakan banding bersama putusan akhir (Pasal 9)."], "satuan": "kalender"}, {"dasar": "UU 14/1985 tentang Mahkamah Agung Pasal 46 ayat (1)", "geser": "sema7", "hari_pertama": "tidak_dihitung", "id": "kasasi-perdata", "jumlah": 14, "langkah_berikut": ["Memori kasasi wajib diajukan dalam 14 hari setelah permohonan dicatat panitera (Pasal 47 ayat (1)) — hitung dengan tenggat Memori kasasi perdata."], "nama": "Kasasi perdata (14 hari)", "pemicu_label": "Tanggal putusan/penetapan pengadilan tingkat banding diberitahukan kepada pemohon", "peringatan": ["Kasasi pada dasarnya hanya bila upaya banding sudah ditempuh, kecuali ditentukan lain oleh undang-undang.", "Lewat 14 hari tanpa permohonan dianggap menerima putusan (Pasal 46 ayat (2))."], "satuan": "kalender"}, {"dasar": "UU 14/1985 tentang Mahkamah Agung Pasal 47 ayat (1)", "geser": "sema7", "hari_pertama": "tidak_dihitung", "id": "memori-kasasi-perdata", "jumlah": 14, "langkah_berikut": [], "nama": "Memori kasasi perdata (14 hari)", "pemicu_label": "Tanggal permohonan kasasi dicatat dalam buku daftar oleh panitera", "peringatan": ["Memori kasasi bersifat wajib; berbeda dari memori banding yang fakultatif."], "satuan": "kalender"}, {"dasar": "UU 14/1985 tentang Mahkamah Agung Pasal 69 jo. Pasal 67", "geser": "belum_terverifikasi", "hari_pertama": "belum_terverifikasi", "id": "pk-perdata", "jumlah": 180, "langkah_berikut": [], "nama": "Peninjauan kembali perdata (180 hari)", "pemicu_label": "Tanggal pemicu sesuai alasan Pasal 67 (lihat pilihan alasan)", "peringatan": ["Peninjauan kembali hanya dapat diajukan satu kali dan tidak menangguhkan eksekusi (Pasal 66).", "Aturan hari pertama dan geser hari libur untuk PK belum terverifikasi dari teks primer; alat menampilkan tanggal aman yang lebih awal."], "perlu_alasan_pk": true, "satuan": "kalender"}, {"dasar": "UU 5/1986 tentang PTUN Pasal 55 dan Penjelasannya; pihak ketiga: SEMA 2/1991 jo. SEMA 3/2015", "geser": "belum_terverifikasi", "hari_pertama": "ptun55", "id": "gugatan-ptun", "jumlah": 90, "langkah_berikut": [], "nama": "Gugatan PTUN tanpa upaya administratif (90 hari)", "pemicu_label": "Tanggal Keputusan TUN diterima atau diumumkan (pihak ketiga: tanggal pertama kali mengetahui keputusan yang merugikan)", "peringatan": ["Penjelasan Pasal 55 berbunyi dihitung sejak hari diterimanya; alat menampilkan tanggal aman konservatif (hari terima dihitung).", "Periksa dulu apakah peraturan dasar mewajibkan upaya administratif; bila ya, rezimnya adalah Gugatan PTUN sesudah upaya administratif (90 hari kerja).", "Lewat 90 hari gugatan gugur pada tahap dismissal (Pasal 62)."], "satuan": "kalender"}, {"dasar": "PERMA 6/2018 Pasal 5 ayat (1) jo. Pasal 1 angka 9; jaring pengaman SEMA 5/2021", "geser": "tidak_relevan", "hari_pertama": "belum_terverifikasi", "id": "gugatan-ptun-upaya", "jumlah": 90, "langkah_berikut": [], "nama": "Gugatan PTUN sesudah upaya administratif (90 hari kerja)", "pemicu_label": "Tanggal keputusan atas upaya administratif diterima atau diumumkan", "peringatan": ["Hari pada rezim ini adalah hari kerja (PERMA 6/2018 Pasal 1 angka 9).", "Bila keberatan administratif diajukan lewat 21 hari kerja, hak gugat tidak hilang asalkan gugatan diajukan dalam 90 hari kerja sejak mengetahui Keputusan TUN (SEMA 5/2021) — hitung juga dari tanggal pengetahuan itu dan pakai tanggal yang lebih awal."], "satuan": "kerja"}, {"dasar": "UU 5/1986 tentang PTUN Pasal 123 ayat (1)", "geser": "belum_terverifikasi", "hari_pertama": "tidak_dihitung", "id": "banding-tun", "jumlah": 14, "langkah_berikut": [], "nama": "Banding TUN (14 hari)", "pemicu_label": "Tanggal putusan PTUN diberitahukan secara sah kepada pemohon", "peringatan": ["Titik awalnya pemberitahuan sah, bukan pengucapan putusan.", "Permintaan banding wajib disertai uang muka biaya perkara (Pasal 123 ayat (2)).", "Geser hari libur untuk banding TUN belum terverifikasi dari teks primer."], "satuan": "kalender"}, {"dasar": "UU 5/1986 Pasal 131 jo. UU 14/1985 Pasal 46", "geser": "sema7", "hari_pertama": "tidak_dihitung", "id": "kasasi-tun", "jumlah": 14, "langkah_berikut": ["Memori kasasi wajib dalam 14 hari setelah permohonan dicatat (UU MA Pasal 47 ayat (1))."], "nama": "Kasasi TUN (14 hari)", "pemicu_label": "Tanggal putusan PTTUN diberitahukan kepada pemohon", "peringatan": ["Kasasi tertutup untuk perkara TUN yang objeknya keputusan pejabat daerah yang jangkauannya hanya wilayah daerah itu (UU MA Pasal 45A ayat (2) huruf c); permohonan atas perkara terkecuali dinyatakan tidak dapat diterima."], "satuan": "kalender"}, {"dasar": "UU 20/2025 (KUHAP baru) Pasal 285 ayat (2) jo. Pasal 279 dan Pasal 1 angka 56", "geser": "belum_terverifikasi", "hari_pertama": "tidak_dihitung", "id": "banding-pidana", "jumlah": 7, "langkah_berikut": ["Memori banding Penuntut Umum wajib dalam 7 Hari sejak permohonan banding; lewat berarti banding gugur (Pasal 289 ayat (4)). Memori banding terdakwa fakultatif."], "nama": "Banding pidana (7 Hari, KUHAP baru)", "pemicu_label": "Tanggal putusan dijatuhkan (terdakwa tidak hadir: tanggal putusan diberitahukan)", "peringatan": ["Hari menurut KUHAP baru adalah 24 jam (Pasal 1 angka 56), bukan hari kerja; jangka waktu mulai diperhitungkan pada hari berikutnya (Pasal 279).", "Geser hari libur tidak ditemukan dalam teks KUHAP baru yang dibaca; jangan mengimpor aturan rezim lama tanpa konfirmasi kepaniteraan.", "Lewat 7 Hari tanpa banding dianggap menerima putusan (Pasal 286 ayat (1)). Banding atas putusan bebas: SEMA 4/2026 disebut menutupnya tetapi teks primernya belum dibaca lab — peringatan, bukan kepastian."], "perlu_tahap_pidana": true, "satuan": "kalender"}, {"dasar": "UU 20/2025 (KUHAP baru) Pasal 300 ayat (1) jo. Pasal 279; peralihan Pasal 361", "geser": "belum_terverifikasi", "hari_pertama": "tidak_dihitung", "id": "kasasi-pidana", "jumlah": 14, "langkah_berikut": ["Memori kasasi wajib dalam 14 Hari; terlambat berarti hak kasasi gugur (Pasal 303)."], "nama": "Kasasi pidana (14 Hari, KUHAP baru)", "pemicu_label": "Tanggal putusan dibacakan dalam sidang terbuka untuk umum (perkara peralihan UU 8/1981: tanggal putusan diberitahukan)", "peringatan": ["Titik awal berubah dari KUHAP lama: KUHAP baru menghitung sejak dibacakan, UU 8/1981 sejak diberitahukan. Perkara yang pemeriksaannya sudah dimulai sebelum 2 Januari 2026 tetap memakai UU 8/1981 (Pasal 361) — pilih tahap perkara yang benar.", "Kasasi tertutup untuk lima jenis putusan Pasal 299 ayat (2), termasuk putusan bebas dan ancaman penjara paling lama 5 tahun atau denda kategori V.", "SEMA 2/2026 disebut mengatur transisi titik awal sampai 1 Agustus 2026, tetapi teks primernya belum dibaca lab; alat ini tidak memakainya."], "perlu_tahap_pidana": true, "satuan": "kalender"}, {"dasar": "UU 2/2004 tentang PPHI Pasal 110", "geser": "tidak_relevan", "hari_pertama": "belum_terverifikasi", "id": "kasasi-phi", "jumlah": 14, "langkah_berikut": [], "nama": "Kasasi PHI (14 hari kerja)", "pemicu_label": "Hadir: tanggal putusan dibacakan. Tidak hadir: tanggal menerima pemberitahuan putusan", "peringatan": ["Kasasi PHI hanya untuk perselisihan hak dan perselisihan PHK; perselisihan kepentingan dan antarserikat bersifat akhir (Pasal 109).", "SEMA 7/2012 menyarankan memori kasasi diajukan bersamaan dengan permohonan; tata cara memori merujuk UU MA (14 hari kalender) — satuan campuran ini jebakan, ajukan bersamaan.", "Tidak ada peninjauan kembali dalam perkara PHI (rumusan SEMA 3/2018)."], "satuan": "kerja"}, {"dasar": "UU 2/2004 Pasal 82 sebagaimana dimaknai Putusan MK 132/PUU-XXIII/2025", "geser": "belum_terverifikasi", "hari_pertama": "belum_terverifikasi", "id": "gugatan-phk", "jumlah": 1, "langkah_berikut": [], "nama": "Gugatan PHK ke PHI (1 tahun)", "pemicu_label": "Tanggal mediasi atau konsiliasi dinyatakan tidak mencapai kesepakatan (dari risalah/anjuran)", "peringatan": ["Titik awal berubah oleh Putusan MK 132/PUU-XXIII/2025: sejak mediasi/konsiliasi tidak mencapai kesepakatan, bukan sejak keputusan PHK diterima.", "Gugatan wajib melampirkan risalah mediasi/konsiliasi; tanpa itu gugatan dikembalikan (Pasal 83 ayat (1)).", "UU 27/2026 tidak mengubah tenggat ini; UU 2/2004 tetap berlaku."], "satuan": "tahun"}, {"dasar": "KUHPerdata Pasal 1967 jo. Pasal 1962", "geser": "tidak_relevan", "hari_pertama": "belum_terverifikasi", "id": "daluwarsa-30", "jumlah": 30, "langkah_berikut": ["Tetapkan titik awal dan ada/tidaknya interupsi atau penangguhan bersama penasihat hukum sebelum mengandalkan tanggal ini."], "nama": "Daluwarsa umum perdata (30 tahun) — peringatan keras", "pemicu_label": "Tanggal tuntutan mulai dapat diajukan (mis. perikatan jatuh tempo) — titik awal kasuistis", "peringatan": ["Tanggal hasil BUKAN tanggal final: Pasal 1967 tidak merumuskan titik awalnya. Somasi, gugatan, atau pengakuan mencegah daluwarsa dan hitungan mulai lagi (Pasal 1978-1985); ada pula penangguhan (Pasal 1986-1992).", "Banyak tuntutan daluwarsa jauh lebih singkat (Pasal 1968: 1 tahun; 1969-1970: 2 tahun; 1971 dan 1975: 5 tahun) dan undang-undang khusus dapat menentukan lain. Periksa jenis tuntutanmu.", "Daluwarsa tidak diterapkan hakim atas inisiatif sendiri; harus diajukan pihak yang berkepentingan."], "satuan": "tahun"}], "versi": "1.0"};
const TG_BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"];
const TG_HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"];
function tgParse(s) {
  if (typeof s !== "string") return null;
  s = s.trim();
  if (s.length !== 10 || s[4] !== "-" || s[7] !== "-") return null;
  const y = Number(s.slice(0, 4)), m = Number(s.slice(5, 7)), d = Number(s.slice(8, 10));
  if (!Number.isInteger(y) || !Number.isInteger(m) || !Number.isInteger(d)) return null;
  const dt = new Date(Date.UTC(y, m - 1, d));
  if (dt.getUTCFullYear() !== y || dt.getUTCMonth() !== m - 1 || dt.getUTCDate() !== d) return null;
  return dt;
}
function tgIso(dt) {
  const p = n => String(n).padStart(2, "0");
  return dt.getUTCFullYear() + "-" + p(dt.getUTCMonth() + 1) + "-" + p(dt.getUTCDate());
}
function tgFmt(dt) {
  const wd = (dt.getUTCDay() + 6) % 7; // Senin=0
  return TG_HARI[wd] + ", " + dt.getUTCDate() + " " + TG_BULAN[dt.getUTCMonth()] + " " + dt.getUTCFullYear();
}
function tgTambahHari(dt, n) { return new Date(dt.getTime() + n * 86400000); }
function tgTambahTahun(dt, n) {
  const y = dt.getUTCFullYear() + n, m = dt.getUTCMonth(), d = dt.getUTCDate();
  const hasil = new Date(Date.UTC(y, m, d));
  if (hasil.getUTCMonth() !== m) return { dt: new Date(Date.UTC(y, m, 28)), kabisat: true };
  return { dt: hasil, kabisat: false };
}
function tgKerjaMaju(pemicu, n, pemicuDihitung) {
  let d = pemicu, sisa = n;
  const wd = x => (x.getUTCDay() + 6) % 7;
  if (pemicuDihitung && wd(d) < 5) { sisa -= 1; if (sisa === 0) return d; }
  while (sisa > 0) { d = tgTambahHari(d, 1); if (wd(d) < 5) sisa -= 1; }
  return d;
}
function tgGeserAkhirPekan(dt) {
  let d = dt;
  while (((d.getUTCDay() + 6) % 7) >= 5) d = tgTambahHari(d, 1);
  return d;
}
function hitungTenggat(jenis, tanggalPemicu, tanggalHariIni, opsi) {
  opsi = opsi || {};
  const t = TG_DATA.tenggat.find(x => x.id === jenis);
  if (!t) return { ok: false, galat: ["Jenis tenggat tidak dikenal. Pilih salah satu jenis tenggat yang tersedia."] };
  const pemicu = tgParse(tanggalPemicu);
  if (pemicu === null) return { ok: false, galat: ["Tanggal pemicu wajib diisi dengan tanggal yang sah (format YYYY-MM-DD)."] };
  const hariIni = tgParse(tanggalHariIni);
  if (hariIni === null) return { ok: false, galat: ["Tanggal hari ini tidak sah."] };
  if (pemicu > hariIni) return { ok: false, galat: ["Tanggal pemicu tidak boleh sesudah hari ini. Periksa kembali tanggal peristiwa pemicunya; tidak ada hasil yang dihitung dari tanggal masa depan."] };
  if (t.perlu_alasan_pk && !Object.prototype.hasOwnProperty.call(TG_DATA.alasan_pk, opsi.alasan_pk || "")) {
    return { ok: false, galat: ["Pilih alasan peninjauan kembali menurut Pasal 67 huruf a-f; tanggal pemicunya berbeda per alasan."] };
  }
  if (t.perlu_tahap_pidana && opsi.tahap_pidana !== "baru" && opsi.tahap_pidana !== "lama") {
    return { ok: false, galat: ["Pilih tahap perkara pidana per 2 Januari 2026: pemeriksaan sudah dimulai sebelum 2 Januari 2026 (UU 8/1981) atau belum (UU 20/2025). Titik awal kasasi berbeda di antara keduanya."] };
  }
  const peringatan = t.peringatan.slice();
  let pemicuLabel = t.pemicu_label;
  if (t.perlu_alasan_pk) pemicuLabel = TG_DATA.alasan_pk[opsi.alasan_pk];
  if (jenis === "kasasi-pidana") {
    if (opsi.tahap_pidana === "lama") {
      pemicuLabel = "Tanggal putusan diberitahukan kepada pemohon (rezim UU 8/1981 Pasal 245 ayat (1), perkara peralihan Pasal 361 UU 20/2025)";
      peringatan.push("Perkara peralihan: titik awal memakai UU 8/1981 (sejak diberitahukan), bukan Pasal 300 UU 20/2025 (sejak dibacakan).");
    } else {
      peringatan.push("Perkara memakai UU 20/2025: titik awal sejak putusan dibacakan dalam sidang terbuka untuk umum (Pasal 300 ayat (1)).");
    }
  }
  if (jenis === "banding-pidana" && opsi.tahap_pidana === "lama") {
    peringatan.push("Perkara peralihan memakai UU 8/1981; tenggat bandingnya sama-sama 7 hari.");
  }
  const n = t.jumlah;
  let batasAman = null, batasLain = null;
  if (t.satuan === "kalender") {
    if (t.hari_pertama === "tidak_dihitung") batasAman = tgTambahHari(pemicu, n);
    else { batasAman = tgTambahHari(pemicu, n - 1); batasLain = tgTambahHari(pemicu, n); }
  } else if (t.satuan === "kerja") {
    if (t.hari_pertama === "tidak_dihitung") batasAman = tgKerjaMaju(pemicu, n, false);
    else {
      batasAman = tgKerjaMaju(pemicu, n, true);
      batasLain = tgKerjaMaju(pemicu, n, false);
      if (batasLain.getTime() === batasAman.getTime()) batasLain = null;
    }
    peringatan.push("Hari kerja dihitung Senin-Jumat; hari libur nasional dan cuti bersama resmi belum dimasukkan, sehingga tanggal hasil adalah batas paling awal — libur resmi menggesernya lebih jauh. Konfirmasikan kalender libur resmi tahun berjalan ke kepaniteraan.");
  } else {
    const r = tgTambahTahun(pemicu, n);
    if (r.kabisat) peringatan.push("Tanggal pemicu 29 Februari: alat memakai 28 Februari sebagai tanggal aman karena belum ada norma primer untuk tahun bukan kabisat.");
    if (t.hari_pertama === "tidak_dihitung") batasAman = r.dt;
    else { batasAman = tgTambahHari(r.dt, -1); batasLain = r.dt; }
  }
  let batasGeser = null;
  if (t.geser === "sema7" && t.satuan === "kalender") {
    const g = tgGeserAkhirPekan(batasAman);
    if (g.getTime() !== batasAman.getTime()) {
      batasGeser = g;
      peringatan.push("Tanggal kalender jatuh pada akhir pekan. Menurut SEMA 7/2012 dan praktik kepaniteraan, hari terakhir bergeser ke hari kerja berikutnya; hari libur nasional belum dimasukkan dalam geseran ini. Ajukan selambat-lambatnya pada tanggal aman bila ragu.");
    }
  }
  const sisa = Math.round((batasAman - hariIni) / 86400000);
  if (sisa < 0) peringatan.push("Menurut tanggal aman, tenggat sudah lewat " + (-sisa) + " hari dari hari ini (" + tgFmt(hariIni) + "). Segera konfirmasikan ke kepaniteraan pengadilan yang memutus; jangan mengandalkan hitungan alat ini.");
  const satuanLabel = t.satuan === "kalender" ? n + " hari kalender" : t.satuan === "kerja" ? n + " hari kerja" : n + " tahun";
  return {
    ok: true, galat: [], jenis, nama: t.nama, dasar: t.dasar,
    pemicu_label: pemicuLabel, pemicu: tgFmt(pemicu), satuan_label: satuanLabel,
    batas_aman: tgFmt(batasAman), batas_aman_iso: tgIso(batasAman),
    batas_lain: batasLain ? tgFmt(batasLain) : null,
    batas_geser: batasGeser ? tgFmt(batasGeser) : null,
    hari_ini: tgFmt(hariIni), sisa_hari: sisa,
    peringatan, langkah_berikut: t.langkah_berikut
  };
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { hitungTenggat, tgParse, tgFmt };
}
