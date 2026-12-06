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

for rel in ["README.md", "LICENSE", "riset/peta-lab-legal-tech.md",
            "docassemble/intake-bantuan-hukum.yml",
            "glosarium/glosarium-legal-tech.csv",
            ".github/workflows/validate.yml"]:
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
for rel in ["README.md", "riset/peta-lab-legal-tech.md"]:
    md_path = ROOT / rel
    if not md_path.is_file():
        continue
    for target in re.findall(r"\]\(([^)]+)\)", md_path.read_text(encoding="utf-8")):
        target = target.strip().split("#")[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        if not (md_path.parent / target).exists():
            errors.append(f"{rel}: tautan relatif rusak: {target}")

# --- Workflow CI (peringatan: berkas workflow hanya dapat diubah
# --- pemilik akun atau App dengan izin workflows) ---
workflow_path = ROOT / ".github" / "workflows" / "validate.yml"
if workflow_path.is_file():
    workflow_text = workflow_path.read_text(encoding="utf-8")
    if "contents: read" not in workflow_text:
        warnings.append("workflow: permissions contents: read belum ada; tambahkan manual di .github/workflows/validate.yml")
    if "pyyaml" not in workflow_text.lower():
        warnings.append("workflow: langkah install PyYAML belum ada; pemeriksaan YAML mendalam belum berjalan di CI")

# --- Wawancara Docassemble ---
yml_path = ROOT / "docassemble" / "intake-bantuan-hukum.yml"
if yml_path.is_file():
    text = yml_path.read_text(encoding="utf-8")
    if "metadata:" not in text or "question:" not in text:
        errors.append("wawancara Docassemble: blok metadata/question tidak ditemukan")
    try:
        import yaml
    except ImportError:
        warnings.append("PyYAML tidak tersedia; pemeriksaan YAML mendalam dilewati")
        yaml = None
    if yaml is not None:
        try:
            docs = list(yaml.safe_load_all(text))
        except yaml.YAMLError as exc:
            errors.append(f"wawancara Docassemble: YAML tidak valid: {exc}")
            docs = []
        if docs and not all(isinstance(d, dict) for d in docs):
            errors.append("wawancara Docassemble: blok YAML bukan dict")
            docs = []
        meta = next((d["metadata"] for d in docs if "metadata" in d), None)
        if not meta or not meta.get("title"):
            errors.append("wawancara Docassemble: metadata.title tidak ditemukan")
        elif not isinstance(meta.get("version"), str):
            errors.append("wawancara Docassemble: metadata.version harus string (beri tanda kutip)")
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
                    errors.append("wawancara Docassemble: filename attachment tidak boleh memakai Mako")
            if d.get("mandatory") is True and "question" in d:
                mandatory_questions.append(d)
        for name in attachment_names:
            if not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", name):
                errors.append(f"wawancara Docassemble: nama attachment bukan identifier valid: {name!r}")
        final_atts = []
        if mandatory_questions:
            raw = mandatory_questions[-1].get("attachment") or []
            if isinstance(raw, list):
                final_atts = [a if isinstance(a, str) else str(a.get("name", "")) for a in raw]
        for name in attachment_names:
            if name not in final_atts:
                errors.append(f"wawancara Docassemble: attachment {name!r} tidak dirujuk di pertanyaan akhir")
        for v in checkbox_vars:
            if re.search(r"\$\{\s*" + re.escape(v) + r"\s*\}", text):
                errors.append(f"wawancara Docassemble: variabel checkboxes dicetak mentah: ${{ {v} }}")

for w in warnings:
    print("PERINGATAN:", w)
if errors:
    print("check: GAGAL")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("check: OK")
