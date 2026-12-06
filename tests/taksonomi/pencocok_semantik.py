"""Pencocok semantik issue spotting berbasis embedding.

Rancangan 5 Desember 2026 (sesudah hold-out v2 12/26):

- Setiap sub-isu taksonomi menjadi satu dokumen: label + definisi +
  contoh masalah + kata kunci. Dokumen di-embedding sekali dengan
  model multibahasa lokal (fastembed/ONNX, tanpa API eksternal —
  teks cerita pemohon bantuan hukum tidak meninggalkan server).
- Cerita warga di-embedding, lalu dihitung kemiripan kosinus ke
  seluruh sub-isu. Skor bidang adalah kemiripan tertinggi sub-isu
  di bidang itu; keluaran berupa tiga bidang teratas beserta skor.
- Hibrida: skor akhir = 0,8 * kosinus semantik + 0,2 * skor kata
  kunci ternormalisasi dari pengklasifikasi.py. Kata kunci menjaga
  presisi istilah khas (skpkb, pkpu, hadhanah); semantik menjangkau
  kosakata warga yang belum ada di kata kunci.
- Bila selisih skor bidang teratas dan kedua di bawah ambang margin,
  intake wajib mengajukan pertanyaan klarifikasi bidang-bidang itu
  sebelum menetapkan kategori. Semantik tidak menggantikan
  klarifikasi; ia mempersempit pilihan klarifikasi.

Model bawaan: sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
(ONNX melalui fastembed). Model diunduh sekali lalu berjalan lokal.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from pengklasifikasi import muat_kata_kunci, prediksi as prediksi_kata_kunci

AKAR = Path(__file__).resolve().parents[2]
TAKSONOMI = AKAR / "taksonomi" / "taksonomi-masalah-hukum.csv"
MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
BOBOT_SEMANTIK = 0.8
AMBANG_MARGIN = 0.1


def muat_dokumen():
    rows = list(csv.DictReader(TAKSONOMI.open(encoding="utf-8")))
    bidang = {r["kode"]: r["label_id"] for r in rows if r["level"] == "1"}
    dokumen = []
    for r in rows:
        if r["level"] == "3":
            teks = ". ".join(
                x for x in (r["label_id"], r["definisi_id"],
                            r["contoh_masalah"], r["kata_kunci"]) if x
            )
            dokumen.append((r["kode"], r["kode"].split("-")[0], teks))
    return bidang, dokumen


class PencocokSemantik:
    def __init__(self, model=MODEL):
        from fastembed import TextEmbedding
        import numpy as np
        self.np = np
        self.model = TextEmbedding(model_name=model)
        self.bidang, self.dokumen = muat_dokumen()
        teks = [d[2] for d in self.dokumen]
        self.vektor = np.array(list(self.model.embed(teks)))
        self.vektor /= np.linalg.norm(self.vektor, axis=1, keepdims=True)
        _, self.kata = muat_kata_kunci()

    def skor_semantik(self, cerita):
        v = self.np.array(list(self.model.embed([cerita])))[0]
        v = v / self.np.linalg.norm(v)
        sim = self.vektor @ v
        per_bidang = {}
        for (kode, b, _), s in zip(self.dokumen, sim):
            if b not in per_bidang or s > per_bidang[b][0]:
                per_bidang[b] = (float(s), kode)
        return per_bidang

    def prediksi(self, cerita):
        semantik = self.skor_semantik(cerita)
        _, skor_kk, cocok_kk, _ = prediksi_kata_kunci(cerita, self.kata)
        per_bidang_kk = {}
        for frasa, kode, bobot in cocok_kk:
            b = kode.split("-")[0]
            per_bidang_kk[b] = per_bidang_kk.get(b, 0.0) + bobot
        maks_kk = max(per_bidang_kk.values()) if per_bidang_kk else 0.0
        akhir = {}
        for b, (s_sem, kode) in semantik.items():
            s_kk = (per_bidang_kk.get(b, 0.0) / maks_kk) if maks_kk else 0.0
            akhir[b] = (BOBOT_SEMANTIK * s_sem + (1 - BOBOT_SEMANTIK) * s_kk,
                        s_sem, kode)
        urut = sorted(akhir.items(), key=lambda kv: -kv[1][0])
        margin = urut[0][1][0] - urut[1][1][0] if len(urut) > 1 else 1.0
        return {
            "bidang": urut[0][0],
            "tiga_teratas": [(b, round(v[0], 3), v[2]) for b, v in urut[:3]],
            "margin": round(margin, 3),
            "perlu_klarifikasi": margin < AMBANG_MARGIN,
        }
