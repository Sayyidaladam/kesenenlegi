#!/usr/bin/env python3
"""Reference implementation: kalkulator faraid v0.1 (kesenenlegi).

Scope v0.1 heirs: suami, istri (1-4), ayah, ibu, anak laki-laki,
anak perempuan, kakek (ayahnya ayah), nenek ibu, nenek ayah,
saudara laki-laki kandung, saudara perempuan kandung,
saudara seibu (laki-laki/perempuan dihitung sama).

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

    ada_anak = (anak_lk + anak_pr) > 0
    ada_anak_lk = anak_lk > 0
    jumlah_saudara = sdra_lk + sdra_pr + seibu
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
    muqasamah = syafii and kakek_aktif and sdra_kandung_aktif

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

    if seibu_aktif:
        shares["saudara_seibu"] = F(1, 6) if seibu == 1 else F(1, 3)

    total_fard = sum(shares.values(), F(0))
    sisa = 1 - total_fard

    # --- Muqasamah: grandfather shares with full siblings (Syafi'i) ---
    akdariyyah_selesai = False
    if muqasamah:
        units_sib = 2 * sdra_lk + sdra_pr
        if total_fard == 0:
            # No fard heirs: best of muqasamah or 1/3 of the estate.
            gf = max(F(1, 3), F(2, 2 + units_sib))
            shares["kakek"] = gf
            sib_pool = 1 - gf
        elif sdra_lk == 0 and not ada_anak and sisa <= F(1, 6):
            # Akdariyyah: assign sister(s) their fard and grandfather 1/6,
            # apply 'aul, then combine grandfather+sisters and split 2:1.
            shares["kakek"] = F(1, 6)
            shares["saudara_perempuan_kandung"] = F(1, 2) if sdra_pr == 1 else F(2, 3)
            total = sum(shares.values(), F(0))
            shares = {k: v / total for k, v in shares.items()}
            pool = shares["kakek"] + shares["saudara_perempuan_kandung"]
            units = 2 + sdra_pr
            shares["kakek"] = pool * F(2, units)
            shares["saudara_perempuan_kandung"] = pool * F(sdra_pr, units)
            akdariyyah_selesai = True
            sib_pool = F(0)
        else:
            muq = sisa * F(2, 2 + units_sib) if sisa > 0 else F(0)
            gf = max(F(1, 6), sisa / 3 if sisa > 0 else F(0), muq)
            shares["kakek"] = gf
            sib_pool = sisa - gf
        if not akdariyyah_selesai and sib_pool > 0:
            if sdra_lk:
                shares["saudara_laki_kandung"] = sib_pool * F(2 * sdra_lk, units_sib)
            if sdra_pr:
                shares["saudara_perempuan_kandung"] = sib_pool * F(sdra_pr, units_sib)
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

    return {"kelompok": shares, "per_orang": per_orang}


def hitung(h, mode_kakek="hanafi", mode_khi=False):
    """Hitung bagian faraid; mode_khi mengaktifkan jembatan KHI v0.2.

    Masukan KHI (hanya bila mode_khi=True):
    - "pengganti_anak_laki" / "pengganti_anak_perempuan": daftar stirps
      ahli waris pengganti (Pasal 185 KHI), tiap stirps dict
      {"cucu_laki": n, "cucu_perempuan": m} untuk satu anak yang
      meninggal lebih dulu dari pewaris.
    - "wasiat_wajibah": fraksi (str/Fraction) dari harta dasar hitung
      untuk anak angkat/orang tua angkat (Pasal 209 KHI), maksimal 1/3;
      "penerima_wasiat_wajibah": jumlah penerima (bawaan 1).
    - "anak_luar_kawin_laki" / "anak_luar_kawin_perempuan" dan
      "pewaris_perempuan" (Pasal 186 KHI): anak luar kawin hanya
      mewarisi dari pihak ibu, jadi hanya dihitung bila pewaris
      perempuan.

    Kaidah pengganti (keputusan desain v0.2, menunggu validasi
    praktisi): anak yang meninggal lebih dulu dianggap hidup dalam
    hitungan inti (termasuk akibat hijabnya); stirps-nya menerima
    bagian per orang anak itu. Batas Pasal 185 ayat (2): bagian
    stirps tidak melebihi bagian per orang terkecil di antara anak
    kandung yang masih hidup; kelebihan di atas batas dibagikan
    sebanding kepada ahli waris lain. Di dalam stirps, cucu berbagi
    2:1 (laki-laki:perempuan); bila hanya cucu perempuan, dibagi rata.

    Returns {"kelompok", "per_orang"} dan, bila mode KHI aktif,
    "pengganti" (rincian per stirps) serta "catatan_khi".
    """
    stirps_lk = h.get("pengganti_anak_laki") or []
    stirps_pr = h.get("pengganti_anak_perempuan") or []
    ww = F(h.get("wasiat_wajibah", 0))
    alk_lk = h.get("anak_luar_kawin_laki", 0)
    alk_pr = h.get("anak_luar_kawin_perempuan", 0)
    if not mode_khi:
        if stirps_lk or stirps_pr or ww or alk_lk or alk_pr:
            raise ValueError("masukan KHI memerlukan mode_khi=True")
        return _hitung_inti(h, mode_kakek)
    if ww < 0 or ww > F(1, 3):
        raise ValueError("wasiat wajibah harus antara 0 dan 1/3 (Pasal 209 KHI)")

    catatan = []
    anak_lk_hidup = h.get("anak_laki", 0)
    anak_pr_hidup = h.get("anak_perempuan", 0)
    if alk_lk or alk_pr:
        if h.get("pewaris_perempuan"):
            anak_lk_hidup += alk_lk
            anak_pr_hidup += alk_pr
            catatan.append("Anak luar kawin dihitung sebagai anak pewaris "
                           "perempuan (Pasal 186 KHI).")
        else:
            catatan.append("Anak luar kawin tidak mewarisi dari pewaris "
                           "laki-laki; nasabnya hanya kepada ibu "
                           "(Pasal 186 KHI).")

    eff = dict(h)
    eff["anak_laki"] = anak_lk_hidup + len(stirps_lk)
    eff["anak_perempuan"] = anak_pr_hidup + len(stirps_pr)
    inti = _hitung_inti(eff, mode_kakek, radd_pasangan=True)
    kelompok = dict(inti["kelompok"])

    pengganti = []
    if stirps_lk or stirps_pr:
        per_lk = inti["per_orang"].get("anak_laki")
        per_pr = inti["per_orang"].get("anak_perempuan")
        # Pisahkan kelompok anak efektif menjadi anak hidup + stirps.
        if "anak_laki" in kelompok:
            kelompok["anak_laki"] = per_lk * anak_lk_hidup
            if anak_lk_hidup == 0:
                del kelompok["anak_laki"]
        if "anak_perempuan" in kelompok:
            kelompok["anak_perempuan"] = per_pr * anak_pr_hidup
            if anak_pr_hidup == 0:
                del kelompok["anak_perempuan"]
        bagian_hidup = []
        if anak_lk_hidup and per_lk is not None:
            bagian_hidup.append(per_lk)
        if anak_pr_hidup and per_pr is not None:
            bagian_hidup.append(per_pr)
        batas = min(bagian_hidup) if bagian_hidup else None
        kelebihan = F(0)
        mentah = []
        for s in stirps_lk:
            mentah.append(("anak_laki", s, per_lk))
        for s in stirps_pr:
            mentah.append(("anak_perempuan", s, per_pr))
        for dari, s, bagian in mentah:
            if batas is not None and bagian > batas:
                kelebihan += bagian - batas
                bagian = batas
                catatan.append("Bagian satu stirps pengganti dibatasi "
                               "Pasal 185 ayat (2) KHI.")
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

    # Per-orang dihitung ulang dari kelompok akhir (anak hidup saja).
    per_orang = {}
    if "baitul_mal" in kelompok:
        per_orang["baitul_mal"] = kelompok["baitul_mal"]
    for tunggal in ("suami", "ayah", "ibu", "kakek"):
        if tunggal in kelompok:
            per_orang[tunggal] = kelompok[tunggal]
    hitungan = {
        "istri": h.get("istri", 0),
        "anak_laki": anak_lk_hidup,
        "anak_perempuan": anak_pr_hidup,
        "saudara_laki_kandung": h.get("saudara_laki_kandung", 0),
        "saudara_perempuan_kandung": h.get("saudara_perempuan_kandung", 0),
        "saudara_seibu": h.get("saudara_seibu", 0),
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

    if ww:
        faktor = 1 - ww
        kelompok = {k: v * faktor for k, v in kelompok.items()}
        per_orang = {k: v * faktor for k, v in per_orang.items()}
        for g in pengganti:
            g["bagian"] *= faktor
            if g["cucu_laki"] is not None:
                g["cucu_laki"] *= faktor
            if g["cucu_perempuan"] is not None:
                g["cucu_perempuan"] *= faktor
        kelompok["wasiat_wajibah"] = ww
        per_orang["wasiat_wajibah"] = ww / h.get("penerima_wasiat_wajibah", 1)
        catatan.append("Wasiat wajibah diberikan sebelum faraid "
                       "(Pasal 209 KHI).")

    return {"kelompok": kelompok, "per_orang": per_orang,
            "pengganti": pengganti, "catatan_khi": catatan}
