#!/usr/bin/env python3
"""Reference implementation: kalkulator faraid v0.1 (kesenenlegi).

Scope heirs: suami, istri (1-4), ayah, ibu, anak laki-laki,
anak perempuan, kakek (ayahnya ayah), nenek ibu, nenek ayah,
saudara laki-laki kandung, saudara perempuan kandung,
saudara seibu (laki-laki/perempuan dihitung sama),
saudara laki-laki seayah, saudara perempuan seayah,
paman kandung, paman seayah, anak laki-laki paman kandung,
anak laki-laki paman seayah. Anak perempuan paman adalah
dzawil arham dan tidak dimodelkan.

Kakek bersama saudara kandung diatur parameter mode_kakek:
- "hanafi" (bawaan): kakek menggantikan ayah dan menghalangi saudara
  kandung (pendapat Abu Hanifah).
- "syafii": muqasamah — kakek tidak menghalangi saudara; ia mengambil
  yang terbesar dari muqasamah (berbagi sebagai saudara laki-laki),
  sepertiga sisa, atau 1/6 harta (bila ada ahli waris fard lain);
  tanpa ahli waris fard lain, yang terbesar dari muqasamah atau
  sepertiga harta. Termasuk prosedur akdariyyah. Pendapat ini juga
  dipegang Maliki dan Hanbali dengan rincian yang sama pada cakupan v0.1.

Chosen positions (documented in docs/faraid/kaidah-kalkulator-faraid.md):
- Radd (keputusan 5 Desember 2026): mode fikih mengikuti jumhur —
  pasangan tidak menerima radd; bila hanya pasangan yang tersisa
  sebagai ahli waris fard, sisa masuk baitul mal (kelompok
  "baitul_mal"). Mode KHI mengikuti Pasal 193 KHI — sisa dibagi
  berimbang di antara dzawil furud termasuk pasangan.
- Musytarakah: saudara kandung ikut berbagi sepertiga saudara seibu
  secara sama rata (Syafi'i & Maliki).
- Ibu terhalang turun ke 1/6 oleh dua saudara atau lebih, termasuk
  saudara yang terhalang oleh ayah/kakek (jumhur).
All arithmetic uses fractions.Fraction; shares always sum to exactly 1.
"""
from fractions import Fraction

F = Fraction


def _hitung_inti(h, mode_kakek="hanafi", radd_pasangan=False):
    """Core faraid computation (fikih) on effective heir counts."""
    suami = h.get("suami", 0)
    istri = h.get("istri", 0)
    ayah = h.get("ayah", 0)
    ibu = h.get("ibu", 0)
    anak_lk = h.get("anak_laki", 0)
    anak_pr = h.get("anak_perempuan", 0)
    kakek = h.get("kakek", 0)
    nenek_ibu = h.get("nenek_ibu", 0)
    nenek_ayah = h.get("nenek_ayah", 0)
    sdra_lk = h.get("saudara_laki_kandung", 0)
    sdra_pr = h.get("saudara_perempuan_kandung", 0)
    seibu = h.get("saudara_seibu", 0)
    say_lk = h.get("saudara_laki_seayah", 0)
    say_pr = h.get("saudara_perempuan_seayah", 0)
    paman_kandung = h.get("paman_kandung", 0)
    paman_seayah = h.get("paman_seayah", 0)
    anak_paman_kandung = h.get("anak_paman_kandung", 0)
    anak_paman_seayah = h.get("anak_paman_seayah", 0)

    ada_anak = (anak_lk + anak_pr) > 0
    ada_anak_lk = anak_lk > 0
    jumlah_saudara = sdra_lk + sdra_pr + seibu + say_lk + say_pr
    syafii = mode_kakek == "syafii"

    shares = {}

    # --- Hijab (blocking) ---
    kakek_aktif = kakek > 0 and ayah == 0
    nenek_ibu_aktif = nenek_ibu > 0 and ibu == 0
    nenek_ayah_aktif = nenek_ayah > 0 and ibu == 0 and ayah == 0
    # Syafi'i: grandfather does not block full siblings (muqasamah instead).
    sdra_kandung_aktif = (sdra_lk + sdra_pr) > 0 and not ada_anak_lk and ayah == 0 \
        and (syafii or not kakek_aktif)
    seibu_aktif = seibu > 0 and not ada_anak and ayah == 0 and not kakek_aktif
    # Saudara seayah terhalang oleh ayah, anak laki-laki, saudara
    # laki-laki kandung, dan saudara perempuan kandung yang menjadi
    # asabah bersama anak perempuan (kedudukannya seperti saudara
    # laki-laki kandung). Kakek pendapat Abu Hanifah menghalanginya
    # seperti saudara kandung.
    kandung_pr_asabah = sdra_kandung_aktif and sdra_pr > 0 and sdra_lk == 0 \
        and anak_pr > 0
    seayah_aktif = (say_lk + say_pr) > 0 and not ada_anak_lk and ayah == 0 \
        and sdra_lk == 0 and (syafii or not kakek_aktif) \
        and not kandung_pr_asabah
    # Muqasamah Syafi'i: peserta adalah saudara kandung; bila tidak ada
    # saudara kandung, saudara seayah diperlakukan seperti kandung
    # (keputusan desain menunggu validasi praktisi). Akdariyyah hanya
    # berlaku untuk saudara perempuan kandung (tidak berubah).
    muqasamah = syafii and kakek_aktif and (sdra_kandung_aktif or seayah_aktif)
    muq_seayah = muqasamah and not sdra_kandung_aktif
    if muq_seayah:
        muq_lk, muq_pr = say_lk, say_pr
        muq_kunci_lk, muq_kunci_pr = "saudara_laki_seayah", "saudara_perempuan_seayah"
    else:
        muq_lk, muq_pr = sdra_lk, sdra_pr
        muq_kunci_lk, muq_kunci_pr = "saudara_laki_kandung", "saudara_perempuan_kandung"

    # --- Fard shares (grandfather/siblings handled below in muqasamah) ---
    if suami:
        shares["suami"] = F(1, 4) if ada_anak else F(1, 2)
    if istri:
        shares["istri"] = F(1, 8) if ada_anak else F(1, 4)

    # Umariyyah / gharrawain: spouse + mother + father only
    umariyyah = (suami or istri) and ibu and ayah and not ada_anak and jumlah_saudara == 0 \
        and not kakek_aktif and not nenek_ibu_aktif and not nenek_ayah_aktif
    if ibu:
        if umariyyah:
            spouse_share = shares.get("suami", shares.get("istri", F(0)))
            shares["ibu"] = (1 - spouse_share) * F(1, 3)
        elif ada_anak or jumlah_saudara >= 2:
            shares["ibu"] = F(1, 6)
        else:
            shares["ibu"] = F(1, 3)

    nenek_total_aktif = (1 if nenek_ibu_aktif else 0) + (1 if nenek_ayah_aktif else 0)
    if nenek_total_aktif:
        shares["nenek"] = F(1, 6)

    if ayah and ada_anak:
        shares["ayah"] = F(1, 6)
    if kakek_aktif and ada_anak and not muqasamah:
        shares["kakek"] = F(1, 6)

    if anak_pr and not ada_anak_lk:
        shares["anak_perempuan"] = F(1, 2) if anak_pr == 1 else F(2, 3)

    if sdra_kandung_aktif and sdra_pr and not sdra_lk and not ada_anak and not muqasamah:
        shares["saudara_perempuan_kandung"] = F(1, 2) if sdra_pr == 1 else F(2, 3)

    # Saudara perempuan seayah: 1/2 sendiri, 2/3 berdua atau lebih;
    # bersama satu saudara perempuan kandung mendapat takmilah 1/6;
    # bersama dua saudara perempuan kandung atau lebih tidak mendapat
    # fard (2/3 sudah habis), kecuali bersama saudara laki-laki
    # seayah sebagai asabah.
    if seayah_aktif and say_pr and not say_lk and not ada_anak and not muqasamah:
        if sdra_kandung_aktif and sdra_pr == 1:
            shares["saudara_perempuan_seayah"] = F(1, 6)
        elif not sdra_kandung_aktif:
            shares["saudara_perempuan_seayah"] = F(1, 2) if say_pr == 1 else F(2, 3)

    if seibu_aktif:
        shares["saudara_seibu"] = F(1, 6) if seibu == 1 else F(1, 3)

    total_fard = sum(shares.values(), F(0))
    sisa = 1 - total_fard

    # --- Muqasamah: grandfather shares with full siblings (Syafi'i) ---
    akdariyyah_selesai = False
    if muqasamah:
        units_sib = 2 * muq_lk + muq_pr
        if total_fard == 0:
            # No fard heirs: best of muqasamah or 1/3 of the estate.
            gf = max(F(1, 3), F(2, 2 + units_sib))
            shares["kakek"] = gf
            sib_pool = 1 - gf
        elif not muq_seayah and muq_lk == 0 and not ada_anak and sisa <= F(1, 6):
            # Akdariyyah: assign sister(s) their fard and grandfather 1/6,
            # apply 'aul, then combine grandfather+sisters and split 2:1.
            shares["kakek"] = F(1, 6)
            shares[muq_kunci_pr] = F(1, 2) if muq_pr == 1 else F(2, 3)
            total = sum(shares.values(), F(0))
            shares = {k: v / total for k, v in shares.items()}
            pool = shares["kakek"] + shares[muq_kunci_pr]
            units = 2 + muq_pr
            shares["kakek"] = pool * F(2, units)
            shares[muq_kunci_pr] = pool * F(muq_pr, units)
            akdariyyah_selesai = True
            sib_pool = F(0)
        else:
            muq = sisa * F(2, 2 + units_sib) if sisa > 0 else F(0)
            gf = max(F(1, 6), sisa / 3 if sisa > 0 else F(0), muq)
            shares["kakek"] = gf
            sib_pool = sisa - gf
        if not akdariyyah_selesai and sib_pool > 0:
            if muq_lk:
                shares[muq_kunci_lk] = sib_pool * F(2 * muq_lk, units_sib)
            if muq_pr:
                shares[muq_kunci_pr] = sib_pool * F(muq_pr, units_sib)
        total_fard = sum(shares.values(), F(0))
        sisa = 1 - total_fard

    # --- Musytarakah: full brothers share the maternal third ---
    musytarakah = (
        suami and seibu_aktif and seibu >= 2 and sdra_kandung_aktif and sdra_lk > 0
        and sisa == 0 and not muqasamah
    )
    if musytarakah:
        third = shares["saudara_seibu"]
        per = third / (seibu + sdra_lk)
        shares["saudara_seibu"] = per * seibu
        shares["saudara_laki_kandung"] = per * sdra_lk
        sisa = F(0)

    # --- 'Asabah (residue) ---
    if sisa > 0 and not muqasamah:
        if ada_anak_lk:
            units = 2 * anak_lk + anak_pr
            shares["anak_laki"] = sisa * F(2 * anak_lk, units)
            if anak_pr:
                shares["anak_perempuan"] = sisa * F(anak_pr, units)
            sisa = F(0)
        elif ayah:
            shares["ayah"] = shares.get("ayah", F(0)) + sisa
            sisa = F(0)
        elif kakek_aktif:
            shares["kakek"] = shares.get("kakek", F(0)) + sisa
            sisa = F(0)
        elif sdra_kandung_aktif and sdra_lk:
            units = 2 * sdra_lk + sdra_pr
            shares["saudara_laki_kandung"] = sisa * F(2 * sdra_lk, units)
            if sdra_pr:
                shares["saudara_perempuan_kandung"] = sisa * F(sdra_pr, units)
            sisa = F(0)
        elif sdra_kandung_aktif and sdra_pr and anak_pr:
            # 'asabah ma'a al-ghayr: sisters with daughters
            shares["saudara_perempuan_kandung"] = sisa
            sisa = F(0)
        elif seayah_aktif and say_lk:
            units = 2 * say_lk + say_pr
            shares["saudara_laki_seayah"] = sisa * F(2 * say_lk, units)
            if say_pr:
                shares["saudara_perempuan_seayah"] = sisa * F(say_pr, units)
            sisa = F(0)
        elif seayah_aktif and say_pr and anak_pr:
            # 'asabah ma'a al-ghayr: paternal sisters with daughters
            shares["saudara_perempuan_seayah"] = sisa
            sisa = F(0)
        elif h.get("keponakan_laki", 0):
            # SEMA 3/2015 (lapisan KHI memasang ini hanya bila pewaris
            # tanpa anak dan saudara kandung meninggal lebih dulu):
            # anak laki-laki saudara kandung menjadi ahli waris asabah.
            shares["keponakan_laki"] = sisa
            sisa = F(0)
        elif paman_kandung:
            # Paman kandung (saudara laki-laki kandung ayah) adalah
            # asabah bi nafsih sesudah urutan asabah yang lebih dekat.
            shares["paman_kandung"] = sisa
            sisa = F(0)
        elif paman_seayah:
            shares["paman_seayah"] = sisa
            sisa = F(0)
        elif anak_paman_kandung:
            # Anak laki-laki paman kandung: asabah bi nafsih sesudah
            # paman; urutan rinci pinjaman fikih (Pasal 174 KHI
            # menyebut ahli waris tanpa besaran), keputusan desain
            # menunggu validasi praktisi.
            shares["anak_paman_kandung"] = sisa
            sisa = F(0)
        elif anak_paman_seayah:
            shares["anak_paman_seayah"] = sisa
            sisa = F(0)

    # --- 'Aul / Radd ---
    if sisa < 0:
        factor = 1 / total_fard
        shares = {k: v * factor for k, v in shares.items()}
        sisa = F(0)
    elif sisa > 0:
        # Radd: mode fikih (jumhur) mengecualikan pasangan; sisa ke
        # baitul mal bila hanya pasangan tersisa. Mode KHI (Pasal 193)
        # membagi sisa berimbang di antara dzawil furud termasuk pasangan.
        if radd_pasangan:
            radd_keys = list(shares.keys())
        else:
            radd_keys = [k for k in shares if k not in ("suami", "istri")]
        if radd_keys:
            base = sum(shares[k] for k in radd_keys)
            for k in radd_keys:
                shares[k] += sisa * shares[k] / base
        else:
            shares["baitul_mal"] = sisa
        sisa = F(0)

    # --- Per-person splits ---
    per_orang = {}
    if "baitul_mal" in shares:
        per_orang["baitul_mal"] = shares["baitul_mal"]
    for tunggal in ("suami", "ayah", "ibu", "kakek"):
        if tunggal in shares:
            per_orang[tunggal] = shares[tunggal]
    if istri:
        per_orang["istri"] = shares["istri"] / istri
    if anak_lk and "anak_laki" in shares:
        per_orang["anak_laki"] = shares["anak_laki"] / anak_lk
    if anak_pr and "anak_perempuan" in shares:
        per_orang["anak_perempuan"] = shares["anak_perempuan"] / anak_pr
    if nenek_total_aktif and "nenek" in shares:
        if nenek_ibu_aktif:
            per_orang["nenek_ibu"] = shares["nenek"] / nenek_total_aktif
        if nenek_ayah_aktif:
            per_orang["nenek_ayah"] = shares["nenek"] / nenek_total_aktif
    if sdra_lk and "saudara_laki_kandung" in shares:
        per_orang["saudara_laki_kandung"] = shares["saudara_laki_kandung"] / sdra_lk
    if sdra_pr and "saudara_perempuan_kandung" in shares:
        per_orang["saudara_perempuan_kandung"] = shares["saudara_perempuan_kandung"] / sdra_pr
    if seibu and "saudara_seibu" in shares:
        per_orang["saudara_seibu"] = shares["saudara_seibu"] / seibu
    if say_lk and "saudara_laki_seayah" in shares:
        per_orang["saudara_laki_seayah"] = shares["saudara_laki_seayah"] / say_lk
    if say_pr and "saudara_perempuan_seayah" in shares:
        per_orang["saudara_perempuan_seayah"] = shares["saudara_perempuan_seayah"] / say_pr
    if h.get("keponakan_laki", 0) and "keponakan_laki" in shares:
        per_orang["keponakan_laki"] = shares["keponakan_laki"] / h["keponakan_laki"]
    if paman_kandung and "paman_kandung" in shares:
        per_orang["paman_kandung"] = shares["paman_kandung"] / paman_kandung
    if paman_seayah and "paman_seayah" in shares:
        per_orang["paman_seayah"] = shares["paman_seayah"] / paman_seayah
    if anak_paman_kandung and "anak_paman_kandung" in shares:
        per_orang["anak_paman_kandung"] = shares["anak_paman_kandung"] / anak_paman_kandung
    if anak_paman_seayah and "anak_paman_seayah" in shares:
        per_orang["anak_paman_seayah"] = shares["anak_paman_seayah"] / anak_paman_seayah

    return {"kelompok": shares, "per_orang": per_orang}


def pisah_harta_bersama(rumah_tangga, harta_bawaan=0, pisah_harta=False):
    """Pisahkan harta bersama sebelum faraid (Pasal 96 ayat (1) KHI).

    ``rumah_tangga``: daftar nilai harta bersama tiap rumah tangga
    (satu entri per perkawinan; poligami memakai Pasal 190 KHI —
    tiap istri berhak atas separuh gono-gini rumah tangganya).
    ``pisah_harta``: True bila ada perjanjian perkawinan pisah harta,
    sehingga tidak ada harta bersama yang dipisah.

    Returns (bagian_pasangan, harta_warisan): bagian pasangan yang
    hidup adalah separuh tiap harta bersama; harta warisan adalah
    harta bawaan ditambah separuh pewaris dari tiap harta bersama.
    """
    total_bersama = sum((F(x) for x in rumah_tangga), F(0))
    if pisah_harta:
        return F(0), F(harta_bawaan) + total_bersama
    bagian_pasangan = total_bersama / 2
    return bagian_pasangan, F(harta_bawaan) + total_bersama / 2


def _setara_anak(eff, mode_kakek, n_lk, n_pr):
    """Bagian wasiat wajibah setara anak kandung (bayangan hitung)."""
    if not (n_lk or n_pr):
        return F(0), {}
    bayangan = dict(eff)
    bayangan["anak_laki"] = bayangan.get("anak_laki", 0) + n_lk
    bayangan["anak_perempuan"] = bayangan.get("anak_perempuan", 0) + n_pr
    hasil = _hitung_inti(bayangan, mode_kakek, radd_pasangan=True)
    per = {}
    total = F(0)
    if n_lk:
        per["laki"] = hasil["per_orang"].get("anak_laki", F(0))
        total += per["laki"] * n_lk
    if n_pr:
        per["perempuan"] = hasil["per_orang"].get("anak_perempuan", F(0))
        total += per["perempuan"] * n_pr
    return total, per


def hitung(h, mode_kakek="hanafi", mode_khi=False):
    """Hitung bagian faraid; mode_khi mengaktifkan jembatan KHI v0.3.

    Masukan KHI (hanya bila mode_khi=True):

    Pengganti (Pasal 185 KHI):
    - "pengganti_anak_laki" / "pengganti_anak_perempuan": daftar
      stirps {"cucu_laki": n, "cucu_perempuan": m}; stirps dengan
      "terhalang": True dikecualikan (Pasal 185 ayat (1) jo. 173).
    - "mode_batas185": "terkecil" (bawaan v0.2: stirps dibatasi
      bagian per orang terkecil anak kandung yang hidup, kelebihan
      dibagikan sebanding), "hitung_ulang" (stirps dihitung sebagai
      satu satuan anak perempuan), atau "derajat_diganti" (stirps
      menerima bagian penuh anak yang diganti). Pilihan final
      menunggu validasi praktisi; lihat riset/validasi-ai.md.

    Saringan ahli waris (Pasal 171 huruf c dan 173 KHI):
    - "anak_nonmuslim_laki" / "anak_nonmuslim_perempuan": dikeluarkan
      dari faraid; menjadi penerima wasiat wajibah beda agama
      setara anak kandung (yurisprudensi MA), total dibatasi 1/3.
    - "suami_nonmuslim" (0/1) / "istri_nonmuslim" (jumlah istri
      non-Muslim dari total "istri"): dikeluarkan dari faraid;
      penerima wasiat wajibah setara pasangan.
    - "anak_terhalang_laki" / "anak_terhalang_perempuan": terhalang
      Pasal 173; dikeluarkan dan tidak dapat digantikan.

    Anak luar kawin (Pasal 186 KHI dan cabang-cabangnya):
    - "anak_luar_kawin_laki" / "anak_luar_kawin_perempuan" dan
      "pewaris_perempuan": dari pewaris perempuan selalu dihitung
      sebagai anak. Dari pewaris laki-laki, "status_anak_luar_kawin"
      menentukan cabang: "sah" (perkawinan orang tua tercatat/sudah
      isbat: anak sah), "siri" (anak nikah siri tanpa isbat:
      penerima wasiat wajibah, SEMA 3/2023), "zina" (bukan ahli
      waris ayah; jalur wasiat wajibah menurut Fatwa MUI 11/2012),
      "mk46" (hubungan perdata terbukti: akibat kewarisannya belum
      seragam, perlu penetapan Pengadilan Agama; tidak dihitung).
      Tanpa status, perilaku lama v0.2 dipertahankan.

    Keponakan (SEMA 3/2015):
    - "keponakan_laki" / "keponakan_perempuan": anak saudara kandung
      yang meninggal lebih dulu. Hanya aktif bila pewaris tanpa anak
      efektif dan tanpa saudara kandung yang hidup: keponakan
      laki-laki menjadi ahli waris asabah; keponakan perempuan
      menjadi penerima wasiat wajibah setara saudara perempuan.

    Munasakhah (penegas urutan kematian):
    - "munasakhah_anak_laki" / "munasakhah_anak_perempuan": anak
      pewaris yang meninggal SESUDAH pewaris. Mereka dihitung
      sebagai ahli waris yang hidup pada pembagian ini; bagian
      mereka menjadi warisan tersendiri bagi anak-anaknya dan tidak
      dimasukkan sebagai ahli waris pengganti Pasal 185 (yang hanya
      untuk anak meninggal lebih dulu). Hasil memuat daftar
      "munasakhah" berisi bagian per orang dan totalnya.

    Wasiat dan wasiat wajibah (Pasal 195, 201, 209 KHI):
    - Penerima terhitung: "anak_angkat_laki" /
      "anak_angkat_perempuan" (setara anak kandung),
      "orang_tua_angkat" (jumlah, setara ayah/ibu), ditambah
      penerima dari saringan/cabang di atas. Besaran usulan adalah
      bagian setara ahli waris sederajat, dibatasi total wasiat
      wajibah 1/3.
    - "wasiat_biasa": fraksi wasiat biasa. Gabungan wasiat biasa +
      wasiat wajibah dibatasi 1/3 kecuali
      "persetujuan_semua_ahli_waris" (Pasal 195 ayat (2)); tanpa
      persetujuan, wasiat dilaksanakan sampai 1/3 (Pasal 201) dan
      wasiat wajibah diskalakan ke sisa plafon.
    - "penerima_sudah_menerima_wasiat": penerima wasiat wajibah
      sudah menerima wasiat biasa. Bacaan harfiah Pasal 209
      ("yang tidak menerima wasiat") menggugurkan wasiat wajibah;
      "ww_topup": True memakai bacaan top-up (belum terverifikasi).
    - "wasiat_wajibah" + "penerima_wasiat_wajibah": mode manual
      v0.2 (fraksi tetap dibagi rata); dipakai bila tidak ada
      masukan penerima terhitung.

    Di dalam stirps, cucu berbagi 2:1; bila hanya cucu perempuan,
    dibagi rata (analogi Pasal 176 KHI).

    Returns {"kelompok", "per_orang"} dan, bila mode KHI aktif,
    "pengganti" serta "catatan_khi".
    """
    stirps_lk = h.get("pengganti_anak_laki") or []
    stirps_pr = h.get("pengganti_anak_perempuan") or []
    ww_manual = F(h.get("wasiat_wajibah", 0))
    alk_lk = h.get("anak_luar_kawin_laki", 0)
    alk_pr = h.get("anak_luar_kawin_perempuan", 0)
    kunci_khi = (
        "anak_nonmuslim_laki", "anak_nonmuslim_perempuan",
        "anak_terhalang_laki", "anak_terhalang_perempuan",
        "suami_nonmuslim", "istri_nonmuslim", "keponakan_laki",
        "keponakan_perempuan", "anak_angkat_laki",
        "anak_angkat_perempuan", "orang_tua_angkat", "wasiat_biasa",
        "status_anak_luar_kawin", "mode_batas185",
        "munasakhah_anak_laki", "munasakhah_anak_perempuan",
    )
    if not mode_khi:
        if stirps_lk or stirps_pr or ww_manual or alk_lk or alk_pr or \
                any(h.get(k) for k in kunci_khi):
            raise ValueError("masukan KHI memerlukan mode_khi=True")
        return _hitung_inti(h, mode_kakek)
    if ww_manual < 0 or ww_manual > F(1, 3):
        raise ValueError("wasiat wajibah harus antara 0 dan 1/3 (Pasal 209 KHI)")
    mode_batas = h.get("mode_batas185", "terkecil")
    if mode_batas not in ("terkecil", "hitung_ulang", "derajat_diganti"):
        raise ValueError("mode_batas185 tidak dikenal")

    catatan = []

    # --- Stirps terhalang Pasal 173 tidak dapat digantikan ---
    stirps_lk = [s for s in stirps_lk if not s.get("terhalang")]
    stirps_pr = [s for s in stirps_pr if not s.get("terhalang")]
    if len(stirps_lk) != len(h.get("pengganti_anak_laki") or []) or \
            len(stirps_pr) != len(h.get("pengganti_anak_perempuan") or []):
        catatan.append("Anak yang terhalang Pasal 173 KHI tidak dapat "
                       "digantikan (Pasal 185 ayat (1)).")

    # --- Saringan Pasal 171 huruf c (agama) dan 173 (penghalang) ---
    anak_lk_hidup = h.get("anak_laki", 0)
    anak_pr_hidup = h.get("anak_perempuan", 0)
    nm_lk = h.get("anak_nonmuslim_laki", 0)
    nm_pr = h.get("anak_nonmuslim_perempuan", 0)
    if nm_lk or nm_pr:
        catatan.append("Anak non-Muslim bukan ahli waris (Pasal 171 "
                       "huruf c KHI); diarahkan ke wasiat wajibah beda "
                       "agama setara anak kandung (yurisprudensi MA).")
    if h.get("anak_terhalang_laki") or h.get("anak_terhalang_perempuan"):
        catatan.append("Anak terhalang Pasal 173 KHI dikeluarkan dari "
                       "hitungan dan tidak dapat digantikan.")
    suami_eff = h.get("suami", 0)
    istri_eff = h.get("istri", 0)
    pasangan_nm = 0
    if h.get("suami_nonmuslim") and suami_eff:
        suami_eff = 0
        pasangan_nm += 1
        catatan.append("Suami non-Muslim bukan ahli waris (Pasal 171 "
                       "huruf c KHI); diarahkan ke wasiat wajibah "
                       "setara pasangan.")
    istri_nm = h.get("istri_nonmuslim", 0)
    if istri_nm:
        istri_eff = max(0, istri_eff - istri_nm)
        pasangan_nm += istri_nm
        catatan.append("Istri non-Muslim bukan ahli waris (Pasal 171 "
                       "huruf c KHI); diarahkan ke wasiat wajibah "
                       "setara pasangan.")

    # --- Anak luar kawin bercabang ---
    alk_ww_lk = alk_ww_pr = 0
    if alk_lk or alk_pr:
        status = h.get("status_anak_luar_kawin")
        if h.get("pewaris_perempuan"):
            anak_lk_hidup += alk_lk
            anak_pr_hidup += alk_pr
            catatan.append("Anak luar kawin dihitung sebagai anak "
                           "pewaris perempuan (Pasal 186 KHI).")
        elif status == "sah":
            anak_lk_hidup += alk_lk
            anak_pr_hidup += alk_pr
            catatan.append("Anak dari perkawinan tercatat/sudah isbat "
                           "adalah anak sah dan ahli waris penuh.")
        elif status == "siri":
            alk_ww_lk, alk_ww_pr = alk_lk, alk_pr
            catatan.append("Anak nikah siri tanpa isbat ditetapkan "
                           "sebagai penerima wasiat wajibah "
                           "(SEMA 3/2023).")
        elif status == "zina":
            alk_ww_lk, alk_ww_pr = alk_lk, alk_pr
            catatan.append("Anak hasil zina tidak mewarisi dari ayah "
                           "(Pasal 186 KHI); jalur wasiat wajibah "
                           "menurut Fatwa MUI 11/2012.")
        elif status == "mk46":
            catatan.append("Hubungan perdata anak luar perkawinan "
                           "terbukti (Putusan MK 46/PUU-VIII/2010); "
                           "akibat kewarisannya belum seragam dan "
                           "perlu penetapan Pengadilan Agama — tidak "
                           "dihitung dalam kalkulator ini.")
        else:
            catatan.append("Anak luar kawin tidak mewarisi dari "
                           "pewaris laki-laki; nasabnya hanya kepada "
                           "ibu (Pasal 186 KHI).")

    # --- Munasakhah: anak meninggal sesudah pewaris dihitung hidup ---
    munasakhah_lk = h.get("munasakhah_anak_laki", 0)
    munasakhah_pr = h.get("munasakhah_anak_perempuan", 0)
    if munasakhah_lk or munasakhah_pr:
        anak_lk_hidup += munasakhah_lk
        anak_pr_hidup += munasakhah_pr
        catatan.append("Anak yang meninggal sesudah pewaris "
                       "(munasakhah) dihitung sebagai ahli waris "
                       "yang hidup pada pembagian ini; bagiannya "
                       "menjadi warisan tersendiri bagi anak-anaknya "
                       "dan tidak dimasukkan sebagai ahli waris "
                       "pengganti Pasal 185 KHI.")

    # --- Saudara seayah (Pasal 182) dan paman (Pasal 174) ---
    if h.get("saudara_laki_seayah") or h.get("saudara_perempuan_seayah"):
        catatan.append("Saudara seayah dihitung menurut Pasal 182 "
                       "KHI: saudara perempuan seayah 1/2 sendiri, "
                       "2/3 berdua atau lebih, takmilah 1/6 bersama "
                       "satu saudara perempuan kandung, dan asabah "
                       "2:1 bersama saudara laki-laki seayah.")
    if h.get("paman_kandung") or h.get("paman_seayah"):
        catatan.append("Paman tercantum sebagai ahli waris Pasal 174 "
                       "KHI tanpa besaran; besarannya diisi kaidah "
                       "fikih sebagai asabah bi nafsih (pinjaman "
                       "fikih).")
    if h.get("anak_paman_kandung") or h.get("anak_paman_seayah"):
        catatan.append("Anak laki-laki paman tercantum sebagai ahli "
                       "waris Pasal 174 KHI tanpa besaran; besarannya "
                       "diisi kaidah fikih sebagai asabah bi nafsih "
                       "sesudah paman — anak paman kandung mendahului "
                       "anak paman seayah (pinjaman fikih; urutan "
                       "rinci adalah keputusan desain menunggu "
                       "validasi praktisi). Anak perempuan paman "
                       "adalah dzawil arham dan tidak dimodelkan.")

    # --- Hitungan efektif dan batas Pasal 185 ayat (2) ---
    eff = dict(h)
    eff["suami"] = suami_eff
    eff["istri"] = istri_eff
    if mode_batas == "hitung_ulang":
        eff["anak_laki"] = anak_lk_hidup
        eff["anak_perempuan"] = anak_pr_hidup + len(stirps_lk) + len(stirps_pr)
    else:
        eff["anak_laki"] = anak_lk_hidup + len(stirps_lk)
        eff["anak_perempuan"] = anak_pr_hidup + len(stirps_pr)

    # --- Keponakan SEMA 3/2015 ---
    kep_lk = h.get("keponakan_laki", 0)
    kep_pr = h.get("keponakan_perempuan", 0)
    ada_anak_efektif = eff["anak_laki"] + eff["anak_perempuan"] > 0
    ada_saudara_hidup = (h.get("saudara_laki_kandung", 0)
                         + h.get("saudara_perempuan_kandung", 0)) > 0
    kep_aktif = bool((kep_lk or kep_pr) and not ada_anak_efektif
                     and not ada_saudara_hidup
                     and not h.get("saudara_laki_seayah", 0))
    if (kep_lk or kep_pr) and not kep_aktif:
        catatan.append("Keponakan tidak dihitung: SEMA 3/2015 berlaku "
                       "bila pewaris tanpa anak dan saudara kandung "
                       "meninggal lebih dulu.")
    if kep_aktif:
        eff["keponakan_laki"] = kep_lk
        catatan.append("Keponakan laki-laki menjadi ahli waris "
                       "asabah dan keponakan perempuan penerima "
                       "wasiat wajibah (SEMA 3/2015).")
    else:
        eff.pop("keponakan_laki", None)
        kep_lk = kep_pr = 0

    inti = _hitung_inti(eff, mode_kakek, radd_pasangan=True)
    kelompok = dict(inti["kelompok"])

    pengganti = []
    if stirps_lk or stirps_pr:
        per_lk = inti["per_orang"].get("anak_laki")
        per_pr = inti["per_orang"].get("anak_perempuan")
        if mode_batas == "hitung_ulang":
            if "anak_laki" in kelompok:
                kelompok["anak_laki"] = per_lk * anak_lk_hidup
                if anak_lk_hidup == 0:
                    del kelompok["anak_laki"]
            if "anak_perempuan" in kelompok:
                kelompok["anak_perempuan"] = per_pr * anak_pr_hidup
                if anak_pr_hidup == 0:
                    del kelompok["anak_perempuan"]
            mentah = ([("anak_laki", s, per_pr) for s in stirps_lk]
                      + [("anak_perempuan", s, per_pr) for s in stirps_pr])
            catatan.append("Batas Pasal 185 ayat (2) memakai mekanika "
                           "hitung ulang: stirps dihitung sebagai satu "
                           "satuan anak perempuan (belum final).")
        else:
            if "anak_laki" in kelompok:
                kelompok["anak_laki"] = per_lk * anak_lk_hidup
                if anak_lk_hidup == 0:
                    del kelompok["anak_laki"]
            if "anak_perempuan" in kelompok:
                kelompok["anak_perempuan"] = per_pr * anak_pr_hidup
                if anak_pr_hidup == 0:
                    del kelompok["anak_perempuan"]
            mentah = ([("anak_laki", s, per_lk) for s in stirps_lk]
                      + [("anak_perempuan", s, per_pr) for s in stirps_pr])
        batas = None
        kelebihan = F(0)
        if mode_batas == "terkecil":
            bagian_hidup = []
            if anak_lk_hidup and per_lk is not None:
                bagian_hidup.append(per_lk)
            if anak_pr_hidup and per_pr is not None:
                bagian_hidup.append(per_pr)
            batas = min(bagian_hidup) if bagian_hidup else None
        for dari, s, bagian in mentah:
            if batas is not None and bagian > batas:
                kelebihan += bagian - batas
                bagian = batas
                catatan.append("Bagian satu stirps pengganti dibatasi "
                               "Pasal 185 ayat (2) KHI (mekanika "
                               "pembanding terkecil, belum final).")
            cl, cp = s.get("cucu_laki", 0), s.get("cucu_perempuan", 0)
            if cl and cp:
                per_cl = bagian * F(2, 2 * cl + cp)
                per_cp = bagian * F(1, 2 * cl + cp)
            elif cl:
                per_cl, per_cp = bagian / cl, None
            else:
                per_cl, per_cp = None, bagian / cp
            pengganti.append({"dari": dari, "bagian": bagian,
                              "cucu_laki": per_cl, "cucu_perempuan": per_cp})
        if kelebihan:
            dasar = sum(kelompok.values(), F(0))
            for k in kelompok:
                kelompok[k] += kelebihan * kelompok[k] / dasar
        for dari, kunci in (("anak_laki", "pengganti_anak_laki"),
                            ("anak_perempuan", "pengganti_anak_perempuan")):
            total = sum((g["bagian"] for g in pengganti if g["dari"] == dari), F(0))
            if total:
                kelompok[kunci] = total

    # --- Wasiat wajibah terhitung setara sederajat ---
    penerima = []  # (kunci_per_orang, jumlah, total_setara, per_orang_setara)
    aa_lk = h.get("anak_angkat_laki", 0)
    aa_pr = h.get("anak_angkat_perempuan", 0)
    if aa_lk or aa_pr:
        total, per = _setara_anak(eff, mode_kakek, aa_lk, aa_pr)
        if aa_lk:
            penerima.append(("ww_anak_angkat_laki", aa_lk, per["laki"] * aa_lk, per["laki"]))
        if aa_pr:
            penerima.append(("ww_anak_angkat_perempuan", aa_pr, per["perempuan"] * aa_pr, per["perempuan"]))
    if nm_lk or nm_pr:
        total, per = _setara_anak(eff, mode_kakek, nm_lk, nm_pr)
        if nm_lk:
            penerima.append(("ww_anak_nonmuslim_laki", nm_lk, per["laki"] * nm_lk, per["laki"]))
        if nm_pr:
            penerima.append(("ww_anak_nonmuslim_perempuan", nm_pr, per["perempuan"] * nm_pr, per["perempuan"]))
    if alk_ww_lk or alk_ww_pr:
        total, per = _setara_anak(eff, mode_kakek, alk_ww_lk, alk_ww_pr)
        if alk_ww_lk:
            penerima.append(("ww_anak_luar_kawin_laki", alk_ww_lk, per["laki"] * alk_ww_lk, per["laki"]))
        if alk_ww_pr:
            penerima.append(("ww_anak_luar_kawin_perempuan", alk_ww_pr, per["perempuan"] * alk_ww_pr, per["perempuan"]))
    ota = h.get("orang_tua_angkat", 0)
    if ota:
        bayangan = dict(eff)
        bayangan["ayah"] = 1
        bayangan["ibu"] = 1
        hasil_b = _hitung_inti(bayangan, mode_kakek, radd_pasangan=True)
        per_ayah = hasil_b["per_orang"].get("ayah", F(0))
        per_ibu = hasil_b["per_orang"].get("ibu", F(0))
        total_ota = per_ayah + (per_ibu if ota >= 2 else F(0))
        penerima.append(("ww_orang_tua_angkat", ota, total_ota,
                         total_ota / ota))
    if pasangan_nm:
        bayangan = dict(eff)
        if h.get("suami_nonmuslim"):
            bayangan["suami"] = 1
        if istri_nm:
            bayangan["istri"] = istri_eff + istri_nm
        hasil_b = _hitung_inti(bayangan, mode_kakek, radd_pasangan=True)
        total_p = F(0)
        if h.get("suami_nonmuslim"):
            total_p += hasil_b["per_orang"].get("suami", F(0))
        if istri_nm:
            total_p += hasil_b["per_orang"].get("istri", F(0)) * istri_nm
        penerima.append(("ww_pasangan_nonmuslim", pasangan_nm, total_p,
                         total_p / pasangan_nm))
    if kep_pr:
        bayangan = dict(eff)
        bayangan.pop("keponakan_laki", None)
        bayangan["saudara_perempuan_kandung"] = (
            bayangan.get("saudara_perempuan_kandung", 0) + kep_pr)
        hasil_b = _hitung_inti(bayangan, mode_kakek, radd_pasangan=True)
        per_kp = hasil_b["per_orang"].get("saudara_perempuan_kandung", F(0))
        penerima.append(("ww_keponakan_perempuan", kep_pr, per_kp * kep_pr, per_kp))

    wasiat_biasa = F(h.get("wasiat_biasa", 0))
    persetujuan = bool(h.get("persetujuan_semua_ahli_waris"))
    ww_total = F(0)
    ww_per_orang = {}
    if penerima:
        if h.get("penerima_sudah_menerima_wasiat") and not h.get("ww_topup"):
            catatan.append("Penerima sudah menerima wasiat biasa: "
                           "wasiat wajibah gugur menurut bacaan "
                           "harfiah Pasal 209 KHI (bacaan top-up "
                           "belum terverifikasi).")
            penerima = []
        else:
            mentah_total = sum((t for _, _, t, _ in penerima), F(0))
            ww_total = min(mentah_total, F(1, 3))
            if mentah_total > F(1, 3):
                catatan.append("Wasiat wajibah setara sederajat "
                               "melebihi sepertiga; dibatasi Pasal "
                               "209 KHI.")
            # Plafon gabungan wasiat biasa + wasiat wajibah.
            wasiat_eff = wasiat_biasa
            if not persetujuan:
                if wasiat_eff > F(1, 3):
                    wasiat_eff = F(1, 3)
                    catatan.append("Wasiat biasa melebihi sepertiga "
                                   "tanpa persetujuan semua ahli "
                                   "waris: dilaksanakan sampai "
                                   "sepertiga (Pasal 201 KHI).")
                ruang = F(1, 3) - wasiat_eff
                if ww_total > ruang:
                    ww_total = max(ruang, F(0))
                    catatan.append("Gabungan wasiat biasa dan wasiat "
                                   "wajibah dibatasi sepertiga "
                                   "(Pasal 195 ayat (2) KHI).")
            else:
                catatan.append("Kelebihan wasiat dilaksanakan dengan "
                               "persetujuan semua ahli waris (Pasal "
                               "195 ayat (2) KHI).")
            if mentah_total > 0:
                skala = ww_total / mentah_total
                for kunci, n, total_t, per_t in penerima:
                    ww_per_orang[kunci] = per_t * skala
            catatan.append("Wasiat wajibah dihitung setara bagian "
                           "ahli waris sederajat dan diberikan "
                           "sebelum faraid (Pasal 209 KHI); besaran "
                           "akhir adalah diskresi hakim.")
    else:
        wasiat_eff = wasiat_biasa
        if not persetujuan and wasiat_eff > F(1, 3):
            wasiat_eff = F(1, 3)
            catatan.append("Wasiat biasa melebihi sepertiga tanpa "
                           "persetujuan semua ahli waris: "
                           "dilaksanakan sampai sepertiga (Pasal "
                           "201 KHI).")
        if ww_manual:
            ww_total = ww_manual
            if not persetujuan and wasiat_eff + ww_total > F(1, 3):
                ww_total = max(F(1, 3) - wasiat_eff, F(0))
                catatan.append("Gabungan wasiat biasa dan wasiat "
                               "wajibah dibatasi sepertiga (Pasal "
                               "195 ayat (2) KHI).")
            ww_per_orang["wasiat_wajibah"] = (
                ww_total / h.get("penerima_wasiat_wajibah", 1))
            catatan.append("Wasiat wajibah diberikan sebelum faraid "
                           "(Pasal 209 KHI).")

    # --- Per-orang dari kelompok akhir (sebelum skala wasiat) ---
    per_orang = {}
    if "baitul_mal" in kelompok:
        per_orang["baitul_mal"] = kelompok["baitul_mal"]
    for tunggal in ("suami", "ayah", "ibu", "kakek"):
        if tunggal in kelompok:
            per_orang[tunggal] = kelompok[tunggal]
    hitungan = {
        "istri": istri_eff,
        "anak_laki": anak_lk_hidup,
        "anak_perempuan": anak_pr_hidup,
        "saudara_laki_kandung": h.get("saudara_laki_kandung", 0),
        "saudara_perempuan_kandung": h.get("saudara_perempuan_kandung", 0),
        "saudara_seibu": h.get("saudara_seibu", 0),
        "saudara_laki_seayah": h.get("saudara_laki_seayah", 0),
        "saudara_perempuan_seayah": h.get("saudara_perempuan_seayah", 0),
        "keponakan_laki": kep_lk,
        "paman_kandung": h.get("paman_kandung", 0),
        "paman_seayah": h.get("paman_seayah", 0),
        "anak_paman_kandung": h.get("anak_paman_kandung", 0),
        "anak_paman_seayah": h.get("anak_paman_seayah", 0),
    }
    for kunci, n in hitungan.items():
        if n and kunci in kelompok:
            per_orang[kunci] = kelompok[kunci] / n
    if "nenek" in kelompok:
        n_nenek = sum(1 for k in ("nenek_ibu", "nenek_ayah")
                      if k in inti["per_orang"])
        for k in ("nenek_ibu", "nenek_ayah"):
            if k in inti["per_orang"]:
                per_orang[k] = kelompok["nenek"] / n_nenek

    # --- Daftar munasakhah dari bagian per orang anak ---
    munasakhah = []
    if munasakhah_lk and "anak_laki" in per_orang:
        munasakhah.append({"dari": "anak_laki", "jumlah": munasakhah_lk,
                           "bagian_per_orang": per_orang["anak_laki"],
                           "bagian_total": per_orang["anak_laki"] * munasakhah_lk})
    if munasakhah_pr and "anak_perempuan" in per_orang:
        munasakhah.append({"dari": "anak_perempuan", "jumlah": munasakhah_pr,
                           "bagian_per_orang": per_orang["anak_perempuan"],
                           "bagian_total": per_orang["anak_perempuan"] * munasakhah_pr})

    # --- Skala wasiat: faraid dihitung dari sisa ---
    diambil = wasiat_eff + ww_total
    if diambil:
        faktor = 1 - diambil
        kelompok = {k: v * faktor for k, v in kelompok.items()}
        per_orang = {k: v * faktor for k, v in per_orang.items()}
        for g in pengganti:
            g["bagian"] *= faktor
            if g["cucu_laki"] is not None:
                g["cucu_laki"] *= faktor
            if g["cucu_perempuan"] is not None:
                g["cucu_perempuan"] *= faktor
        for m in munasakhah:
            m["bagian_per_orang"] *= faktor
            m["bagian_total"] *= faktor
        if wasiat_eff:
            kelompok["wasiat"] = wasiat_eff
            per_orang["wasiat"] = wasiat_eff
        if ww_total:
            kelompok["wasiat_wajibah"] = ww_total
            per_orang.update(ww_per_orang)

    return {"kelompok": kelompok, "per_orang": per_orang,
            "pengganti": pengganti, "munasakhah": munasakhah,
            "catatan_khi": catatan}
