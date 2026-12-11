#!/usr/bin/env python3
"""Bangkitkan alat7-tenggat.js dari templat + tenggat-data.json."""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
data = json.loads((HERE / "tenggat-data.json").read_text(encoding="utf-8"))
templat = (HERE / "alat7-tenggat-template.js").read_text(encoding="utf-8")
js = templat.replace("/*__TENGGAT_JSON__*/{}",
                     json.dumps(data, ensure_ascii=False))
out = HERE / "alat7-tenggat.js"
out.write_text(js, encoding="utf-8")
print(f"Ditulis {out} dengan {len(data['tenggat'])} tenggat.")
