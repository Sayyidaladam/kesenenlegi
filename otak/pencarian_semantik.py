"""Pencarian semantik korpus second brain (otak/).

Perluasan indeks semantik taksonomi ke korpus peraturan/pasal/
putusan/konsep, mengikuti pola tests/taksonomi/pencocok_semantik.py:

- Setiap baris otak/peraturan.csv, otak/pasal.csv, otak/putusan.csv
  dan setiap catatan otak/konsep/*.md menjadi satu dokumen:
  judul/ringkasan + frasa kunci + kaidah. Dokumen di-embedding
  sekali dengan model multibahasa lokal (fastembed/ONNX, tanpa API
  eksternal — teks kueri tidak meninggalkan mesin).
- Kueri (cerita warga, hipotesis celah, atau bunyi pasal dari
  peraturan lain) di-embedding, lalu dihitung kemiripan kosinus ke
  seluruh dokumen. Keluaran berupa peringkat dokumen beserta skor
  dan kode temuan register yang tertaut, sehingga peneliti dapat
  melompat dari cerita ke pasal objek/pembanding dan ke temuan
  kajian-celah yang relevan.
- Ini alat bantu deteksi, bukan penetapan otomatis. Pada hold-out
  v3 pencocok semantik taksonomi mencapai tepat-1 13/26 (50%) dan
  bidang benar dalam tiga teratas 21/26 (81%); peringkat hasil di
  sini wajib dibaca dan diverifikasi manusia terhadap teks resmi
  sebelum dipakai menyusun temuan.

Model bawaan: sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
(ONNX melalui fastembed). Model diunduh sekali lalu berjalan lokal.

Pemakaian:
    python3 otak/pencarian_semantik.py "pengemudi ojol disebut mitra
    padahal algoritma mengatur order dan suspend akun"
"""
import csv
import re
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
OTAK = AKAR / "otak"
MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


def _baca_csv(nama):
    with (OTAK / nama).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def muat_dokumen_otak():
    """Bangun daftar dokumen korpus. Murni Python, tanpa embedding."""
    dokumen = []
    for r in _baca_csv("peraturan.csv"):
        teks = ". ".join(x for x in (
            f"{r['jenis']} {r['nomor']} Tahun {r['tahun']}",
            r["judul"], r["catatan"]) if x)
        dokumen.append({
            "id": r["id_peraturan"], "jenis": "peraturan", "teks": teks,
            "temuan": "", "sumber": r["sumber_url"],
        })
    peraturan = {r["id_peraturan"]: r for r in _baca_csv("peraturan.csv")}
    register = AKAR / "kajian-celah" / "temuan-celah.csv"
    uraian_temuan = {}
    if register.is_file():
        with register.open(encoding="utf-8", newline="") as fh:
            for t in csv.DictReader(fh):
                uraian_temuan[t["kode_temuan"]] = ". ".join(
                    x for x in (t["uraian_pertentangan"],
                                t["dampak_warga"]) if x)
    for r in _baca_csv("pasal.csv"):
        induk = peraturan.get(r["id_peraturan"], {})
        konteks_temuan = ". ".join(
            uraian_temuan.get(tok.strip(), "")
            for tok in r["kode_temuan_terkait"].split(";") if tok.strip())
        teks = ". ".join(x for x in (
            f"{induk.get('jenis', '')} {induk.get('nomor', '')} "
            f"Tahun {induk.get('tahun', '')} {induk.get('judul', '')} "
            f"Pasal {r['pasal']} ayat {r['ayat']}".strip(),
            r["ringkasan_norma"], r["frasa_kunci"],
            konteks_temuan) if x)
        dokumen.append({
            "id": r["id_pasal"], "jenis": "pasal", "teks": teks,
            "temuan": r["kode_temuan_terkait"], "sumber": r["sumber_url"],
        })
    for r in _baca_csv("putusan.csv"):
        teks = ". ".join(x for x in (
            f"Putusan {r['forum']} {r['nomor']}", r["amar_ringkas"],
            r["catatan"]) if x)
        dokumen.append({
            "id": r["id_putusan"], "jenis": "putusan", "teks": teks,
            "temuan": "", "sumber": r["sumber_url"],
        })
    for berkas in sorted((OTAK / "konsep").glob("*.md")):
        isi = berkas.read_text(encoding="utf-8")
        isi = re.sub(r"\[\[([^\]]+)\]\]", r"\1", isi)
        isi = re.sub(r"[#>*`_]", " ", isi)
        temuan = ";".join(sorted(set(re.findall(
            r"\b(?:WAR|KEU|KER)-CELAH-\d+\b", isi))))
        dokumen.append({
            "id": berkas.stem, "jenis": "konsep", "teks": isi,
            "temuan": temuan, "sumber": f"otak/konsep/{berkas.name}",
        })
    return dokumen


class PencarianOtak:
    def __init__(self, model=MODEL):
        from fastembed import TextEmbedding
        import numpy as np
        self.np = np
        self.model = TextEmbedding(model_name=model)
        self.dokumen = muat_dokumen_otak()
        teks = [d["teks"] for d in self.dokumen]
        self.vektor = np.array(list(self.model.embed(teks)))
        self.vektor /= np.linalg.norm(self.vektor, axis=1, keepdims=True)

    def cari(self, kueri, k=5):
        v = self.np.array(list(self.model.embed([kueri])))[0]
        v = v / self.np.linalg.norm(v)
        sim = self.vektor @ v
        urut = sorted(range(len(self.dokumen)), key=lambda i: -sim[i])
        hasil = []
        for i in urut[:k]:
            d = dict(self.dokumen[i])
            d["skor"] = round(float(sim[i]), 3)
            hasil.append(d)
        return hasil


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    kueri = " ".join(argv[1:])
    pencarian = PencarianOtak()
    print(f"Kueri: {kueri}")
    for d in pencarian.cari(kueri):
        temuan = f" | temuan: {d['temuan']}" if d["temuan"] else ""
        print(f"{d['skor']:.3f} [{d['jenis']}] {d['id']}{temuan}")
        print(f"      {d['sumber']}")
    print("Hasil adalah peringkat kemiripan untuk diverifikasi "
          "terhadap teks resmi, bukan penetapan otomatis.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
