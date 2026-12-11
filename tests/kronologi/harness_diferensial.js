#!/usr/bin/env node
// Harness diferensial Alat 8: JS peramban vs keluaran harapan acuan Python.
// Pakai: node harness_diferensial.js <berkas-js> <harapan-suite.json> <harapan-kombinasi.json>
const fs = require("fs");
const assert = require("assert");
const [, , jsPath, ...jsonPaths] = process.argv;
const { prosesKronologi } = require(require("path").resolve(jsPath));
let total = 0, mismatch = 0;
for (const jp of jsonPaths) {
  const kasus = JSON.parse(fs.readFileSync(jp, "utf8"));
  for (const k of kasus) {
    total++;
    const hasil = prosesKronologi(k.baris);
    try {
      assert.deepStrictEqual(hasil, k.harap_keluaran);
    } catch (e) {
      mismatch++;
      console.log("MISMATCH " + k.nama + ": " + e.message.split("\n")[0]);
    }
  }
}
console.log(`Harness diferensial kronologi: ${total - mismatch}/${total} cocok, mismatch=${mismatch}`);
process.exit(mismatch ? 1 : 0);
