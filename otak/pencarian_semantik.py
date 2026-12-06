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
- Putaran 2 (sesudah hold-out kueri v1 tepat-1 10/16): skor akhir
  hibrida 0,85 semantik + 0,15 tumpang-tindih kata kunci, ambang
  skor 0,42 menandai kueri yang mungkin di luar korpus, dan margin
  di bawah 0,05 menandai peringkat yang perlu klarifikasi.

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


AMBANG_SKOR = 0.42
AMBANG_MARGIN = 0.05
BOBOT_SEMANTIK = 0.85

KATA_HENTI = {
    "yang", "dan", "di", "ke", "dari", "saya", "anda", "ia", "dia",
    "untuk", "dengan", "tidak", "ada", "apakah", "bagaimana", "berapa",
    "sudah", "belum", "masih", "karena", "tetapi", "atau", "pada",
    "dalam", "ini", "itu", "juga", "akan", "dapat", "bisa", "harus",
    "oleh", "sebagai", "setelah", "sebelum", "saat", "ketika", "lagi",
    "saja", "pun", "nya", "kami", "kita", "mereka", "orang", "hal",
}


def _token(teks):
    return [t for t in re.findall(r"[a-z0-9%]+", teks.lower())
            if t not in KATA_HENTI and len(t) > 2]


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
        self.token_dokumen = [set(_token(d["teks"]))
                              for d in self.dokumen]

    def _skor_kata_kunci(self, token_kueri):
        if not token_kueri:
            return [0.0] * len(self.dokumen)
        mentah = []
        for token_doc in self.token_dokumen:
            cocok = len(set(token_kueri) & token_doc)
            mentah.append(cocok / len(set(token_kueri)))
        maks = max(mentah) if mentah else 0.0
        return [m / maks if maks else 0.0 for m in mentah]

    def cari(self, kueri, k=5):
        v = self.np.array(list(self.model.embed([kueri])))[0]
        v = v / self.np.linalg.norm(v)
        sim = self.vektor @ v
        kk = self._skor_kata_kunci(_token(kueri))
        akhir = [BOBOT_SEMANTIK * float(sim[i])
                 + (1 - BOBOT_SEMANTIK) * kk[i]
                 for i in range(len(self.dokumen))]
        urut = sorted(range(len(self.dokumen)), key=lambda i: -akhir[i])
        hasil = []
        for i in urut[:k]:
            d = dict(self.dokumen[i])
            d["skor"] = round(akhir[i], 3)
            d["skor_semantik"] = round(float(sim[i]), 3)
            hasil.append(d)
        if hasil:
            margin = (hasil[0]["skor"] - hasil[1]["skor"]
                      if len(hasil) > 1 else 1.0)
            for d in hasil:
                d["margin"] = round(margin, 3)
                d["di_luar_korpus"] = hasil[0]["skor"] < AMBANG_SKOR
                d["perlu_klarifikasi"] = margin < AMBANG_MARGIN
        return hasil


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    kueri = " ".join(argv[1:])
    pencarian = PencarianOtak()
    print(f"Kueri: {kueri}")
    hasil = pencarian.cari(kueri)
    for d in hasil:
        temuan = f" | temuan: {d['temuan']}" if d["temuan"] else ""
        print(f"{d['skor']:.3f} [{d['jenis']}] {d['id']}{temuan}")
        print(f"      {d['sumber']}")
    if hasil and hasil[0]["di_luar_korpus"]:
        print("PERHATIAN: skor teratas di bawah ambang 0,42; kueri "
              "mungkin berada di luar korpus tiga pilot.")
    if hasil and hasil[0]["perlu_klarifikasi"]:
        print("PERHATIAN: margin peringkat teratas tipis; baca "
              "beberapa hasil teratas dan klarifikasi sebelum "
              "menyimpulkan.")
    print("Hasil adalah peringkat kemiripan untuk diverifikasi "
          "terhadap teks resmi, bukan penetapan otomatis.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
