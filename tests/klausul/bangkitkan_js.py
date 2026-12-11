#!/usr/bin/env python3
"""Bangkitkan alat9-klausul.js dari templat + kaidah-klausul.json (satu sumber data)."""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
data = json.loads((HERE / "kaidah-klausul.json").read_text(encoding="utf-8"))
templat = (HERE / "alat9-klausul-template.js").read_text(encoding="utf-8")
js = templat.replace("/*__KAIDAH_JSON__*/[]",
                     json.dumps(data["kaidah"], ensure_ascii=False))
out = HERE / "alat9-klausul.js"
out.write_text(js, encoding="utf-8")
print(f"Ditulis {out} dengan {len(data['kaidah'])} kaidah.")
