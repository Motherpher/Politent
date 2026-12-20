"""PLGC 2.0 demonstrator: validate fixture and derive governance style.

No automatic ideological inference. Qualitative evidence gates are explicitly
reviewed inputs. This is transformation/consistency checking, not validation of facts.
"""
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))

PALETTE = read("palette.json")
SOURCES = read("sources.json")
RIGHT = {"reformist_right", "market_right", "right_subtype_unresolved"}
CODES = set(PALETTE["precision_codes"])

def require(condition, message):
    if not condition:
        raise ValueError(message)

def sources(ids):
    require(bool(ids) and all(i in SOURCES for i in ids), f"Invalid source IDs: {ids}")

def right_subtype(broad_right, substantial_reform, market_dominance, absence_demonstrated,
                  scope_complete):
    """Reviewer inputs are True/False/None; no missing-to-negative conversion.

    substantial_reform is sustained, material welfare reform evidence, not a
    single promise. Absence must be demonstrated by a complete domain audit.
    """
    if broad_right is not True:
        return "unclassified"
    if substantial_reform is True and absence_demonstrated is not True:
        return "reformist_right"
    if (substantial_reform is False and market_dominance is True
            and absence_demonstrated is True and scope_complete is True):
        return "market_right"
    return "right_subtype_unresolved"

def regime_overlay(regime, ideology):
    if regime not in {"electoral_autocracy", "closed_autocracy"}:
        return None
    if ideology == "right":
        return "right_dictatorship"
    if ideology == "left":
        return "left_dictatorship"
    return "unknown_dictatorship"

def validate(s):
    parties = s["parties"]
    ids = [p["party_id"] for p in parties]
    require(len(ids) == len(set(ids)), "Duplicate party ID")
    require(all(type(p["seats"]) is int and p["seats"] >= 0 for p in parties), "Invalid seats")
    require(sum(p["seats"] for p in parties) == s["total_seats"], "Seat total mismatch")
    sources(s["seat_source_ids"])
    sources(s["government"]["source_ids"])
    for p in parties:
        sources(p["source_ids"])
        sources(p["role_source_ids"])
        require(p["role"] in PALETTE["member_roles"], "Invalid role")
        require(p["layer_a"]["family"] in set(PALETTE["party_families"]) | {"unclassified"}, "Invalid family")
        require(p["layer_a"]["status"] in PALETTE["family_status"], "Invalid family status")
        require(all(c in PALETTE["party_families"] for c in p["layer_a"].get("candidates", [])), "Invalid candidate family")
        if p.get("genealogy_gate", {}).get("status") in {"review_required", "unresolved_after_review"}:
            require(p["layer_a"]["status"] != "reviewed", "Genealogy gate prevents final reviewed label")
        require(set(p["layer_b"]) == CODES, "Incomplete code states")
        require(all(v in PALETTE["code_status"] for v in p["layer_b"].values()), "Invalid code state")
        require(p["assessed_as_of"] <= s["as_of"], "Future party assessment")
    require(s["government"]["status"] in PALETTE["government_status"], "Invalid cabinet status")
    require(s["election_date"] <= s["as_of"], "Future election")
    g = s["government"]
    if g["status"] in {"incumbent", "caretaker"}:
        require(g["start"] <= g["status_since"] <= s["as_of"], "Invalid cabinet dates")

def family_options(p):
    family = p["layer_a"]["family"]
    if family == "unclassified":
        return p["layer_a"].get("candidates") or ["unclassified"]
    return [family]

def style_for(base, families):
    if base == "unclassified" or "unclassified" in families:
        return "unresolved", base
    if base in RIGHT and "far_right" in families:
        return "right_led_brown", base
    if base == "far_right" and families & RIGHT:
        return "brown_led_right", base
    if families == {"liberal_centre", "green"}:
        return "centre_green", "centre_green"
    if len(families) == 1:
        return ("solid" if base != "right_subtype_unresolved" else "unresolved"), base
    return "cross_bloc", base

def candidate_styles(active, leader):
    # Deduplicate family-set states as we go, avoiding exponential enumeration
    # of identical sets. Leadership candidates are kept separately.
    lead_options = family_options(leader)
    states = {(base, frozenset([base])) for base in lead_options}
    for p in active:
        if p["party_id"] == leader["party_id"]:
            continue
        states = {(base, fams | {option}) for base, fams in states for option in family_options(p)}
    return {style_for(base, fams) for base, fams in states}

def derive(s):
    validate(s)
    parties = s["parties"]
    cabinet = [p for p in parties if p["role"] == "cabinet"]
    support = [p for p in parties if p["role"] == "support"]
    active = cabinet + support
    leader = next((p for p in cabinet if p["party_id"] == s["government"]["lead_party_id"]), None)
    f = lambda p: p["layer_a"]["family"]
    families = {f(p) for p in active}
    base = f(leader) if leader else None
    unknown = (not leader or any(p["role"] == "unknown" for p in parties)
               or s["government"]["status"] in {"unknown", "unformed"})
    possibilities = candidate_styles(active, leader) if not unknown else {("unresolved", base)}
    possible_styles = {style for style, _ in possibilities}
    possible_bases = {b for _, b in possibilities}
    style = next(iter(possible_styles)) if len(possible_styles) == 1 else "unresolved"
    base = next(iter(possible_bases)) if len(possible_bases) == 1 else None
    # Exact shade is missing for unresolved family; pattern may be known.
    base_hex = PALETTE["party_families"].get(base, {}).get("hex")
    if style == "centre_green":
        base_hex = PALETTE["composites"]["centre_green"]["base"]
    if style == "brown_led_right":
        base_hex = PALETTE["composites"]["brown_led_right"]["base"]
    if style == "unresolved":
        base_hex = None
    pattern = PALETTE["composites"].get(style, {}).get("pattern", "solid" if style == "solid" else "unclassified")
    angle = PALETTE["composites"].get(style, {}).get("angle_degrees")
    candidate_hex = [PALETTE["party_families"][key]["hex"] for key in ("reformist_right", "market_right")] if base == "right_subtype_unresolved" else []
    return {
        "country_code": s["country_code"],
        "as_of": s["as_of"],
        "cabinet_seats": sum(p["seats"] for p in cabinet),
        "support_seats": sum(p["seats"] for p in support),
        "nominal_combined_seats": sum(p["seats"] for p in active),
        "far_right_seats": sum(p["seats"] for p in parties if f(p) == "far_right"),
        "style": style,
        "base": base,
        "base_hex": base_hex,
        "base_candidates": candidate_hex,
        "pattern": pattern,
        "angle_degrees": angle,
        "participating_families": sorted(families),
        "possible_styles": sorted(possible_styles),
        "unresolved_participants": [{"party_id":p["party_id"], "candidates":p["layer_a"].get("candidates", [])} for p in sorted(active,key=lambda a:a["party_id"]) if p["layer_a"]["status"] == "unresolved"],
        "status": s["government"]["status"],
        "seat_basis": s["seat_basis"],
        "precision_attribution": [
            {"party_id": p["party_id"], "role": p["role"],
             "codes": sorted(c for c, v in p["layer_b"].items() if v == "supported")}
            for p in sorted(active, key=lambda x: x["party_id"])
            if any(v == "supported" for v in p["layer_b"].values())
        ],
        "evidence_state": "provisional" if any(p["layer_a"]["status"] != "reviewed" for p in active) or unknown else "input_reviewed",
        "regime_overlay": regime_overlay(s["government"]["regime"], s["government"].get("regime_ideology")),
    }

def main():
    demo = read("pilot.json")
    results = [derive(s) for s in demo["snapshots"]]
    for s, r in zip(demo["snapshots"], results):
        for k, v in s["expected"].items():
            require(r[k] == v, f"{s['country_code']}: expected {k}={v}, got {r[k]}")
    print(json.dumps(results, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
