// ===== Alat 8: Pembuat Kronologi & Daftar Bukti =====
// Fungsi murni — cermin persis tests/kronologi/kronologi_reference.py.
// Diuji harness diferensial (nol mismatch) atas suite kurasi + kombinasi generate.
const KR_BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
  "Agustus", "September", "Oktober", "November", "Desember"];
function krStrip(v) { return typeof v === "string" ? v.trim() : ""; }
function krParseTanggal(s) {
  if (typeof s !== "string") return null;
  s = s.trim();
  if (s.length !== 10 || s[4] !== "-" || s[7] !== "-") return null;
  const y = Number(s.slice(0, 4)), m = Number(s.slice(5, 7)), d = Number(s.slice(8, 10));
  if (!Number.isInteger(y) || !Number.isInteger(m) || !Number.isInteger(d)) return null;
  if (m < 1 || m > 12 || d < 1 || d > 31) return null;
  const dt = new Date(Date.UTC(y, m - 1, d));
  if (dt.getUTCFullYear() !== y || dt.getUTCMonth() !== m - 1 || dt.getUTCDate() !== d) return null;
  return { y, m, d, iso: s };
}
function krFormatTanggal(t) { return t.d + " " + KR_BULAN[t.m - 1] + " " + t.y; }
function prosesKronologi(baris) {
  const galat = [];
  if (!baris || baris.length === 0) {
    return { ok: false, galat: [{ baris: 0, pesan: "Belum ada baris peristiwa. Isi sekurang-kurangnya satu baris." }], kronologi: [], bukti: [], teks: "" };
  }
  const bersih = [];
  baris.forEach((b, idx) => {
    const i = idx + 1;
    const tgl = krParseTanggal(krStrip(b.tanggal));
    const peristiwa = krStrip(b.peristiwa);
    if (tgl === null) galat.push({ baris: i, pesan: "Baris " + i + ": tanggal wajib diisi dengan tanggal yang sah (format YYYY-MM-DD)." });
    if (!peristiwa) galat.push({ baris: i, pesan: "Baris " + i + ": peristiwa tidak boleh kosong." });
    bersih.push({ indeks: i, tanggal: tgl, peristiwa, pihak: krStrip(b.pihak), bukti_jenis: krStrip(b.bukti_jenis), bukti_keterangan: krStrip(b.bukti_keterangan) });
  });
  if (galat.length) return { ok: false, galat, kronologi: [], bukti: [], teks: "" };
  const terurut = bersih.slice().sort((a, b) => a.tanggal.iso < b.tanggal.iso ? -1 : a.tanggal.iso > b.tanggal.iso ? 1 : a.indeks - b.indeks);
  const terlihat = {}, tanggalPeristiwa = {};
  terurut.forEach(b => {
    const kunci = [b.tanggal.iso, b.peristiwa, b.pihak, b.bukti_jenis, b.bukti_keterangan].join("\u0001");
    b.catatan = [];
    if (Object.prototype.hasOwnProperty.call(terlihat, kunci)) {
      b.catatan.push("Duplikat persis dari baris " + terlihat[kunci] + "; periksa apakah peristiwa ini memang terjadi dua kali.");
    } else terlihat[kunci] = b.indeks;
    if (Object.prototype.hasOwnProperty.call(tanggalPeristiwa, b.tanggal.iso) && tanggalPeristiwa[b.tanggal.iso] !== b.peristiwa) {
      b.catatan.push("Tanggal sama dengan peristiwa lain; urutan pada tanggal ini mengikuti urutan isian Anda.");
    } else if (!Object.prototype.hasOwnProperty.call(tanggalPeristiwa, b.tanggal.iso)) tanggalPeristiwa[b.tanggal.iso] = b.peristiwa;
  });
  const kronologi = [], bukti = [];
  terurut.forEach((b, idx) => {
    const n = idx + 1;
    let kode = "";
    if (b.bukti_jenis) {
      kode = "P-" + (bukti.length + 1);
      bukti.push({ kode, jenis: b.bukti_jenis, keterangan: b.bukti_keterangan, peristiwa_nomor: n, tanggal: krFormatTanggal(b.tanggal) });
    }
    kronologi.push({ nomor: n, tanggal: krFormatTanggal(b.tanggal), tanggal_iso: b.tanggal.iso, peristiwa: b.peristiwa, pihak: b.pihak, bukti_kode: kode, catatan: b.catatan });
  });
  const barisTeks = ["KRONOLOGI PERKARA"];
  kronologi.forEach(k => {
    let s = k.nomor + ". " + k.tanggal + " — " + k.peristiwa;
    if (k.pihak) s += " (Pihak: " + k.pihak + ")";
    if (k.bukti_kode) s += " [Bukti " + k.bukti_kode + "]";
    barisTeks.push(s);
  });
  barisTeks.push("", "DAFTAR BUKTI");
  if (bukti.length) {
    bukti.forEach(b => {
      let s = b.kode + " — " + b.jenis;
      if (b.keterangan) s += ": " + b.keterangan;
      s += " (peristiwa " + b.peristiwa_nomor + ", " + b.tanggal + ")";
      barisTeks.push(s);
    });
  } else barisTeks.push("(belum ada bukti yang dicatat)");
  return { ok: true, galat: [], kronologi, bukti, teks: barisTeks.join("\n") };
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { prosesKronologi, krParseTanggal, krFormatTanggal };
}
