// ===== Alat 7: Kalkulator Tenggat Perkara =====
// Fungsi murni — cermin persis tests/tenggat/tenggat_reference.py.
// Data tenggat dari tenggat-data.json (verifikasi teks primer riset-tenggat.md).
// Diuji harness diferensial (nol mismatch) atas suite kurasi + kombinasi generate.
const TG_DATA = /*__TENGGAT_JSON__*/{};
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
