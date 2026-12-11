#!/usr/bin/env python3
"""Pemeriksa berkas Lab Legal Tech — dijalankan CI pada setiap push.

Memeriksa: berkas wajib ada, LICENSE sesuai repo ini, CSV glosarium dapat
dibaca tanpa duplikat, tautan relatif Markdown valid, dan wawancara
Docassemble terstruktur benar (metadata, attachment, variabel checkboxes).
Tidak memeriksa kebenaran hukum apa pun — hanya kerapian berkas.

Pemeriksaan YAML mendalam memakai PyYAML bila tersedia (CI memasangnya).
Tanpa PyYAML, pemeriksaan dasar tetap berjalan dengan peringatan.
"""
import csv
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []
warnings = []

INTERVIEWS = [
    "docassemble/kesenenlegi/data/questions/intake-bantuan-hukum.yml",
    "docassemble/kesenenlegi/data/questions/surat-kuasa-khusus.yml",
    "docassemble/kesenenlegi/data/questions/kalkulator-faraid.yml",
    "docassemble/kesenenlegi/data/questions/somasi.yml",
]

PACKAGE_FILES = [
    "setup.py",
    "MANIFEST.in",
    "docassemble/__init__.py",
    "docassemble/kesenenlegi/__init__.py",
]

for rel in ["README.md", "LICENSE", "riset/peta-lab-legal-tech.md",
            "glosarium/glosarium-legal-tech.csv",
            "taksonomi/taksonomi-masalah-hukum.csv",
            "taksonomi/README.md", "docs/index.html",
            "otak/README.md", "otak/peraturan.csv", "otak/pasal.csv",
            "otak/putusan.csv", "otak/pencarian_semantik.py",
            "tests/otak/test_pencarian_semantik.py",
            "tests/otak/korpus_holdout_kueri.json",
            "tests/otak/korpus_holdout_kueri_v2.json",
            "tests/otak/uji_holdout_kueri.py",
            "tests/tenggat/tenggat-data.json",
            "tests/tenggat/tenggat_reference.py",
            "tests/tenggat/kasus-uji.json",
            "tests/tenggat/run_kasus_uji.py",
            "tests/kronologi/kronologi_reference.py",
            "tests/kronologi/kasus-uji.json",
            "tests/kronologi/run_kasus_uji.py",
            "tests/klausul/kaidah-klausul.json",
            "tests/klausul/klausul_reference.py",
            "tests/klausul/kasus-uji.json",
            "tests/klausul/run_kasus_uji.py",
            "riset/holdout-pencarian-otak.md",
            "kajian-celah/temuan-celah.csv",
            ".github/workflows/validate.yml"] + INTERVIEWS + PACKAGE_FILES:
    if not (ROOT / rel).is_file():
        errors.append(f"berkas wajib hilang: {rel}")

# --- LICENSE harus milik repo ini, bukan salinan repo lain ---
license_path = ROOT / "LICENSE"
if license_path.is_file():
    license_text = license_path.read_text(encoding="utf-8")
    if "Lab Legal Tech" not in license_text:
        errors.append("LICENSE: tidak menyebut Lab Legal Tech")
    if "geometryqu" in license_text.lower():
        errors.append("LICENSE: masih menyebut geometryqu (repo lain)")
    if "MIT License" not in license_text:
        errors.append("LICENSE: teks MIT License tidak ditemukan")
    if "Creative Commons Attribution 4.0" not in license_text:
        errors.append("LICENSE: teks CC BY 4.0 tidak ditemukan")

# --- Glosarium CSV ---
csv_path = ROOT / "glosarium" / "glosarium-legal-tech.csv"
if csv_path.is_file():
    with csv_path.open(encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    if not rows or rows[0] != ["istilah_id", "istilah_en", "definisi_id"]:
        errors.append("header glosarium tidak sesuai skema")
    seen = set()
    for i, row in enumerate(rows[1:], start=2):
        if len(row) != 3 or not all(cell.strip() for cell in row):
            errors.append(f"glosarium baris {i}: harus 3 kolom terisi")
            continue
        key = row[0].strip().lower()
        if key in seen:
            errors.append(f"glosarium baris {i}: istilah duplikat: {row[0]}")
        seen.add(key)

# --- Tautan relatif Markdown harus menunjuk berkas yang ada ---
for rel in ["README.md", "riset/peta-lab-legal-tech.md", "otak/README.md"]:
    md_path = ROOT / rel
    if not md_path.is_file():
        continue
    for target in re.findall(r"\]\(([^)]+)\)", md_path.read_text(encoding="utf-8")):
        target = target.strip().split("#")[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        if not (md_path.parent / target).exists():
            errors.append(f"{rel}: tautan relatif rusak: {target}")

# --- Judul sub-bagian Markdown tidak boleh terduplikasi di bawah
# --- induk yang sama (blok tersalin dua kali lolos tanpa penjaga ini) ---
for md_path in sorted(ROOT.glob("riset/*.md")):
    parent = ""
    seen_headings = {}
    for i, line in enumerate(md_path.read_text(encoding="utf-8").splitlines(), start=1):
        m = re.match(r"^(#{2,3})\s+(.*)", line)
        if not m:
            continue
        level, title = m.group(1), m.group(2).strip()
        if level == "##":
            parent = title
        else:
            key = (parent, title)
            if key in seen_headings:
                errors.append(
                    f"{md_path.relative_to(ROOT)} baris {i}: judul sub-bagian "
                    f"duplikat di bawah '{parent}': {title} "
                    f"(pertama di baris {seen_headings[key]})")
            seen_headings[key] = i

# --- Workflow CI (peringatan: berkas workflow hanya dapat diubah
# --- pemilik akun atau App dengan izin workflows) ---
workflow_path = ROOT / ".github" / "workflows" / "validate.yml"
if workflow_path.is_file():
    workflow_text = workflow_path.read_text(encoding="utf-8")
    if "contents: read" not in workflow_text:
        warnings.append("workflow: permissions contents: read belum ada; tambahkan manual di .github/workflows/validate.yml")
    if "pyyaml" not in workflow_text.lower():
        warnings.append("workflow: langkah install PyYAML belum ada; pemeriksaan YAML mendalam belum berjalan di CI")

# --- Halaman publik Kesenen Legi harus membawa label kejujurannya ---
page_path = ROOT / "docs" / "index.html"
if page_path.is_file():
    page_text = page_path.read_text(encoding="utf-8")
    if "Kesenen Legi" not in page_text:
        errors.append("docs/index.html: nama Kesenen Legi tidak ditemukan")
    if "belum diuji di server" not in page_text:
        errors.append("docs/index.html: label status 'belum diuji di server' hilang")
    if "bukan nasihat hukum" not in page_text:
        errors.append("docs/index.html: penafian 'bukan nasihat hukum' hilang")

# --- Wawancara Docassemble ---
try:
    import yaml
except ImportError:
    warnings.append("PyYAML tidak tersedia; pemeriksaan YAML mendalam dilewati")
    yaml = None

for rel in INTERVIEWS:
    yml_path = ROOT / rel
    if not yml_path.is_file():
        continue
    text = yml_path.read_text(encoding="utf-8")
    if "metadata:" not in text or "question:" not in text:
        errors.append(f"{rel}: blok metadata/question tidak ditemukan")
    if yaml is None:
        continue
    try:
        docs = list(yaml.safe_load_all(text))
    except yaml.YAMLError as exc:
        errors.append(f"{rel}: YAML tidak valid: {exc}")
        continue
    if docs and not all(isinstance(d, dict) for d in docs):
        errors.append(f"{rel}: blok YAML bukan dict")
        continue
    meta = next((d["metadata"] for d in docs if "metadata" in d), None)
    if not meta or not meta.get("title"):
        errors.append(f"{rel}: metadata.title tidak ditemukan")
    elif not isinstance(meta.get("version"), str):
        errors.append(f"{rel}: metadata.version harus string (beri tanda kutip)")
    checkbox_vars = set()
    attachment_names = []
    mandatory_questions = []
    for d in docs:
        for f in d.get("fields") or []:
            if isinstance(f, dict) and f.get("datatype") == "checkboxes":
                for v in f.values():
                    if isinstance(v, str) and re.match(r"^[A-Za-z_]\w*$", v.strip()):
                        checkbox_vars.add(v.strip())
        if isinstance(d.get("attachment"), dict):
            attachment_names.append(str(d["attachment"].get("name", "")))
            if "${" in str(d["attachment"].get("filename", "")):
                errors.append(f"{rel}: filename attachment tidak boleh memakai Mako")
        if d.get("mandatory") is True and "question" in d:
            mandatory_questions.append(d)
    for name in attachment_names:
        if not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", name):
            errors.append(f"{rel}: nama attachment bukan identifier valid: {name!r}")
    final_atts = []
    if mandatory_questions:
        raw = mandatory_questions[-1].get("attachment") or []
        if isinstance(raw, list):
            final_atts = [a if isinstance(a, str) else str(a.get("name", "")) for a in raw]
    for name in attachment_names:
        if name not in final_atts:
            errors.append(f"{rel}: attachment {name!r} tidak dirujuk di pertanyaan akhir")
    for v in checkbox_vars:
        if re.search(r"\$\{\s*" + re.escape(v) + r"\s*\}", text):
            errors.append(f"{rel}: variabel checkboxes dicetak mentah: ${{ {v} }}")

# --- Taksonomi masalah hukum ---
taxonomy_path = ROOT / "taksonomi" / "taksonomi-masalah-hukum.csv"
taxonomy_l1_labels = []
if taxonomy_path.is_file():
    with taxonomy_path.open(encoding="utf-8") as fh:
        trows = list(csv.reader(fh))
    expected_header = ["kode", "level", "kode_induk", "label_id", "label_en",
                       "definisi_id", "kata_kunci", "forum_utama",
                       "contoh_masalah", "rujukan"]
    if not trows or trows[0] != expected_header:
        errors.append("taksonomi: header tidak sesuai skema")
        trows = [expected_header]
    by_code = {}
    children = {}
    for i, row in enumerate(trows[1:], start=2):
        if len(row) != len(expected_header):
            errors.append(f"taksonomi baris {i}: harus {len(expected_header)} kolom")
            continue
        kode, level, induk, label_id = row[0].strip(), row[1].strip(), row[2].strip(), row[3].strip()
        if kode in by_code:
            errors.append(f"taksonomi baris {i}: kode duplikat: {kode}")
        by_code[kode] = row
        children.setdefault(induk, []).append(kode)
        segments = kode.split("-")
        if level not in ("1", "2", "3") or len(segments) != int(level) or not re.match(r"^[A-Z]{3,4}$", segments[0]):
            errors.append(f"taksonomi baris {i}: kode/level tidak konsisten: {kode} level {level}")
        if level == "1":
            taxonomy_l1_labels.append(label_id)
            if induk:
                errors.append(f"taksonomi baris {i}: level 1 tidak boleh punya kode_induk")
        else:
            if induk not in by_code and induk not in [r[0] for r in trows[1:]]:
                errors.append(f"taksonomi baris {i}: kode_induk tidak ditemukan: {induk}")
            if not kode.startswith(induk + "-"):
                errors.append(f"taksonomi baris {i}: kode {kode} tidak diawali induk {induk}")
        if not label_id or not row[5].strip():
            errors.append(f"taksonomi baris {i}: label_id/definisi_id kosong")
        if level == "3":
            keywords = [k.strip() for k in row[6].split(";") if k.strip()]
            if len(keywords) < 2:
                errors.append(f"taksonomi baris {i}: sub-isu harus punya minimal 2 kata kunci")
            if not row[7].strip() or not row[8].strip() or not row[9].strip():
                errors.append(f"taksonomi baris {i}: forum_utama/contoh_masalah/rujukan kosong")
    for kode, row in by_code.items():
        if row[1].strip() == "1" and len(children.get(kode, [])) < 2:
            errors.append(f"taksonomi: bidang {kode} harus punya minimal 2 kategori")
        if row[1].strip() == "2" and not children.get(kode):
            errors.append(f"taksonomi: kategori {kode} harus punya minimal 1 sub-isu")

# --- Kategori intake harus sama dengan bidang taksonomi ---
if yaml is not None and taxonomy_l1_labels:
    intake_path = ROOT / "docassemble" / "kesenenlegi" / "data" / "questions" / "intake-bantuan-hukum.yml"
    if intake_path.is_file():
        try:
            intake_docs = list(yaml.safe_load_all(intake_path.read_text(encoding="utf-8")))
        except yaml.YAMLError:
            intake_docs = []
        choices = None
        for d in intake_docs:
            if not isinstance(d, dict):
                continue
            for f in d.get("fields") or []:
                if isinstance(f, dict) and f.get("Kategori masalah") == "kategori_masalah":
                    choices = f.get("choices")
        if choices != taxonomy_l1_labels + ["Lainnya"]:
            errors.append("intake: pilihan Kategori masalah tidak sama dengan bidang taksonomi + Lainnya")

# --- Korpus otak (second brain) dan register temuan celah ---
def _read_csv(rel, expected_header):
    path = ROOT / rel
    if not path.is_file():
        return []
    with path.open(encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    if not rows or rows[0] != expected_header:
        errors.append(f"{rel}: header tidak sesuai skema")
        return []
    out = []
    for i, row in enumerate(rows[1:], start=2):
        if len(row) != len(expected_header):
            errors.append(f"{rel} baris {i}: harus {len(expected_header)} kolom")
            continue
        out.append((i, [c.strip() for c in row]))
    return out


def _tokens(cell):
    return [t.strip() for t in cell.split(";") if t.strip()]


_tax_codes = set()
_tax_l1 = set()
if taxonomy_path.is_file():
    with taxonomy_path.open(encoding="utf-8") as fh:
        for row in list(csv.reader(fh))[1:]:
            if len(row) >= 2:
                _tax_codes.add(row[0].strip())
                if row[1].strip() == "1":
                    _tax_l1.add(row[0].strip())

_temuan_rows = _read_csv(
    "kajian-celah/temuan-celah.csv",
    ["kode_temuan", "peraturan", "pasal_objek", "jenis_celah", "batu_uji",
     "pasal_pembanding", "uraian_pertentangan", "dampak_warga", "jalur",
     "kekuatan_bukti", "calon_pemohon", "status", "sumber"])
_temuan_codes = set()
_STATUS_TANGGA = {"kandidat", "temuan terverifikasi", "dossier selesai",
                  "siap tinjau", "keputusan pengguna", "gugur",
                  "berperkara", "diputus"}
for i, r in _temuan_rows:
    kode = r[0]
    if kode in _temuan_codes:
        errors.append(f"temuan-celah baris {i}: kode duplikat: {kode}")
    _temuan_codes.add(kode)
    for tok in _tokens(r[3]):
        if tok not in {f"C{n}" for n in range(1, 9)}:
            errors.append(f"temuan-celah baris {i}: jenis_celah tidak dikenal: {tok}")
    if r[8] not in ("MK", "MA", "harmonisasi"):
        errors.append(f"temuan-celah baris {i}: jalur harus MK/MA/harmonisasi")
    if r[9] not in ("1", "2", "3", "4", "5"):
        errors.append(f"temuan-celah baris {i}: kekuatan_bukti harus 1-5")
    if r[11] not in _STATUS_TANGGA:
        errors.append(f"temuan-celah baris {i}: status di luar tangga: {r[11]}")
    if not r[5] or not r[12]:
        errors.append(f"temuan-celah baris {i}: pasal_pembanding/sumber kosong")

_peraturan_rows = _read_csv(
    "otak/peraturan.csv",
    ["id_peraturan", "jenis", "nomor", "tahun", "judul", "hierarki",
     "tanggal_pengundangan", "status", "id_induk_delegasi",
     "kode_bidang_taksonomi", "sumber_url", "tanggal_cek", "catatan"])
_peraturan_ids = {r[0] for _, r in _peraturan_rows}
for i, r in _peraturan_rows:
    if [x[0] for _, x in _peraturan_rows].count(r[0]) > 1:
        errors.append(f"otak/peraturan baris {i}: id duplikat: {r[0]}")
    if r[7] not in ("berlaku", "diubah", "dicabut", "pedoman"):
        errors.append(f"otak/peraturan baris {i}: status tidak dikenal: {r[7]}")
    if r[8] and r[8] not in _peraturan_ids:
        errors.append(f"otak/peraturan baris {i}: induk delegasi tidak ditemukan: {r[8]}")
    for tok in _tokens(r[9]):
        if _tax_l1 and tok not in _tax_l1:
            errors.append(f"otak/peraturan baris {i}: kode bidang bukan bidang taksonomi: {tok}")
    if not r[10].startswith(("http://", "https://")):
        errors.append(f"otak/peraturan baris {i}: sumber_url harus URL resmi")
    if not re.match(r"^\d{4}(-\d{2}(-\d{2})?)?$", r[11]):
        errors.append(f"otak/peraturan baris {i}: tanggal_cek harus YYYY[-MM[-DD]]")

_pasal_rows = _read_csv(
    "otak/pasal.csv",
    ["id_pasal", "id_peraturan", "pasal", "ayat", "ringkasan_norma",
     "jenis_norma", "frasa_kunci", "sumber_url", "kode_temuan_terkait"])
_pasal_ids = set()
for i, r in _pasal_rows:
    if r[0] in _pasal_ids:
        errors.append(f"otak/pasal baris {i}: id duplikat: {r[0]}")
    _pasal_ids.add(r[0])
    if r[1] not in _peraturan_ids:
        errors.append(f"otak/pasal baris {i}: id_peraturan tidak ditemukan: {r[1]}")
    if r[5] not in ("kewenangan", "hak", "larangan", "kewajiban",
                    "prosedur", "sanksi", "definisi"):
        errors.append(f"otak/pasal baris {i}: jenis_norma tidak dikenal: {r[5]}")
    if not r[7].startswith(("http://", "https://")):
        errors.append(f"otak/pasal baris {i}: sumber_url harus URL resmi")
    for tok in _tokens(r[8]):
        if tok not in _temuan_codes:
            errors.append(f"otak/pasal baris {i}: kode temuan tidak ditemukan: {tok}")

_putusan_rows = _read_csv(
    "otak/putusan.csv",
    ["id_putusan", "forum", "nomor", "tanggal", "amar_ringkas",
     "id_pasal_ditafsir", "nilai_preseden", "kode_subisu", "sumber_url",
     "catatan"])
_putusan_ids = set()
for i, r in _putusan_rows:
    if r[0] in _putusan_ids:
        errors.append(f"otak/putusan baris {i}: id duplikat: {r[0]}")
    _putusan_ids.add(r[0])
    for tok in _tokens(r[5]):
        if tok not in _pasal_ids:
            errors.append(f"otak/putusan baris {i}: pasal ditafsir tidak ditemukan: {tok}")
    for tok in _tokens(r[7]):
        if _tax_codes and tok not in _tax_codes:
            errors.append(f"otak/putusan baris {i}: kode sub-isu tidak ditemukan: {tok}")
    if not r[8].startswith(("http://", "https://")):
        errors.append(f"otak/putusan baris {i}: sumber_url harus URL resmi")

_known_nodes = _tax_codes | _pasal_ids | _peraturan_ids | _putusan_ids | _temuan_codes
for md_path in sorted((ROOT / "otak" / "konsep").glob("*.md")):
    for target in re.findall(r"\[\[([^\]]+)\]\]", md_path.read_text(encoding="utf-8")):
        if target.strip() not in _known_nodes:
            errors.append(
                f"{md_path.relative_to(ROOT)}: wikilink tidak dikenal: {target.strip()}")

for w in warnings:
    print("PERINGATAN:", w)
if errors:
    print("check: GAGAL")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("check: OK")
