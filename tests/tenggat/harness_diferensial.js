#!/usr/bin/env node
// Harness diferensial Alat 7: JS peramban vs keluaran harapan acuan Python.
const fs = require("fs");
const assert = require("assert");
const path = require("path");
const [, , jsPath, ...jsonPaths] = process.argv;
const { hitungTenggat } = require(path.resolve(jsPath));
let total = 0, mismatch = 0;
for (const jp of jsonPaths) {
  const kasus = JSON.parse(fs.readFileSync(jp, "utf8"));
  for (const k of kasus) {
    total++;
    const hasil = hitungTenggat(k.jenis, k.pemicu, k.hari_ini, k.opsi || {});
    try {
      assert.deepStrictEqual(hasil, k.harap_keluaran);
    } catch (e) {
      mismatch++;
      console.log("MISMATCH " + k.nama + ": " + e.message.split("\n")[0]);
    }
  }
}
console.log(`Harness diferensial tenggat: ${total - mismatch}/${total} cocok, mismatch=${mismatch}`);
process.exit(mismatch ? 1 : 0);
