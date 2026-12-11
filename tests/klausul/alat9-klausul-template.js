// ===== Alat 9: Pemeriksa Klausul Perjanjian =====
// Fungsi murni — cermin persis tests/klausul/klausul_reference.py.
// Pemeriksaan pola kata/frasa lokal, bukan penilaian hukum. Diuji harness
// diferensial (nol mismatch) atas suite kurasi + variasi generate.
const KL_MIN_PANJANG = 100;
const KL_KAIDAH = /*__KAIDAH_JSON__*/[];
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
