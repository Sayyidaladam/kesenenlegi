#!/usr/bin/env python3
"""Pemeriksa berkas Lab Legal Tech — dijalankan CI pada setiap push.

Memeriksa: berkas wajib ada, CSV glosarium dapat dibaca dan setiap baris
punya 3 kolom, berkas wawancara Docassemble mempunyai blok metadata.
Tidak memeriksa kebenaran hukum apa pun — hanya kerapian berkas.
"""
import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []

for rel in ["README.md", "LICENSE", "riset/peta-lab-legal-tech.md",
            "docassemble/intake-bantuan-hukum.yml",
            "glosarium/glosarium-legal-tech.csv"]:
    if not (ROOT / rel).is_file():
        errors.append(f"berkas wajib hilang: {rel}")

csv_path = ROOT / "glosarium" / "glosarium-legal-tech.csv"
if csv_path.is_file():
    with csv_path.open(encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    if not rows or rows[0] != ["istilah_id", "istilah_en", "definisi_id"]:
        errors.append("header glosarium tidak sesuai skema")
    for i, row in enumerate(rows[1:], start=2):
        if len(row) != 3 or not all(cell.strip() for cell in row):
            errors.append(f"glosarium baris {i}: harus 3 kolom terisi")

yml_path = ROOT / "docassemble" / "intake-bantuan-hukum.yml"
if yml_path.is_file():
    text = yml_path.read_text(encoding="utf-8")
    if "metadata:" not in text or "question:" not in text:
        errors.append("wawancara Docassemble: blok metadata/question tidak ditemukan")

if errors:
    print("check: GAGAL")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("check: OK")
