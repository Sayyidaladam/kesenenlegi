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
- Putaran 3: komponen kata kunci menjadi campuran skor frasa utuh
  (0,7) dan tumpang-tindih token (0,3) — frasa utuh saja terbukti
  terlalu agresif pada korpus penyesuaian — dan klaster waris yang
  rawan tertukar (KHI-186 anak luar kawin, KHI-185 ahli waris
  pengganti, KHI-209 wasiat wajibah) menerima penalti pembeda
  bila kueri tidak memuat penanda khas klaster itu. Penanda,
  campuran, dan besaran penalti disetel hanya pada korpus
  penyesuaian v1/v2 dan kueri kurasi; hold-out v3 hanya diukur,
  tidak dipakai menyetel. Hasil pengukuran putaran 3 ada di
  riset/holdout-pencarian-otak.md.
- Putaran 4: penanda pembeda dicocokkan berjarak kata (token
  penanda berurutan dengan paling banyak 2 token penyela, mis.
  "anak angkat" pada "anak laki-laki angkat"), disetel pada
  korpus penyesuaian v1+v2+v3 dan diukur pada hold-out v4 beku:
  tepat-1 7/19, tiga teratas 14/19, luar korpus 6/6 (baseline
  kode putaran 3: 7/19, 13/19, 6/6). mpnet-base-v2 dinilai
  dengan kriteria adopsi berbasis tiga teratas yang dibekukan
  di muka dan tidak terpenuhi (tiga teratas v4 sama 14/19),
  jadi MiniLM dipertahankan. Rincian di
  riset/holdout-pencarian-otak.md bagian Putaran 4.
- Putaran 5: pembeda diperluas ke klaster keuangan dan
  ketenagakerjaan tempat kegagalan v4 berpindah — dokumen
  platform (kemitraan, Pasal 102/103, Perpres 27/2026),
  dokumen SLIK, pencatatan PKWT (Pasal 87), alih daya rezim
  lama (PP 35/2021 Pasal 18-20), dan hak konsumen umum
  (UU 8/1999 Pasal 4) menerima penalti 0,08 bila kueri tidak
  memuat penanda khas klaster itu, dengan pencocokan penanda
  berjarak kata yang sama seperti putaran 4; frasa_kunci
  bahasa warga diperkaya pada sembilan pasal sasaran
  penagihan, pengaduan, klausula baku, pencatatan alih daya,
  PKWT tidak tertulis, batas alih daya, dan durasi PKWT.
  Penyetelan hanya memakai korpus penyesuaian v1+v2+v3+v4:
  tepat-1 44/70 dan tiga teratas 68/70 melawan baseline kode
  putaran 4 sebesar 33/70 dan 55/70 (luar korpus sama 19/20),
  memenuhi kriteria adopsi yang dibekukan sebelum pengukuran.
  Pada hold-out v5 beku: tepat-1 14/19, tiga teratas 19/19,
  luar korpus 5/6 (baseline 10/19, 13/19, 5/6). Rincian di
  riset/holdout-pencarian-otak.md bagian Putaran 5.

- Putaran 7: korpus diperkaya dokumen jembatan waris adat
  terverifikasi (UUD-1945-18B-2 pengakuan masyarakat hukum
  adat, UU-3-2006-PENJUMUM penghapusan pilihan hukum waris,
  MA-4766KPDT-1998 kaidah perempuan Bali), sehingga kueri
  Bali X02 v6 kini dijawab kaidah yurisprudensi dan
  dikeluarkan dari denominator luar korpus penyesuaian.
  Pengurang adat menjadi 0,12 dengan penanda substantif adat
  daerah (awig-awig, purusa, marga, sanksi adat, dan
  sejenisnya) dan pengecualian rezim korpus diperluas ke
  penanda jembatan (masyarakat hukum adat, pilihan hukum,
  yurisprudensi, perempuan Bali); pembeda ditambah untuk
  UU-1-1974-43-2, wasiat wajibah beda agama
  (MA-368/51/16 K/AG), KHI-201/195-2, UUD-1945-28B-2, dan
  KHI-209-2 masuk klaster wasiat wajibah; frasa_kunci
  diperkaya pada KHI-183, KHI-193, KHI-185-2,
  POJK-22-2023-72-78, dan UU-3-2006-49. Penyetelan hanya
  memakai korpus penyesuaian v1-v6 dan kueri kurasi:
  tepat-1 72/108 dan tiga teratas 107/108 melawan baseline
  kode putaran 6 sebesar 64/108 dan 100/108 pada korpus
  yang sama (luar korpus sama 30/31, X02 v6 teratas
  MA-4766KPDT-1998), memenuhi kriteria adopsi yang
  dibekukan sebelum pengukuran. Hasil hold-out v7 ada di
  riset/holdout-pencarian-otak.md bagian Putaran 7.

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
            "frasa": [r["judul"]] if r["judul"] else [],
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
            "frasa": [f.strip() for f in r["frasa_kunci"].split(";")
                      if f.strip()],
            "temuan": r["kode_temuan_terkait"], "sumber": r["sumber_url"],
        })
    for r in _baca_csv("putusan.csv"):
        teks = ". ".join(x for x in (
            f"Putusan {r['forum']} {r['nomor']}", r["amar_ringkas"],
            r["catatan"]) if x)
        dokumen.append({
            "id": r["id_putusan"], "jenis": "putusan", "teks": teks,
            "frasa": [f"{r['forum']} {r['nomor']}"],
            "temuan": "", "sumber": r["sumber_url"],
        })
    for berkas in sorted((OTAK / "konsep").glob("*.md")):
        isi_mentah = berkas.read_text(encoding="utf-8")
        frasa = []
        judul = re.search(r"^#\s+(.+)$", isi_mentah, re.M)
        if judul:
            frasa.append(judul.group(1).strip())
        frasa += [f.strip() for f in re.findall(r"\*\*([^*]+)\*\*",
                                                isi_mentah)]
        isi = re.sub(r"\[\[([^\]]+)\]\]", r"\1", isi_mentah)
        isi = re.sub(r"[#>*`_]", " ", isi)
        temuan = ";".join(sorted(set(re.findall(
            r"\b(?:WAR|KEU|KER)-CELAH-\d+\b", isi))))
        dokumen.append({
            "id": berkas.stem, "jenis": "konsep", "teks": isi,
            "frasa": frasa,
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


def _token_frasa(teks):
    """Token urutan utuh untuk pencocokan frasa (kata henti ikut)."""
    return re.findall(r"[a-z0-9%]+", teks.lower())


def _frasa_cocok(token_frasa, token_kueri, df_token=None):
    """Frasa cocok bila muncul sebagai urutan token berurutan utuh.

    Frasa satu token hanya dihitung bila tokennya khas: muncul
    sebagai frasa satu token pada sedikit dokumen (df_token <= 3)
    atau mengandung digit/%. Tanpa peta df, token satu kata
    dihitung khas hanya bila panjangnya >= 5. Ini mencegah token
    generik ("anak", "surat") menggelembungkan skor seperti
    tumpang-tindih token putaran 2.
    """
    if not token_frasa or not token_kueri:
        return False
    if len(token_frasa) == 1:
        tok = token_frasa[0]
        khas = any(c.isdigit() or c == "%" for c in tok)
        if not khas:
            if df_token is not None:
                khas = df_token.get(tok, 0) <= 3 and len(tok) >= 4
            else:
                khas = len(tok) >= 5
        if not khas:
            return False
        return tok in token_kueri
    n = len(token_frasa)
    return any(token_kueri[i:i + n] == token_frasa
               for i in range(len(token_kueri) - n + 1))


# Pembeda klaster (putaran 3, diperluas putaran 5). Klaster
# dokumen yang rawan tertukar menerima penalti bila kueri tidak
# memuat penanda khas klaster itu: tiga klaster KHI putaran 3
# (supaya kueri waris berunsur anak/perempuan yang bukan soal
# anak luar kawin tidak ditarik KHI-186) dan lima klaster
# keuangan/ketenagakerjaan putaran 5 — platform, SLIK,
# pencatatan PKWT, alih daya rezim lama, dan hak konsumen
# umum — yang pada korpus penyesuaian v1-v4 terbukti menarik
# kueri penagihan, pengaduan, klausula baku, pencatatan alih
# daya, dan PKWT tidak tertulis. Penanda disetel hanya pada
# korpus penyesuaian dan kueri kurasi; hold-out v5 hanya
# diukur.
PENALTI_PEMBEDA = 0.08
JARAK_PENANDA = 2
KLASTER_PEMBEDA = (
    ({"KHI-186", "anak-luar-kawin-186", "UU-1-1974-43-1"},
     ("luar kawin", "luar nikah", "luar perkawinan", "nikah siri",
      "siri", "sebelum menikah", "sebelum nikah", "ayah biologis",
      "tidak mengakui", "tidak diakui", "hamil di luar")),
    ({"KHI-185-1", "KHI-185-2", "ahli-waris-pengganti-185"},
     ("menggantikan", "pengganti", "meninggal lebih dulu",
      "wafat sebelum", "meninggal sebelum", "meninggal duluan",
      "sudah meninggal", "cucu", "digantikan",
      "kedudukan orang tua")),
    ({"KHI-209-1", "KHI-209-2", "wasiat-wajibah-209"},
     ("anak angkat", "mengangkat anak", "wasiat wajibah",
      "orang tua angkat", "diangkat anak")),
    ({"pekerja-platform-kemitraan", "UU-27-2026-102-2-4",
      "UU-27-2026-103-1", "PERPRES-27-2026-16",
      "PERPRES-27-2026-12"},
     ("platform", "ojol", "ojek", "kurir", "pengemudi", "driver",
      "mitra", "kemitraan", "algoritma", "suspend",
      "akun dibekukan", "akun dinonaktifkan")),
    ({"POJK-18-2017-22-26", "POJK-18-2017-18",
      "slik-data-disengketakan"},
     ("slik", "catatan kredit", "riwayat kredit",
      "informasi debitur", "skor kredit", "laporan debitur",
      "kredit macet", "blacklist", "nama bersih")),
    ({"UU-27-2026-87"},
     ("pkwt", "jangka waktu", "waktu tertentu", "tiga hari",
      "3 hari")),
    ({"PP-35-2021-18-20"},
     ("daftar tertutup", "penyerahan sebagian",
      "sebagian pekerjaan")),
    ({"UU-8-1999-4"},
     ("hak konsumen", "keamanan", "keselamatan", "kenyamanan",
      "advokasi", "penyelesaian sengketa", "barang dan jasa")),
    # Putaran 7: UU-1-1974-43-2 (delegasi PP kedudukan anak
    # luar kawin) menarik kueri waris umum pada penyesuaian
    # v1-v6 (W02 v6 teratas) padahal substansinya delegasi,
    # bukan pembagian waris; dokumen wasiat wajibah beda
    # agama menarik kueri penghalang waris beda agama (H02 v1)
    # yang dijawab KHI-171-C.
    ({"UU-1-1974-43-2"},
     ("peraturan pemerintah", "delegasi", "kedudukan anak",
      "anak luar kawin", "luar kawin")),
    ({"MA-368KAG-1995", "MA-51KAG-1999", "MA-16KAG-2010"},
     ("wasiat wajibah", "tetap menerima", "tetap mendapat",
      "jalan agar", "walaupun terhalang", "meskipun terhalang",
      "meskipun bukan ahli waris")),
    # Putaran 7: KHI-201/195-2 (batas wasiat sepertiga)
    # menarik kueri sisa radd dan perdamaian pembagian pada
    # penyesuaian; UUD-1945-28B-2 (hak anak) menarik kueri
    # waris berunsur anak perempuan yang bukan soal
    # kekerasan/diskriminasi anak (H06 v1). Tidak ada kueri
    # penyesuaian yang berharapan UUD-1945-28B-2.
    ({"KHI-201", "KHI-195-2"},
     ("wasiat", "sepertiga", "berwasiat", "memberikan harta",
      "tetangga", "bukan ahli waris")),
    ({"UUD-1945-28B-2"},
     ("kekerasan", "diskriminasi", "perlindungan anak",
      "tumbuh dan berkembang", "kelangsungan hidup",
      "hak anak")),
)


def _penanda_cocok(penanda, token_kueri, jarak_maks=JARAK_PENANDA):
    """Penanda cocok bila tokennya muncul berurutan berjarak terbatas.

    Putaran 4: pencocokan substring putaran 3 melewatkan penanda
    yang disela kata lain ("anak angkat" pada "anak laki-laki
    angkat"). Penanda kini cocok bila token-tokennya muncul dalam
    urutan yang sama dengan paling banyak `jarak_maks` token
    penyela di antara dua token penanda berurutan. Ini bukan
    tumpang-tindih token bebas: urutan dan jarak tetap dibatasi,
    sehingga token generik yang tersebar jauh tidak menggelembungkan
    kecocokan.
    """
    token_penanda = _token_frasa(penanda)
    if not token_penanda or not token_kueri:
        return False
    if len(token_penanda) == 1:
        return token_penanda[0] in token_kueri
    posisi = [i for i, t in enumerate(token_kueri)
              if t == token_penanda[0]]
    for mulai in posisi:
        kini = mulai
        cocok = True
        for tok in token_penanda[1:]:
            berikut = None
            for j in range(kini + 1,
                           min(len(token_kueri),
                               kini + 2 + jarak_maks)):
                if token_kueri[j] == tok:
                    berikut = j
                    break
            if berikut is None:
                cocok = False
                break
            kini = berikut
        if cocok:
            return True
    return False


def _penalti_pembeda(kueri, id_dokumen):
    """Penalti skor akhir untuk klaster pembeda tanpa penanda khas."""
    token_kueri = _token_frasa(kueri)
    for klaster, penanda in KLASTER_PEMBEDA:
        if id_dokumen in klaster and not any(
                _penanda_cocok(p, token_kueri) for p in penanda):
            return PENALTI_PEMBEDA
    return 0.0


# Pembeda tetangga waris adat (putaran 6). Korpus tidak memuat
# norma waris adat, tetapi kueri waris adat mirip leksikal dan
# semantik dengan dokumen waris KHI/UU Perkawinan sehingga
# lolos ambang luar korpus (X04 v5: 0,514 ditarik
# UU-1-1974-43-2; menekan dokumen waris saja tidak cukup
# karena dokumen tetangga berikutnya, UUD-1945-28B-2, tetap
# di atas ambang pada 0,426). Kueri yang memuat penanda adat
# kuat dan tidak memuat penanda rezim korpus menerima
# pengurang skor menyeluruh: setara menaikkan ambang efektif
# khusus untuk kueri berrezim di luar korpus itu, tanpa
# mengubah peringkat relatif antar dokumen. Kueri dalam
# korpus yang menyebut adat dalam konteks rezim korpus
# (penanda rezim ada) tidak terpengaruh. Penanda dan besaran
# disetel hanya pada korpus penyesuaian v1-v5; ambang umum
# 0,42 dipertahankan karena menaikkannya menambah flag
# keliru kueri dalam korpus pada penyesuaian.
PENALTI_ADAT = 0.12
PENANDA_ADAT = (
    "adat", "pusaka", "ulayat", "matrilineal", "patrilineal",
    "kerapatan", "mamak", "nagari", "kaum", "garis ibu",
    "garis keturunan ibu", "harta pusaka", "tanah ulayat",
    "waris adat", "kemenakan",
    # Putaran 7: penanda substantif adat daerah yang pada
    # korpus penyesuaian dan kueri kurasi menandai mekanika
    # pembagian adat di luar korpus (Bali, Batak, Dayak,
    # Minangkabau). Penanda ini hanya mengaktifkan pengurang
    # menyeluruh; kueri berpenanda rezim korpus dikecualikan.
    "awig-awig", "pakraman", "purusa", "predana", "sentana",
    "kawin keluar", "marga", "batak", "dayak", "minangkabau",
    "sanksi adat", "tetua adat", "mayorat", "tanah marga",
)
PENANDA_REZIM_KORPUS = (
    "khi", "faraid", "pengadilan agama", "kompilasi hukum islam",
    "hukum islam", "musyawarah", "perdamaian", "wasiat wajibah",
    "anak angkat", "ahli waris pengganti",
    # Putaran 7: korpus kini memuat dokumen jembatan waris
    # adat (UUD-1945-18B-2, UU-3-2006-PENJUMUM,
    # MA-4766KPDT-1998), sehingga kueri yang menanyakan
    # pengakuan, forum, pilihan hukum, atau kaidah
    # yurisprudensi adat adalah kueri dalam korpus dan tidak
    # menerima pengurang adat.
    "masyarakat hukum adat", "hak tradisional", "pilihan hukum",
    "hak opsi", "yurisprudensi", "putusan mahkamah agung",
    "perempuan bali", "anak perempuan bali", "pengadilan negeri",
)


def _penalti_adat(kueri):
    """Pengurang skor menyeluruh untuk kueri tetangga waris adat."""
    token_kueri = _token_frasa(kueri)
    if any(_penanda_cocok(p, token_kueri) for p in PENANDA_ADAT) \
            and not any(_penanda_cocok(p, token_kueri)
                        for p in PENANDA_REZIM_KORPUS):
        return PENALTI_ADAT
    return 0.0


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
        self.frasa_dokumen = [
            [_token_frasa(f) for f in d.get("frasa", [])]
            for d in self.dokumen]
        self.df_token = {}
        for frasa_doc in self.frasa_dokumen:
            for tf in frasa_doc:
                if len(tf) == 1:
                    self.df_token[tf[0]] = self.df_token.get(tf[0], 0) + 1

    def _skor_frasa(self, kueri):
        token_kueri = _token_frasa(kueri)
        if not token_kueri:
            return [0.0] * len(self.dokumen)
        mentah = []
        for frasa_doc in self.frasa_dokumen:
            cocok = sum(1 for tf in frasa_doc
                        if _frasa_cocok(tf, token_kueri, self.df_token))
            mentah.append(float(cocok))
        maks = max(mentah) if mentah else 0.0
        return [m / maks if maks else 0.0 for m in mentah]

    def _skor_token(self, kueri):
        token_kueri = set(_token(kueri))
        if not token_kueri:
            return [0.0] * len(self.dokumen)
        mentah = [len(token_kueri & td) / len(token_kueri)
                  for td in self.token_dokumen]
        maks = max(mentah) if mentah else 0.0
        return [m / maks if maks else 0.0 for m in mentah]

    def _skor_kata_kunci(self, kueri):
        """Campuran frasa utuh (0,7) dan tumpang-tindih token (0,3)."""
        fr = self._skor_frasa(kueri)
        tk = self._skor_token(kueri)
        return [0.7 * fr[i] + 0.3 * tk[i] for i in range(len(fr))]

    def cari(self, kueri, k=5):
        v = self.np.array(list(self.model.embed([kueri])))[0]
        v = v / self.np.linalg.norm(v)
        sim = self.vektor @ v
        kk = self._skor_kata_kunci(kueri)
        penalti_adat = _penalti_adat(kueri)
        akhir = [BOBOT_SEMANTIK * float(sim[i])
                 + (1 - BOBOT_SEMANTIK) * kk[i]
                 - _penalti_pembeda(kueri, self.dokumen[i]["id"])
                 - penalti_adat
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
