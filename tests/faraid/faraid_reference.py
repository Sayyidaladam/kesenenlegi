#!/usr/bin/env python3
"""Reference implementation: kalkulator faraid v0.1 (legal-tech-lab).

Scope v0.1 heirs: suami, istri (1-4), ayah, ibu, anak laki-laki,
anak perempuan, kakek (ayahnya ayah), nenek ibu, nenek ayah,
saudara laki-laki kandung, saudara perempuan kandung,
saudara seibu (laki-laki/perempuan dihitung sama).

Chosen positions (documented in docs/faraid/kaidah-kalkulator-faraid.md):
- Kakek menggantikan ayah dan menghalangi saudara kandung
  (pendapat Abu Hanifah; muqasamah Syafi'i/Maliki/Hanbali ditunda ke mode mazhab).
- Radd tidak diberikan kepada pasangan; bila hanya pasangan yang tersisa
  sebagai ahli waris fard, sisa kembali kepada pasangan (bukan baitul mal).
- Musytarakah: saudara kandung ikut berbagi sepertiga saudara seibu
  secara sama rata (Syafi'i & Maliki).
- Ibu terhalang turun ke 1/6 oleh dua saudara atau lebih, termasuk
  saudara yang terhalang oleh ayah/kakek (jumhur).
All arithmetic uses fractions.Fraction; shares always sum to exactly 1.
"""
from fractions import Fraction

F = Fraction


def hitung(h):
    """h: dict heir counts. Returns dict heir_key -> Fraction share (group totals),
    plus per-person splits under key '<group>_per_orang' where relevant."""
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

    shares = {}

    # --- Hijab (blocking) ---
    # Father blocks: grandfather, paternal grandmother, full siblings, maternal siblings
    # Grandfather (as father) blocks: full siblings, maternal siblings
    # Son blocks: full siblings, maternal siblings
    # Daughter blocks: maternal siblings
    # Mother blocks: both grandmothers
    kakek_aktif = kakek > 0 and ayah == 0
    nenek_ibu_aktif = nenek_ibu > 0 and ibu == 0
    nenek_ayah_aktif = nenek_ayah > 0 and ibu == 0 and ayah == 0
    sdra_kandung_aktif = (sdra_lk + sdra_pr) > 0 and not ada_anak_lk and ayah == 0 and not kakek_aktif
    seibu_aktif = seibu > 0 and not ada_anak and ayah == 0 and not kakek_aktif

    # --- Fard shares ---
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
    if kakek_aktif and ada_anak:
        shares["kakek"] = F(1, 6)

    if anak_pr and not ada_anak_lk:
        shares["anak_perempuan"] = F(1, 2) if anak_pr == 1 else F(2, 3)

    if sdra_kandung_aktif and sdra_pr and not sdra_lk and not ada_anak:
        shares["saudara_perempuan_kandung"] = F(1, 2) if sdra_pr == 1 else F(2, 3)

    if seibu_aktif:
        shares["saudara_seibu"] = F(1, 6) if seibu == 1 else F(1, 3)

    total_fard = sum(shares.values(), F(0))
    sisa = 1 - total_fard

    # --- Musytarakah: full brothers share the maternal third ---
    musytarakah = (
        suami and seibu_aktif and seibu >= 2 and sdra_kandung_aktif and sdra_lk > 0
        and sisa == 0
    )
    if musytarakah:
        third = shares["saudara_seibu"]
        per = third / (seibu + sdra_lk)
        shares["saudara_seibu"] = per * seibu
        shares["saudara_laki_kandung"] = per * sdra_lk
        sisa = F(0)

    # --- 'Asabah (residue) ---
    if sisa > 0:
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
        radd_keys = [k for k in shares if k not in ("suami", "istri")]
        if radd_keys:
            base = sum(shares[k] for k in radd_keys)
            for k in radd_keys:
                shares[k] += sisa * shares[k] / base
        else:
            for k in ("suami", "istri"):
                if k in shares:
                    shares[k] += sisa
        sisa = F(0)

    # --- Per-person splits ---
    per_orang = {}
    for tunggal in ("suami", "ayah", "ibu", "kakek"):
        if tunggal in shares:
            per_orang[tunggal] = shares[tunggal]
    if istri:
        per_orang["istri"] = shares["istri"] / istri
    if anak_lk:
        per_orang["anak_laki"] = shares["anak_laki"] / anak_lk
    if anak_pr and "anak_perempuan" in shares:
        per_orang["anak_perempuan"] = shares["anak_perempuan"] / anak_pr
    if nenek_total_aktif:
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
